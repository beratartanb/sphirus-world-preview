// SphJoltWorld.cpp - see header for the ownership / unit / threading rules.
#include "SphJoltWorld.h"
#include "HAL/PlatformTime.h"
#include "Misc/ScopeLock.h"

THIRD_PARTY_INCLUDES_START
#include <Jolt/Jolt.h>
#include <Jolt/RegisterTypes.h>
#include <Jolt/Core/Factory.h>
#include <Jolt/Core/TempAllocator.h>
#include <Jolt/Core/JobSystemThreadPool.h>
#include <Jolt/Physics/PhysicsSettings.h>
#include <Jolt/Physics/PhysicsSystem.h>
#include <Jolt/Physics/Body/BodyCreationSettings.h>
#include <Jolt/Physics/Body/BodyActivationListener.h>
#include <Jolt/Physics/Collision/Shape/BoxShape.h>
#include <Jolt/Physics/Collision/Shape/SphereShape.h>
#include <Jolt/Physics/Collision/Shape/CapsuleShape.h>
#include <Jolt/Physics/Collision/Shape/TaperedCapsuleShape.h>
#include <Jolt/Physics/Collision/Shape/RotatedTranslatedShape.h>
#include <Jolt/Physics/Collision/Shape/StaticCompoundShape.h>
#include <Jolt/Physics/Collision/GroupFilterTable.h>
#include <Jolt/Physics/Constraints/SwingTwistConstraint.h>
#include <Jolt/Physics/Ragdoll/Ragdoll.h>
#include <Jolt/Skeleton/Skeleton.h>
THIRD_PARTY_INCLUDES_END

using namespace JPH;

namespace SphJolt
{
	static constexpr float CmToM = 0.01f;
	static constexpr float MToCm = 100.f;
	static inline Vec3 ToJ(const FVector& V) { return Vec3(float(V.X) * CmToM, float(V.Y) * CmToM, float(V.Z) * CmToM); }
	static inline Vec3 DirToJ(const FVector& V) { return Vec3(float(V.X), float(V.Y), float(V.Z)); }
	static inline FVector ToU(Vec3Arg V) { return FVector(V.GetX() * MToCm, V.GetY() * MToCm, V.GetZ() * MToCm); }
	static inline Quat ToJ(const FQuat& Q) { FQuat N = Q.GetNormalized(); return Quat(float(N.X), float(N.Y), float(N.Z), float(N.W)); }
	static inline FQuat ToU(QuatArg Q) { return FQuat(Q.GetX(), Q.GetY(), Q.GetZ(), Q.GetW()); }

	namespace Layers { static constexpr ObjectLayer NON_MOVING = 0; static constexpr ObjectLayer MOVING = 1; static constexpr ObjectLayer NUM = 2; }
	namespace BPLayers { static constexpr BroadPhaseLayer NON_MOVING(0); static constexpr BroadPhaseLayer MOVING(1); static constexpr uint NUM = 2; }

	class FObjectLayerPairFilter final : public ObjectLayerPairFilter
	{
	public:
		virtual bool ShouldCollide(ObjectLayer A, ObjectLayer B) const override
		{
			return A == Layers::MOVING || B == Layers::MOVING; // static never vs static
		}
	};
	class FBPLayerInterface final : public BroadPhaseLayerInterface
	{
	public:
		virtual uint GetNumBroadPhaseLayers() const override { return BPLayers::NUM; }
		virtual BroadPhaseLayer GetBroadPhaseLayer(ObjectLayer L) const override { return L == Layers::NON_MOVING ? BPLayers::NON_MOVING : BPLayers::MOVING; }
#if defined(JPH_EXTERNAL_PROFILE) || defined(JPH_PROFILE_ENABLED)
		virtual const char* GetBroadPhaseLayerName(BroadPhaseLayer L) const override { return L == BPLayers::NON_MOVING ? "NON_MOVING" : "MOVING"; }
#endif
	};
	class FObjectVsBPFilter final : public ObjectVsBroadPhaseLayerFilter
	{
	public:
		virtual bool ShouldCollide(ObjectLayer L, BroadPhaseLayer B) const override
		{
			return L == Layers::MOVING || B == BPLayers::MOVING;
		}
	};

	// User data layout: bit 63 = ragdoll body, bits 32..47 = ragdoll handle, bits 0..15 = body index. 0 = mirror geometry.
	static inline uint64 PackRagdoll(int32 Handle, int32 Body) { return (1ull << 63) | (uint64(uint16(Handle)) << 32) | uint64(uint16(Body)); }
	static inline bool IsRagdollData(uint64 U) { return (U >> 63) != 0; }
	static inline int32 RagdollOf(uint64 U) { return int32((U >> 32) & 0xFFFF); }
	static inline int32 BodyOf(uint64 U) { return int32(U & 0xFFFF); }

	// Route Jolt allocations through FMemory so Unreal's memory tracking sees them.
	static void* AllocImpl(size_t Size) { return FMemory::Malloc(Size); }
	static void* ReallocImpl(void* Block, size_t, size_t NewSize) { return FMemory::Realloc(Block, NewSize); }
	static void FreeImpl(void* Block) { FMemory::Free(Block); }
	static void* AlignedAllocImpl(size_t Size, size_t Align) { return FMemory::Malloc(Size, uint32(Align)); }
	static void AlignedFreeImpl(void* Block) { FMemory::Free(Block); }

	static int32 GJoltRefCount = 0;
	static void AcquireJoltRuntime()
	{
		if (GJoltRefCount++ == 0)
		{
			JPH::Allocate = &AllocImpl; JPH::Reallocate = &ReallocImpl; JPH::Free = &FreeImpl;
			JPH::AlignedAllocate = &AlignedAllocImpl; JPH::AlignedFree = &AlignedFreeImpl;
			Factory::sInstance = new Factory();
			RegisterTypes();
		}
	}
	static void ReleaseJoltRuntime()
	{
		if (--GJoltRefCount == 0)
		{
			UnregisterTypes();
			delete Factory::sInstance;
			Factory::sInstance = nullptr;
		}
	}
}
using namespace SphJolt;

struct FSphJoltWorld::FImpl final : public ContactListener
{
	FObjectLayerPairFilter PairFilter;
	FBPLayerInterface BPInterface;
	FObjectVsBPFilter ObjVsBP;
	TUniquePtr<TempAllocatorImpl> Temp;
	TUniquePtr<JobSystemThreadPool> Jobs;
	TUniquePtr<PhysicsSystem> System;
	TArray<BodyID> Boxes;

	struct FRagdoll
	{
		Ref<RagdollSettings> Settings;
		Ref<Ragdoll> Doll;
		TArray<float> Mass;
		TArray<uint8> Contact;   // written by contact callbacks (any thread), read on the game thread after the step
	};
	TSparseArray<FRagdoll> Ragdolls;

	FCriticalSection ContactLock;
	TArray<FSphJoltImpact> PendingImpacts;

	BodyInterface& BI() { return System->GetBodyInterface(); }

	// --- ContactListener (physics threads) ---
	void Record(const Body& A, const Body& B, const ContactManifold& M, bool bNew)
	{
		const uint64 UA = A.GetUserData(), UB = B.GetUserData();
		const bool RA = IsRagdollData(UA), RB = IsRagdollData(UB);
		if (!RA && !RB) return;
		FScopeLock Lock(&ContactLock);
		auto Mark = [this](uint64 U)
		{
			const int32 H = RagdollOf(U), Bd = BodyOf(U);
			if (Ragdolls.IsValidIndex(H) && Ragdolls[H].Contact.IsValidIndex(Bd)) Ragdolls[H].Contact[Bd] = 1;
		};
		if (RA) Mark(UA);
		if (RB) Mark(UB);
		if (!bNew || (RA && RB && RagdollOf(UA) == RagdollOf(UB))) return; // self contacts are not impacts
		const Vec3 RelV = B.GetPointVelocity(M.GetWorldSpaceContactPointOn2(0)) - A.GetPointVelocity(M.GetWorldSpaceContactPointOn1(0));
		const float Approach = -RelV.Dot(M.mWorldSpaceNormal); // > 0 when approaching (normal points from A to B)
		const Vec3 P = Vec3(M.GetWorldSpaceContactPointOn1(0));
		auto Push = [&](uint64 U, const Body& Other, float Sign)
		{
			FSphJoltImpact I; I.Ragdoll = RagdollOf(U); I.Body = BodyOf(U); I.PointWorld = ToU(P);
			I.Normal = FVector(M.mWorldSpaceNormal.GetX(), M.mWorldSpaceNormal.GetY(), M.mWorldSpaceNormal.GetZ()) * Sign;
			I.Speed = FMath::Abs(Approach); I.bOtherIsStatic = Other.IsStatic();
			PendingImpacts.Add(I);
		};
		if (RA) Push(UA, B, -1.f);
		if (RB) Push(UB, A, 1.f);
	}
	virtual void OnContactAdded(const Body& A, const Body& B, const ContactManifold& M, ContactSettings&) override { Record(A, B, M, true); }
	virtual void OnContactPersisted(const Body& A, const Body& B, const ContactManifold& M, ContactSettings&) override { Record(A, B, M, false); }

	static RefConst<Shape> MakeShape(const FSphJoltShape& S)
	{
		RefConst<Shape> Inner;
		const float R = FMath::Max(S.Radius * CmToM, 0.005f);
		switch (S.Type)
		{
		case FSphJoltShape::EType::Sphere: Inner = new SphereShape(R); break;
		case FSphJoltShape::EType::Capsule:
			Inner = S.HalfLength > 0.1f ? RefConst<Shape>(new CapsuleShape(S.HalfLength * CmToM, R)) : RefConst<Shape>(new SphereShape(R));
			break;
		case FSphJoltShape::EType::TaperedCapsule:
		{
			TaperedCapsuleShapeSettings TS(FMath::Max(S.HalfLength * CmToM, 0.005f), FMath::Max(S.Radius1 * CmToM, 0.005f), R);
			ShapeSettings::ShapeResult Res = TS.Create();
			Inner = Res.IsValid() ? Res.Get() : RefConst<Shape>(new SphereShape(R));
			break;
		}
		case FSphJoltShape::EType::Box:
		{
			const Vec3 H = ToJ(S.HalfExtent);
			const float CR = FMath::Min(0.02f, 0.5f * FMath::Min3(H.GetX(), H.GetY(), H.GetZ()));
			Inner = new BoxShape(H, CR);
			break;
		}
		}
		// Unreal capsules run along the element's local Z; Jolt capsules along local Y: rotate +90 deg about X (Y -> Z).
		Quat Rot = ToJ(S.Local.GetRotation());
		if (S.Type == FSphJoltShape::EType::Capsule || S.Type == FSphJoltShape::EType::TaperedCapsule)
		{
			Rot = Rot * Quat::sRotation(Vec3::sAxisX(), 0.5f * JPH_PI);
		}
		return new RotatedTranslatedShape(ToJ(S.Local.GetLocation()), Rot, Inner);
	}
};

bool FSphJoltWorld::GGravityCancelSubtract = true;
FSphJoltWorld::FSphJoltWorld() {}
FSphJoltWorld::~FSphJoltWorld() { Shutdown(); }

bool FSphJoltWorld::Init(int32 NumWorkerThreads)
{
	if (Impl) return true;
	AcquireJoltRuntime();
	Impl = new FImpl();
	Impl->Temp = MakeUnique<TempAllocatorImpl>(16 * 1024 * 1024);
	Impl->Jobs = MakeUnique<JobSystemThreadPool>(cMaxPhysicsJobs, cMaxPhysicsBarriers, FMath::Clamp(NumWorkerThreads, 1, 16));
	Impl->System = MakeUnique<PhysicsSystem>();
	Impl->System->Init(8192, 0, 16384, 16384, Impl->BPInterface, Impl->ObjVsBP, Impl->PairFilter);
	Impl->System->SetGravity(Vec3(0.f, 0.f, -9.81f));
	Impl->System->SetContactListener(Impl);
	return true;
}

void FSphJoltWorld::Shutdown()
{
	if (!Impl) return;
	for (auto It = Impl->Ragdolls.CreateIterator(); It; ++It) { It->Doll->RemoveFromPhysicsSystem(); }
	Impl->Ragdolls.Empty();
	for (const BodyID& Id : Impl->Boxes) { Impl->BI().RemoveBody(Id); Impl->BI().DestroyBody(Id); }
	Impl->Boxes.Empty();
	Impl->System.Reset();
	Impl->Jobs.Reset();
	Impl->Temp.Reset();
	delete Impl;
	Impl = nullptr;
	ReleaseJoltRuntime();
}

int32 FSphJoltWorld::AddStaticBox(const FTransform& WorldTM, const FVector& HalfExtentCm, float Friction)
{
	if (!Impl) return INDEX_NONE;
	FSphJoltShape S; S.Type = FSphJoltShape::EType::Box; S.HalfExtent = HalfExtentCm * WorldTM.GetScale3D().GetAbs();
	const Vec3 H = ToJ(S.HalfExtent);
	BodyCreationSettings BCS(new BoxShape(H, FMath::Min(0.02f, 0.5f * FMath::Min3(H.GetX(), H.GetY(), H.GetZ()))), ToJ(WorldTM.GetLocation()), ToJ(WorldTM.GetRotation()), EMotionType::Static, Layers::NON_MOVING);
	BCS.mFriction = Friction;
	const BodyID Id = Impl->BI().CreateAndAddBody(BCS, EActivation::DontActivate);
	return Impl->Boxes.Add(Id);
}

int32 FSphJoltWorld::AddKinematicBox(const FTransform& WorldTM, const FVector& HalfExtentCm)
{
	if (!Impl) return INDEX_NONE;
	const Vec3 H = ToJ(HalfExtentCm * WorldTM.GetScale3D().GetAbs());
	BodyCreationSettings BCS(new BoxShape(H, 0.02f), ToJ(WorldTM.GetLocation()), ToJ(WorldTM.GetRotation()), EMotionType::Kinematic, Layers::MOVING);
	const BodyID Id = Impl->BI().CreateAndAddBody(BCS, EActivation::Activate);
	return Impl->Boxes.Add(Id);
}

void FSphJoltWorld::MoveKinematic(int32 BoxId, const FTransform& TargetWorldTM, float Dt)
{
	if (!Impl || !Impl->Boxes.IsValidIndex(BoxId) || Dt <= 0.f) return;
	Impl->BI().MoveKinematic(Impl->Boxes[BoxId], ToJ(TargetWorldTM.GetLocation()), ToJ(TargetWorldTM.GetRotation()), Dt);
}

void FSphJoltWorld::OptimizeBroadPhase() { if (Impl) Impl->System->OptimizeBroadPhase(); }

int32 FSphJoltWorld::CreateRagdoll(const FSphJoltRagdollDesc& Desc, uint32 CollisionGroup)
{
	if (!Impl || Desc.Bodies.Num() == 0) return INDEX_NONE;
	FImpl::FRagdoll R;
	R.Settings = new RagdollSettings();
	R.Settings->mSkeleton = new Skeleton();
	for (const FSphJoltBodyDesc& B : Desc.Bodies)
	{
		R.Settings->mSkeleton->AddJoint(TCHAR_TO_UTF8(*B.Name.ToString()), B.Parent);
	}
	R.Settings->mParts.resize(Desc.Bodies.Num());
	const int32 Handle = Impl->Ragdolls.Add(FImpl::FRagdoll());
	for (int32 i = 0; i < Desc.Bodies.Num(); ++i)
	{
		const FSphJoltBodyDesc& B = Desc.Bodies[i];
		RagdollSettings::Part& P = R.Settings->mParts[i];
		RefConst<Shape> S;
		if (B.Shapes.Num() == 1) S = FImpl::MakeShape(B.Shapes[0]);
		else
		{
			StaticCompoundShapeSettings C;
			for (const FSphJoltShape& Sh : B.Shapes) C.AddShape(Vec3::sZero(), Quat::sIdentity(), FImpl::MakeShape(Sh));
			ShapeSettings::ShapeResult Res = C.Create();
			S = Res.IsValid() ? Res.Get() : RefConst<Shape>(new SphereShape(0.05f));
		}
		P.SetShape(S);
		P.mPosition = ToJ(B.BindWorld.GetLocation());
		P.mRotation = ToJ(B.BindWorld.GetRotation());
		P.mMotionType = EMotionType::Dynamic;
		P.mObjectLayer = Layers::MOVING;
		P.mOverrideMassProperties = EOverrideMassProperties::CalculateInertia;
		P.mMassPropertiesOverride.mMass = FMath::Max(B.MassKg, 0.05f);
		P.mMaxLinearVelocity = Desc.MaxLinearVelocity;
		P.mLinearDamping = 0.05f;
		P.mAngularDamping = 0.1f;
		P.mFriction = 0.8f;
		P.mUserData = PackRagdoll(Handle, i);
		R.Mass.Add(P.mMassPropertiesOverride.mMass);
	}
	// Joints: one swing-twist constraint per child body, frames given in world space at bind.
	for (const FSphJoltJointDesc& J : Desc.Joints)
	{
		if (!Desc.Bodies.IsValidIndex(J.Child) || Desc.Bodies[J.Child].Parent == INDEX_NONE) continue;
		Ref<SwingTwistConstraintSettings> C = new SwingTwistConstraintSettings();
		C->mSpace = EConstraintSpace::WorldSpace;
		C->mPosition1 = ToJ(J.ParentFrameWorld.GetLocation());
		C->mTwistAxis1 = DirToJ(J.ParentFrameWorld.GetUnitAxis(EAxis::X));
		C->mPlaneAxis1 = DirToJ(J.ParentFrameWorld.GetUnitAxis(EAxis::Y));
		C->mPosition2 = ToJ(J.ChildFrameWorld.GetLocation());
		C->mTwistAxis2 = DirToJ(J.ChildFrameWorld.GetUnitAxis(EAxis::X));
		C->mPlaneAxis2 = DirToJ(J.ChildFrameWorld.GetUnitAxis(EAxis::Y));
		C->mNormalHalfConeAngle = FMath::DegreesToRadians(FMath::Clamp(J.Swing1Deg, 0.5f, 179.f));
		C->mPlaneHalfConeAngle = FMath::DegreesToRadians(FMath::Clamp(J.Swing2Deg, 0.5f, 179.f));
		C->mTwistMinAngle = -FMath::DegreesToRadians(FMath::Clamp(J.TwistDeg, 0.5f, 179.f));
		C->mTwistMaxAngle = -C->mTwistMinAngle;
		C->mMaxFrictionTorque = 2.f;
		R.Settings->mParts[J.Child].mToParent = C;
	}
	// Any child without a joint description keeps a loose ball joint at its own origin (never an unconnected limb).
	for (int32 i = 0; i < Desc.Bodies.Num(); ++i)
	{
		if (Desc.Bodies[i].Parent != INDEX_NONE && R.Settings->mParts[i].mToParent == nullptr)
		{
			Ref<SwingTwistConstraintSettings> C = new SwingTwistConstraintSettings();
			C->mSpace = EConstraintSpace::WorldSpace;
			C->mPosition1 = C->mPosition2 = ToJ(Desc.Bodies[i].BindWorld.GetLocation());
			C->mTwistAxis1 = C->mTwistAxis2 = DirToJ(Desc.Bodies[i].BindWorld.GetUnitAxis(EAxis::X));
			C->mPlaneAxis1 = C->mPlaneAxis2 = DirToJ(Desc.Bodies[i].BindWorld.GetUnitAxis(EAxis::Y));
			C->mNormalHalfConeAngle = C->mPlaneHalfConeAngle = FMath::DegreesToRadians(30.f);
			C->mTwistMinAngle = -FMath::DegreesToRadians(20.f); C->mTwistMaxAngle = FMath::DegreesToRadians(20.f);
			R.Settings->mParts[i].mToParent = C;
		}
	}
	R.Settings->DisableParentChildCollisions();
	if (const GroupFilterTable* GF = static_cast<const GroupFilterTable*>(R.Settings->mParts[0].mCollisionGroup.GetGroupFilter()))
	{
		GroupFilterTable* Mut = const_cast<GroupFilterTable*>(GF);
		for (const TPair<int32, int32>& P : Desc.NoCollisionPairs) Mut->DisableCollision(CollisionGroup::SubGroupID(P.Key), CollisionGroup::SubGroupID(P.Value));
	}
	R.Settings->CalculateBodyIndexToConstraintIndex();
	R.Settings->CalculateConstraintIndexToBodyIdxPair();
	R.Doll = R.Settings->CreateRagdoll(CollisionGroup::GroupID(CollisionGroup), uint64(Handle), Impl->System.Get());
	if (R.Doll == nullptr) { Impl->Ragdolls.RemoveAt(Handle); return INDEX_NONE; }
	// CreateRagdoll writes the same user data into every body; give each body its own (ragdoll handle + body index) for contacts.
	for (int32 i = 0; i < int32(R.Doll->GetBodyCount()); ++i) { Impl->BI().SetUserData(R.Doll->GetBodyID(i), PackRagdoll(Handle, i)); }
	R.Doll->AddToPhysicsSystem(EActivation::Activate);
	R.Contact.Init(0, Desc.Bodies.Num());
	Impl->Ragdolls[Handle] = MoveTemp(R);
	return Handle;
}

void FSphJoltWorld::DestroyRagdoll(int32 Handle)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return;
	Impl->Ragdolls[Handle].Doll->RemoveFromPhysicsSystem();
	Impl->Ragdolls.RemoveAt(Handle);
}

int32 FSphJoltWorld::NumBodies(int32 Handle) const
{
	return (Impl && Impl->Ragdolls.IsValidIndex(Handle)) ? int32(Impl->Ragdolls[Handle].Doll->GetBodyCount()) : 0;
}

FTransform FSphJoltWorld::GetBodyTransform(int32 Handle, int32 Body) const
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return FTransform::Identity;
	RVec3 P; Quat Q;
	Impl->System->GetBodyInterface().GetPositionAndRotation(Impl->Ragdolls[Handle].Doll->GetBodyID(Body), P, Q);
	return FTransform(ToU(Q), ToU(Vec3(P)));
}

FVector FSphJoltWorld::GetBodyCenterOfMass(int32 Handle, int32 Body) const
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return FVector::ZeroVector;
	return ToU(Vec3(Impl->System->GetBodyInterface().GetCenterOfMassPosition(Impl->Ragdolls[Handle].Doll->GetBodyID(Body))));
}

float FSphJoltWorld::GetBodyMass(int32 Handle, int32 Body) const
{
	return (Impl && Impl->Ragdolls.IsValidIndex(Handle) && Impl->Ragdolls[Handle].Mass.IsValidIndex(Body)) ? Impl->Ragdolls[Handle].Mass[Body] : 0.f;
}

void FSphJoltWorld::TeleportToPose(int32 Handle, const TArray<FTransform>& BodyWorld)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return;
	Ragdoll& D = *Impl->Ragdolls[Handle].Doll;
	BodyInterface& BI = Impl->BI();
	for (int32 i = 0; i < int32(D.GetBodyCount()) && i < BodyWorld.Num(); ++i)
	{
		BI.SetPositionRotationAndVelocity(D.GetBodyID(i), ToJ(BodyWorld[i].GetLocation()), ToJ(BodyWorld[i].GetRotation()), Vec3::sZero(), Vec3::sZero());
	}
	D.ResetWarmStart();
	D.Activate();
}

void FSphJoltWorld::DriveSoftKeyframed(int32 Handle, const TArray<FTransform>& TargetWorld, const TArray<float>& Strength, float Dt)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle) || Dt <= 0.f) return;
	Ragdoll& D = *Impl->Ragdolls[Handle].Doll;
	BodyInterface& BI = Impl->BI();
	const Vec3 G = Impl->System->GetGravity();
	for (int32 i = 0; i < int32(D.GetBodyCount()) && i < TargetWorld.Num(); ++i)
	{
		const float S = Strength.IsValidIndex(i) ? FMath::Clamp(Strength[i], 0.f, 1.f) : 1.f;
		if (S <= 0.f) continue;
		const BodyID Id = D.GetBodyID(i);
		Vec3 V0, W0; BI.GetLinearAndAngularVelocity(Id, V0, W0);
		RVec3 P; Quat Q; BI.GetPositionAndRotation(Id, P, Q);
		// Velocity that reaches the target in Dt (same math as Body::MoveKinematic, on the body origin which is the bone origin).
		const Vec3 TargetP = ToJ(TargetWorld[i].GetLocation());
		const Quat TargetQ = ToJ(TargetWorld[i].GetRotation());
		const Vec3 VLin = (TargetP - Vec3(P)) / Dt;
		Quat Delta = TargetQ * Q.Conjugated();
		if (Delta.GetW() < 0.f) Delta = -Delta;
		Vec3 Axis; float Angle; Delta.GetAxisAngle(Axis, Angle);
		const Vec3 VAng = Angle > 1.0e-6f ? Axis * (Angle / Dt) : Vec3::sZero();
		// The origin velocity has to be converted to a centre-of-mass velocity: v_com = v_origin + w x (com - origin).
		const Vec3 Com = Vec3(BI.GetCenterOfMassPosition(Id));
		const Vec3 VCom = VLin + VAng.Cross(Com - Vec3(P));
		// Jolt adds g dt during the step; cancel it so the body reaches the target (the Jolt sample adds +g dt, A/B below)
		const Vec3 V = V0 + (VCom - V0) * S + (GGravityCancelSubtract ? -G : G) * (Dt * S);
		const Vec3 W = W0 + (VAng - W0) * S;
		BI.SetLinearAndAngularVelocity(Id, V, W);
	}
}

void FSphJoltWorld::DriveMotors(int32 Handle, const TArray<FTransform>& TargetWorld, const TArray<float>& Strength, float Frequency, float Damping, float TorquePerKg)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return;
	FImpl::FRagdoll& R = Impl->Ragdolls[Handle];
	const Skeleton& Sk = *R.Settings->GetSkeleton();
	for (int32 i = 0; i < Sk.GetJointCount() && i < TargetWorld.Num(); ++i)
	{
		const int32 C = R.Settings->GetConstraintIndexForBodyIndex(i);
		const int32 Parent = Sk.GetJoint(i).mParentJointIndex;
		if (C < 0 || Parent < 0) continue;
		TwoBodyConstraint* TC = R.Doll->GetConstraint(C);
		if (TC->GetSubType() != EConstraintSubType::SwingTwist) continue;
		SwingTwistConstraint* ST = static_cast<SwingTwistConstraint*>(TC);
		const float S = Strength.IsValidIndex(i) ? FMath::Clamp(Strength[i], 0.f, 1.f) : 1.f;
		const float Torque = TorquePerKg * R.Mass[i] * S;
		for (MotorSettings* MS : { &ST->GetSwingMotorSettings(), &ST->GetTwistMotorSettings() })
		{
			MS->mSpringSettings.mMode = ESpringMode::FrequencyAndDamping;
			MS->mSpringSettings.mFrequency = FMath::Max(Frequency * S, 0.01f);
			MS->mSpringSettings.mDamping = Damping;
			MS->SetTorqueLimit(Torque);
		}
		// Target: child rotation relative to parent (R_child = R_parent * T).
		const FQuat Rel = TargetWorld[Parent].GetRotation().Inverse() * TargetWorld[i].GetRotation();
		ST->SetSwingMotorState(EMotorState::Position);
		ST->SetTwistMotorState(EMotorState::Position);
		ST->SetTargetOrientationBS(ToJ(Rel));
	}
}

void FSphJoltWorld::MotorsOff(int32 Handle)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return;
	Ragdoll& D = *Impl->Ragdolls[Handle].Doll;
	for (int32 c = 0; c < int32(D.GetConstraintCount()); ++c)
	{
		if (D.GetConstraint(c)->GetSubType() == EConstraintSubType::SwingTwist)
		{
			SwingTwistConstraint* ST = static_cast<SwingTwistConstraint*>(D.GetConstraint(c));
			ST->SetSwingMotorState(EMotorState::Off);
			ST->SetTwistMotorState(EMotorState::Off);
		}
	}
}

void FSphJoltWorld::AddImpulse(int32 Handle, int32 Body, const FVector& ImpulseSI, const FVector& PointWorldCm)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return;
	Ragdoll& D = *Impl->Ragdolls[Handle].Doll;
	if (Body < 0 || Body >= int32(D.GetBodyCount())) return;
	Impl->BI().AddImpulse(D.GetBodyID(Body), DirToJ(ImpulseSI), RVec3(ToJ(PointWorldCm)));
}

void FSphJoltWorld::AddVelocityAll(int32 Handle, const FVector& DeltaVelocityCmS)
{
	if (!Impl || !Impl->Ragdolls.IsValidIndex(Handle)) return;
	Impl->Ragdolls[Handle].Doll->AddLinearVelocity(ToJ(DeltaVelocityCmS));
}

bool FSphJoltWorld::BodyHadContact(int32 Handle, int32 Body) const
{
	return Impl && Impl->Ragdolls.IsValidIndex(Handle) && Impl->Ragdolls[Handle].Contact.IsValidIndex(Body) && Impl->Ragdolls[Handle].Contact[Body] != 0;
}

void FSphJoltWorld::Step(float Dt)
{
	if (!Impl || Dt <= 0.f) return;
	for (auto It = Impl->Ragdolls.CreateIterator(); It; ++It) { FMemory::Memzero(It->Contact.GetData(), It->Contact.Num()); }
	const int32 CollisionSteps = FMath::Clamp(FMath::CeilToInt(Dt * 60.f), 1, 4);
	const double T0 = FPlatformTime::Seconds();
	Impl->System->Update(FMath::Min(Dt, 1.f / 15.f), CollisionSteps, Impl->Temp.Get(), Impl->Jobs.Get());
	StepMs = (FPlatformTime::Seconds() - T0) * 1000.0;
}

void FSphJoltWorld::ConsumeImpacts(TArray<FSphJoltImpact>& Out)
{
	if (!Impl) return;
	FScopeLock Lock(&Impl->ContactLock);
	Out = MoveTemp(Impl->PendingImpacts);
	Impl->PendingImpacts.Reset();
}

int32 FSphJoltWorld::NumAllBodies() const { return Impl ? int32(Impl->System->GetNumBodies()) : 0; }
