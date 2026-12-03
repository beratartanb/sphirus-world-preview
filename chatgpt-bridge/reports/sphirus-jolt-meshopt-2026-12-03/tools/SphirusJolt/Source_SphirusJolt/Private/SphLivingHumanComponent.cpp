// SphLivingHumanComponent.cpp - see header.
#include "SphLivingHumanComponent.h"
#include "SphJoltSubsystem.h"
#include "Animation/AnimSequence.h"
#include "Animation/AnimationAsset.h"
#include "BoneIndices.h"
#include "Components/PoseableMeshComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/CapsuleComponent.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/World.h"
#include "GameFramework/Character.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "PhysicsEngine/PhysicsAsset.h"
#include "PhysicsEngine/SkeletalBodySetup.h"
#include "PhysicsEngine/PhysicsConstraintTemplate.h"
#include "PhysicsEngine/BodyInstance.h"
#include "ReferenceSkeleton.h"
#include "HAL/PlatformTime.h"
#include "HAL/IConsoleManager.h"

DEFINE_LOG_CATEGORY_STATIC(LogSphHuman, Log, All);
// Chaos cost A/B (lab): hit notifies, game-thread velocity drive, collisions between different characters' bodies
static TAutoConsoleVariable<int32> CVarSphChaosNotify(TEXT("sph.Human.ChaosNotify"), 1, TEXT("Chaos backend: rigid-body hit notifies on the body (1) or off (0)."));
static TAutoConsoleVariable<int32> CVarSphChaosDrive(TEXT("sph.Human.ChaosDrive"), 1, TEXT("Chaos backend: velocity drive toward the animation (1) or none (0, plain ragdoll)."));
static TAutoConsoleVariable<int32> CVarSphChaosBodyVsBody(TEXT("sph.Human.ChaosBodyVsBody"), 1, TEXT("Chaos backend: bodies collide with PhysicsBody channel (1) or ignore it (0)."));
static TAutoConsoleVariable<int32> CVarSphChaosGrandparentFilter(TEXT("sph.Human.ChaosGrandparentFilter"), 1, TEXT("Chaos backend: also disable collision between bodies two joints apart (Jolt-lab method) (1) or Physics Asset table only (0)."));
static TAutoConsoleVariable<int32> CVarSphGravityCancel(TEXT("sph.Jolt.GravityCancel"), 1, TEXT("Soft keyframe gravity cancel in Jolt: 1 = -g dt (correct), 0 = +g dt (as the Jolt SoftKeyframedRig sample). A/B only."));

void FSphHumanPostPhysicsTick::ExecuteTick(float DeltaTime, ELevelTick TickType, ENamedThreads::Type CurrentThread, const FGraphEventRef& MyCompletionGraphEvent)
{
	if (Owner && IsValid(Owner)) Owner->PostPhysicsTick(DeltaTime);
}

USphLivingHumanComponent::USphLivingHumanComponent()
{
	PrimaryComponentTick.bCanEverTick = true;
	PrimaryComponentTick.TickGroup = TG_PrePhysics;
	PostTick.bCanEverTick = true;          // SetupActorComponentTickFunction refuses a tick function without this
	PostTick.bStartWithTickEnabled = true;
	PostTick.TickGroup = TG_PostPhysics;
	for (int32 r = 0; r < NumRegions; ++r) { RegionStrength[r] = BaseStrength[r] = 1.f; }
	BaseStrength[Core] = 0.95f; BaseStrength[Head] = 0.9f; BaseStrength[ArmL] = BaseStrength[ArmR] = 0.85f; BaseStrength[LegL] = BaseStrength[LegR] = 0.97f;
}

void USphLivingHumanComponent::RegisterComponentTickFunctions(bool bRegister)
{
	Super::RegisterComponentTickFunctions(bRegister);
	if (bRegister)
	{
		if (SetupActorComponentTickFunction(&PostTick))
		{
			PostTick.Owner = this;
			PostTick.TickGroup = TG_PostPhysics;
			PostTick.AddPrerequisite(this, PrimaryComponentTick);
		}
	}
	else if (PostTick.IsTickFunctionRegistered())
	{
		PostTick.UnRegisterTickFunction();
	}
}

uint8 USphLivingHumanComponent::RegionOfBone(const FString& B)
{
	const bool L = B.EndsWith(TEXT("_l")), R = B.EndsWith(TEXT("_r"));
	if (B.StartsWith(TEXT("clavicle")) || B.StartsWith(TEXT("upperarm")) || B.StartsWith(TEXT("lowerarm")) || B.StartsWith(TEXT("hand"))) return L ? ArmL : (R ? ArmR : Core);
	if (B.StartsWith(TEXT("thigh")) || B.StartsWith(TEXT("calf")) || B.StartsWith(TEXT("foot")) || B.StartsWith(TEXT("ball"))) return L ? LegL : (R ? LegR : Core);
	if (B.StartsWith(TEXT("neck")) || B.StartsWith(TEXT("head"))) return Head;
	return Core;
}

// de Leva (1996) female segment mass fractions; a category is split evenly among the physics bodies that belong to it.
float USphLivingHumanComponent::SegmentFraction(const FString& B)
{
	if (B.StartsWith(TEXT("pelvis"))) return 0.1247f;
	if (B == TEXT("spine_01") || B == TEXT("spine_02")) return 0.1465f;            // abdomen (middle trunk)
	if (B.StartsWith(TEXT("spine")) || B.StartsWith(TEXT("clavicle"))) return 0.1545f; // thorax (upper trunk)
	if (B.StartsWith(TEXT("neck")) || B.StartsWith(TEXT("head"))) return 0.0668f;
	if (B.StartsWith(TEXT("upperarm"))) return 0.0255f;
	if (B.StartsWith(TEXT("lowerarm"))) return 0.0138f;
	if (B.StartsWith(TEXT("hand"))) return 0.0056f;
	if (B.StartsWith(TEXT("thigh"))) return 0.1478f;
	if (B.StartsWith(TEXT("calf"))) return 0.0481f;
	if (B.StartsWith(TEXT("foot")) || B.StartsWith(TEXT("ball"))) return 0.0129f;
	return 0.01f;
}

static FString CategoryKey(const FString& B)
{
	FString Cat = B;
	if (B.StartsWith(TEXT("pelvis"))) Cat = TEXT("lowtrunk");
	else if (B == TEXT("spine_01") || B == TEXT("spine_02")) Cat = TEXT("midtrunk");
	else if (B.StartsWith(TEXT("spine")) || B.StartsWith(TEXT("clavicle"))) Cat = TEXT("uptrunk");
	else if (B.StartsWith(TEXT("neck")) || B.StartsWith(TEXT("head"))) Cat = TEXT("head");
	else if (B.StartsWith(TEXT("foot")) || B.StartsWith(TEXT("ball"))) Cat = B.EndsWith(TEXT("_l")) ? TEXT("foot_l") : TEXT("foot_r");
	return Cat;
}

FTransform USphLivingHumanComponent::MeshToWorld() const
{
	const AActor* O = GetOwner();
	return O ? MeshOffset * O->GetActorTransform() : MeshOffset;
}

float USphLivingHumanComponent::GroundZ(const FVector& At) const
{
	FHitResult Hit;
	FCollisionQueryParams Q(TEXT("SphHumanGround"), false, GetOwner());
	if (GetWorld()->LineTraceSingleByChannel(Hit, At + FVector(0, 0, 60), At - FVector(0, 0, 400), ECC_Visibility, Q)) return Hit.ImpactPoint.Z;
	// no ground under the point: report the point itself (never a far-below value - the ragdoll capsule follow would chase it out of the world)
	return At.Z;
}

void USphLivingHumanComponent::BuildSkeleton()
{
	const FReferenceSkeleton& Ref = Mesh->GetRefSkeleton();
	const FReferenceSkeleton& SkelRef = Mesh->GetSkeleton()->GetReferenceSkeleton();
	const int32 N = Ref.GetNum();
	BoneNames.SetNum(N); BoneParent.SetNum(N); SkelIndex.SetNum(N);
	for (int32 i = 0; i < N; ++i)
	{
		BoneNames[i] = Ref.GetBoneName(i);
		BoneParent[i] = Ref.GetParentIndex(i);
		SkelIndex[i] = SkelRef.FindBoneIndex(BoneNames[i]);
	}
	AnimLocal = Ref.GetRefBonePose();
	AnimLocal[0] = FTransform::Identity;
	AnimCS.SetNum(N); AnimWorld.SetNum(N); OutCS.SetNum(N); PrevOutRel.SetNum(N);
	const TCHAR* Feet[4] = { TEXT("foot_l"), TEXT("foot_r"), TEXT("ball_l"), TEXT("ball_r") };
	for (int32 f = 0; f < 4; ++f) FootBones[f] = Ref.FindBoneIndex(Feet[f]);
}

static void SampleInto(const UAnimSequence* A, float T, const TArray<int32>& SkelIndex, const TArray<FTransform>& RefPose, TArray<FTransform>& Out)
{
	Out.SetNum(SkelIndex.Num());
	const FAnimExtractContext Ctx(double(T), false, FDeltaTimeRecord(), true);
	for (int32 i = 0; i < SkelIndex.Num(); ++i)
	{
		if (A && SkelIndex[i] != INDEX_NONE) A->GetBoneTransform(Out[i], FSkeletonPoseBoneIndex(SkelIndex[i]), Ctx, false);
		else Out[i] = RefPose[i];
	}
	Out[0] = FTransform::Identity; // in place: the capsule owns translation
}

static void BlendAdd(TArray<FTransform>& Acc, const TArray<FTransform>& S, float W, bool bFirst)
{
	for (int32 i = 0; i < S.Num(); ++i)
	{
		if (bFirst) { Acc[i] = FTransform(S[i].GetRotation() * W, S[i].GetTranslation() * W, S[i].GetScale3D() * W); continue; }
		FQuat Q = S[i].GetRotation();
		if ((Acc[i].GetRotation() | Q) < 0.f) Q = -Q;
		Acc[i].SetRotation(Acc[i].GetRotation() + Q * W);
		Acc[i].SetTranslation(Acc[i].GetTranslation() + S[i].GetTranslation() * W);
		Acc[i].SetScale3D(Acc[i].GetScale3D() + S[i].GetScale3D() * W);
	}
}

void USphLivingHumanComponent::EvaluateAnimation(float Dt)
{
	const TArray<FTransform>& RefPose = Mesh->GetRefSkeleton().GetRefBonePose();
	if (State == ESphHumanState::GettingUp && GetupAnim)
	{
		SampleInto(GetupAnim, FMath::Min(GetupTime, GetupAnim->GetPlayLength()), SkelIndex, RefPose, AnimLocal);
		return;
	}
	if (State == ESphHumanState::Ragdoll) return; // keep the last pose as the (weak) motor target
	const FVector V = GetOwner()->GetVelocity();
	const float Speed = FVector(V.X, V.Y, 0.f).Size();
	float WIdle = 0.f, WWalk = 0.f, WRun = 0.f;
	if (Speed <= WalkSpeed) { const float A = FMath::Clamp(Speed / WalkSpeed, 0.f, 1.f); WIdle = 1.f - A; WWalk = A; }
	else { const float B = FMath::Clamp((Speed - WalkSpeed) / (RunSpeed - WalkSpeed), 0.f, 1.f); WWalk = 1.f - B; WRun = B; }
	const float WalkLen = WalkAnim ? WalkAnim->GetPlayLength() : 1.f, RunLen = RunAnim ? RunAnim->GetPlayLength() : 1.f;
	const float Cycle = FMath::Lerp(WalkLen, RunLen, WRun / FMath::Max(WWalk + WRun, 1e-3f));
	if (WWalk + WRun > 0.01f) Phase = FMath::Fmod(Phase + Dt / FMath::Max(Cycle, 0.1f), 1.f);
	IdleTime += Dt;
	TArray<FTransform> S;
	bool bFirst = true;
	auto Add = [&](UAnimSequence* A, float T, float W)
	{
		if (W <= 0.001f || !A) return;
		SampleInto(A, T, SkelIndex, RefPose, S);
		BlendAdd(AnimLocal, S, W, bFirst);
		bFirst = false;
	};
	Add(IdleAnim, IdleAnim ? FMath::Fmod(IdleTime, IdleAnim->GetPlayLength()) : 0.f, WIdle);
	Add(WalkAnim, Phase * WalkLen, WWalk);
	Add(RunAnim, Phase * RunLen, WRun);
	if (bFirst) { AnimLocal = RefPose; AnimLocal[0] = FTransform::Identity; return; }
	for (FTransform& T : AnimLocal) { FQuat Q = T.GetRotation(); Q.Normalize(); T.SetRotation(Q); }
}

void USphLivingHumanComponent::ComputeTargets()
{
	const FTransform MW = MeshToWorld();
	for (int32 i = 0; i < AnimLocal.Num(); ++i)
	{
		AnimCS[i] = BoneParent[i] == INDEX_NONE ? AnimLocal[i] : AnimLocal[i] * AnimCS[BoneParent[i]];
		AnimWorld[i] = AnimCS[i] * MW;
	}
	for (int32 b = 0; b < BodyBone.Num(); ++b) BodyTarget[b] = AnimWorld[BodyBone[b]];
}

void USphLivingHumanComponent::BuildBodies()
{
	BodyBone.Reset(); BoneBody.Init(INDEX_NONE, BoneNames.Num());
	if (!PhysicsAsset) return;
	for (const USkeletalBodySetup* BS : PhysicsAsset->SkeletalBodySetups)
	{
		const int32 Bone = BS ? BoneNames.IndexOfByKey(BS->BoneName) : INDEX_NONE;
		if (Bone != INDEX_NONE) BodyBone.Add(Bone);
	}
	BodyBone.Sort();
	for (int32 b = 0; b < BodyBone.Num(); ++b) BoneBody[BodyBone[b]] = b;
	const int32 NB = BodyBone.Num();
	BodyRegion.SetNum(NB); BodyMass.SetNum(NB); BodyStrength.Init(1.f, NB); BodyTarget.SetNum(NB); BodyWorld.SetNum(NB);
	TMap<FString, int32> CatCount;
	for (int32 b = 0; b < NB; ++b) CatCount.FindOrAdd(CategoryKey(BoneNames[BodyBone[b]].ToString()))++;
	float Sum = 0.f;
	for (int32 b = 0; b < NB; ++b)
	{
		const FString Nm = BoneNames[BodyBone[b]].ToString();
		BodyRegion[b] = RegionOfBone(Nm);
		BodyMass[b] = SegmentFraction(Nm) / float(CatCount[CategoryKey(Nm)]);
		Sum += BodyMass[b];
		if (Nm == TEXT("pelvis")) PelvisBody = b;
		if (Nm == TEXT("head")) HeadBody = b;
	}
	for (float& M : BodyMass) M *= TotalMassKg / FMath::Max(Sum, 1e-3f);
	if (PelvisBody != INDEX_NONE)
	{
		PelvisFrontLocal = AnimCS[BodyBone[PelvisBody]].GetRotation().Inverse().RotateVector(FVector(0.f, 1.f, 0.f)); // mesh forward is +Y
	}
}

void USphLivingHumanComponent::CreateBackend()
{
	AActor* Owner = GetOwner();
	ACharacter* Char = Cast<ACharacter>(Owner);
	if (Backend == ESphHumanBackend::Jolt && !USphJoltSubsystem::IsJoltEnabled()) Backend = ESphHumanBackend::Chaos; // disabled -> fall back
	if (Backend == ESphHumanBackend::Jolt)
	{
		USphJoltSubsystem* Sub = GetWorld()->GetSubsystem<USphJoltSubsystem>();
		if (!Sub) { Backend = ESphHumanBackend::Chaos; }
		else
		{
			FSphJoltRagdollDesc D;
			for (int32 b = 0; b < BodyBone.Num(); ++b)
			{
				FSphJoltBodyDesc& BD = D.Bodies.AddDefaulted_GetRef();
				BD.Name = BoneNames[BodyBone[b]];
				int32 P = BoneParent[BodyBone[b]];
				while (P != INDEX_NONE && BoneBody[P] == INDEX_NONE) P = BoneParent[P];
				BD.Parent = P == INDEX_NONE ? INDEX_NONE : BoneBody[P];
				BD.BindWorld = BodyTarget[b];
				BD.MassKg = BodyMass[b];
				const USkeletalBodySetup* BS = PhysicsAsset->SkeletalBodySetups[PhysicsAsset->FindBodyIndex(BD.Name)];
				for (const FKSphylElem& E : BS->AggGeom.SphylElems)
				{
					FSphJoltShape& S = BD.Shapes.AddDefaulted_GetRef(); S.Type = FSphJoltShape::EType::Capsule;
					S.Local = FTransform(E.Rotation, E.Center); S.Radius = E.Radius; S.HalfLength = E.Length * 0.5f;
				}
				for (const FKSphereElem& E : BS->AggGeom.SphereElems)
				{
					FSphJoltShape& S = BD.Shapes.AddDefaulted_GetRef(); S.Type = FSphJoltShape::EType::Sphere;
					S.Local = FTransform(E.Center); S.Radius = E.Radius;
				}
				for (const FKBoxElem& E : BS->AggGeom.BoxElems)
				{
					FSphJoltShape& S = BD.Shapes.AddDefaulted_GetRef(); S.Type = FSphJoltShape::EType::Box;
					S.Local = FTransform(E.Rotation, E.Center); S.HalfExtent = FVector(E.X, E.Y, E.Z) * 0.5f;
				}
				for (const FKTaperedCapsuleElem& E : BS->AggGeom.TaperedCapsuleElems)
				{
					FSphJoltShape& S = BD.Shapes.AddDefaulted_GetRef(); S.Type = FSphJoltShape::EType::TaperedCapsule;
					S.Local = FTransform(E.Rotation, E.Center); S.Radius = E.Radius0; S.Radius1 = E.Radius1; S.HalfLength = E.Length * 0.5f;
				}
				if (BD.Shapes.Num() == 0)
				{
					FSphJoltShape& S = BD.Shapes.AddDefaulted_GetRef(); S.Type = FSphJoltShape::EType::Sphere; S.Radius = 4.f;
				}
			}
			for (const UPhysicsConstraintTemplate* CT : PhysicsAsset->ConstraintSetup)
			{
				if (!CT) continue;
				const FConstraintInstance& CI = CT->DefaultInstance;
				const int32 CB = BoneNames.IndexOfByKey(CI.ConstraintBone1), PB = BoneNames.IndexOfByKey(CI.ConstraintBone2);
				if (CB == INDEX_NONE || PB == INDEX_NONE || BoneBody[CB] == INDEX_NONE || BoneBody[PB] == INDEX_NONE) continue;
				const int32 Child = BoneBody[CB], Parent = BoneBody[PB];
				if (Parent >= Child) continue; // Jolt ragdoll skeleton needs parent before child
				D.Bodies[Child].Parent = Parent; // the constraint defines the physical parent
				FSphJoltJointDesc& J = D.Joints.AddDefaulted_GetRef();
				J.Child = Child;
				J.ChildFrameWorld = CI.GetRefFrame(EConstraintFrame::Frame1) * BodyTarget[Child];
				J.ParentFrameWorld = CI.GetRefFrame(EConstraintFrame::Frame2) * BodyTarget[Parent];
				auto Lim = [](EAngularConstraintMotion M, float Deg) { return M == ACM_Locked ? 0.5f : (M == ACM_Free ? 179.f : Deg); };
				J.Swing1Deg = Lim(CI.GetAngularSwing1Motion(), CI.GetAngularSwing1Limit());
				J.Swing2Deg = Lim(CI.GetAngularSwing2Motion(), CI.GetAngularSwing2Limit());
				J.TwistDeg = Lim(CI.GetAngularTwistMotion(), CI.GetAngularTwistLimit());
			}
			// self collision: the Physics Asset's disable table (same rule as the Chaos backend) + grandparent neighbours
			for (const TPair<FRigidBodyIndexPair, bool>& KV : PhysicsAsset->CollisionDisableTable)
			{
				if (!KV.Value) continue;
				const FName A = PhysicsAsset->SkeletalBodySetups[KV.Key.Indices[0]]->BoneName, B = PhysicsAsset->SkeletalBodySetups[KV.Key.Indices[1]]->BoneName;
				const int32 BA = BoneNames.IndexOfByKey(A), BB = BoneNames.IndexOfByKey(B);
				if (BA != INDEX_NONE && BB != INDEX_NONE && BoneBody[BA] != INDEX_NONE && BoneBody[BB] != INDEX_NONE) D.NoCollisionPairs.Add({ BoneBody[BA], BoneBody[BB] });
			}
			for (int32 b = 0; b < D.Bodies.Num(); ++b)
			{
				const int32 P1 = D.Bodies[b].Parent; const int32 P2 = P1 != INDEX_NONE ? D.Bodies[P1].Parent : INDEX_NONE;
				if (P2 != INDEX_NONE) D.NoCollisionPairs.Add({ b, P2 });
			}
			JoltRagdoll = Sub->GetJolt().CreateRagdoll(D, uint32(GetUniqueID() & 0xFFFF));
			if (JoltRagdoll == INDEX_NONE) Backend = ESphHumanBackend::Chaos;
		}
	}
	if (Backend == ESphHumanBackend::Chaos)
	{
		if (CVarSphChaosGrandparentFilter.GetValueOnGameThread() != 0)
		{
			// Jolt method transferred: also filter body pairs two joints apart (thigh-foot, spine-upperarm ...). Their capsules overlap in
			// many poses, so the pose drive pushes them into permanent contacts. Measured cost effect is NONE (run13 vs run14, 2026-12-03:
			// Chaos x24 8.16 ms with the filter, 7.65 ms without; the earlier 366 ms came from bodies spawned at the world origin, fixed
			// by the BeginPlay order). Kept for contact quality (fewer self-contacts during the fall), switch: sph.Human.ChaosGrandparentFilter.
			// In-memory change of this lab's Physics Asset (affects every instance; Jolt already filters these pairs). In production
			// the same pairs belong in the Physics Asset itself, edited and saved through the gated runner - not at runtime.
			TMap<FName, FName> ParentOf;
			for (const UPhysicsConstraintTemplate* CT : PhysicsAsset->ConstraintSetup)
				if (CT) ParentOf.Add(CT->DefaultInstance.ConstraintBone1, CT->DefaultInstance.ConstraintBone2);
			for (const TPair<FName, FName>& KV : ParentOf)
			{
				const FName* GP = ParentOf.Find(KV.Value);
				if (!GP) continue;
				const int32 A = PhysicsAsset->FindBodyIndex(KV.Key), B = PhysicsAsset->FindBodyIndex(*GP);
				if (A != INDEX_NONE && B != INDEX_NONE) PhysicsAsset->DisableCollision(A, B);
			}
		}
		ChaosMesh = NewObject<USkeletalMeshComponent>(Owner, TEXT("SphChaosBody"));
		ChaosMesh->SetSkeletalMeshAsset(Mesh);
		ChaosMesh->SetPhysicsAsset(PhysicsAsset, true);
		ChaosMesh->SetupAttachment(Owner->GetRootComponent());
		ChaosMesh->SetRelativeTransform(MeshOffset);
		ChaosMesh->RegisterComponent();
		ChaosMesh->SetCollisionProfileName(TEXT("Ragdoll"));
		ChaosMesh->SetCollisionResponseToChannel(ECC_Pawn, ECR_Ignore);
		if (CVarSphChaosBodyVsBody.GetValueOnGameThread() == 0) ChaosMesh->SetCollisionResponseToChannel(ECC_PhysicsBody, ECR_Ignore);
		if (CVarSphChaosNotify.GetValueOnGameThread() != 0)
		{
			ChaosMesh->SetNotifyRigidBodyCollision(true);
			ChaosMesh->OnComponentHit.AddDynamic(this, &USphLivingHumanComponent::OnChaosHit);
		}
		ChaosMesh->SetAllBodiesSimulatePhysics(true);
		ChaosMesh->SetAllBodiesPhysicsBlendWeight(1.f);
		// one owner per body: the simulated mesh must not ride on the capsule. Attached, every capsule teleport (ragdoll follow, get-up
		// alignment) re-teleported the bodies with it -> runaway fall out of the world (lab run 4).
		ChaosMesh->DetachFromComponent(FDetachmentTransformRules::KeepWorldTransform);
		for (int32 b = 0; b < BodyBone.Num(); ++b)
		{
			if (FBodyInstance* BI = ChaosMesh->GetBodyInstance(BoneNames[BodyBone[b]]))
			{
				BI->SetMassOverride(BodyMass[b], true);
				BI->UpdateMassProperties();
				BI->SetBodyTransform(BodyTarget[b], ETeleportType::TeleportPhysics);
			}
		}
		if (Char) Char->GetCapsuleComponent()->SetCollisionResponseToChannel(ECC_PhysicsBody, ECR_Ignore);
	}
	if (Poseable) Poseable->SetVisibility(Backend != ESphHumanBackend::Chaos);
}

void USphLivingHumanComponent::DestroyBackends()
{
	if (JoltRagdoll != INDEX_NONE)
	{
		if (USphJoltSubsystem* Sub = GetWorld() ? GetWorld()->GetSubsystem<USphJoltSubsystem>() : nullptr) Sub->GetJolt().DestroyRagdoll(JoltRagdoll);
		JoltRagdoll = INDEX_NONE;
	}
	if (ChaosMesh) { ChaosMesh->DestroyComponent(); ChaosMesh = nullptr; }
}

void USphLivingHumanComponent::SetBackend(ESphHumanBackend NewBackend)
{
	if (bBuilt && NewBackend == Backend) return;
	DestroyBackends();
	Backend = NewBackend;
	if (bBuilt) { CreateBackend(); }
}

void USphLivingHumanComponent::BeginPlay()
{
	Super::BeginPlay();
	AActor* Owner = GetOwner();
	if (!Mesh || !Owner) return;
	if (!PhysicsAsset) PhysicsAsset = Mesh->GetPhysicsAsset();
	if (ACharacter* C = Cast<ACharacter>(Owner)) { AddTickPrerequisiteComponent(C->GetCharacterMovement()); }
	BuildSkeleton();
	BuildBodies();
	EvaluateAnimation(0.f);
	ComputeTargets(); // after BuildBodies: before it there are no bodies, the targets stayed identity and the bodies were born at the world origin
	Poseable = NewObject<UPoseableMeshComponent>(Owner, TEXT("SphVisibleBody"));
	Poseable->SetSkinnedAssetAndUpdate(Mesh);
	Poseable->SetupAttachment(Owner->GetRootComponent());
	Poseable->SetRelativeTransform(MeshOffset);
	Poseable->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	Poseable->RegisterComponent();
	CreateBackend();
	bBuilt = true;
}

void USphLivingHumanComponent::EndPlay(const EEndPlayReason::Type Reason)
{
	DestroyBackends();
	Super::EndPlay(Reason);
}

void USphLivingHumanComponent::TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction)
{
	Super::TickComponent(DeltaTime, TickType, ThisTickFunction);
	if (!bBuilt || DeltaTime <= 0.f) return;
	const double T0 = FPlatformTime::Seconds();
	StateTime += DeltaTime;
	if (State == ESphHumanState::GettingUp) GetupTime += DeltaTime;
	// strength: recover toward the state's base
	const float K = 1.f - FMath::Exp(-DeltaTime / FMath::Max(RecoverTau, 0.01f));
	for (int32 r = 0; r < NumRegions; ++r)
	{
		float Target = BaseStrength[r];
		if (State == ESphHumanState::Ragdoll) Target = 0.f;
		if (State == ESphHumanState::GettingUp) Target = BaseStrength[r] * FMath::Clamp(StateTime / GetupBlendTime, 0.f, 1.f);
		RegionStrength[r] = State == ESphHumanState::Locomotion ? RegionStrength[r] + (Target - RegionStrength[r]) * K : Target;
	}
	for (int32 b = 0; b < BodyBone.Num(); ++b) BodyStrength[b] = RegionStrength[BodyRegion[b]];
	EvaluateAnimation(DeltaTime);
	ComputeTargets();
	DriveBackend(DeltaTime);
	Metrics.ControllerMs = float((FPlatformTime::Seconds() - T0) * 1000.0);
}

void USphLivingHumanComponent::DriveBackend(float Dt)
{
	if (Backend == ESphHumanBackend::Jolt && JoltRagdoll != INDEX_NONE)
	{
		FSphJoltWorld::GGravityCancelSubtract = CVarSphGravityCancel.GetValueOnGameThread() != 0;
		FSphJoltWorld& J = GetWorld()->GetSubsystem<USphJoltSubsystem>()->GetJolt();
		J.DriveSoftKeyframed(JoltRagdoll, BodyTarget, BodyStrength, Dt);
		if (bUseMotors || State == ESphHumanState::Ragdoll)
		{
			TArray<float> MotorS = BodyStrength;
			const float Tone = State == ESphHumanState::Ragdoll ? 0.25f : 0.f; // muscle tone while falling: not a loose doll
			for (float& S : MotorS) S = FMath::Max(S, Tone);
			J.DriveMotors(JoltRagdoll, BodyTarget, MotorS, MotorFrequency, MotorDamping, MotorTorquePerKg);
		}
		else J.MotorsOff(JoltRagdoll);
	}
	else if (Backend == ESphHumanBackend::Chaos && ChaosMesh && CVarSphChaosDrive.GetValueOnGameThread() != 0)
	{
		const double T0 = FPlatformTime::Seconds();
		const float G = GetWorld()->GetGravityZ();
		for (int32 b = 0; b < BodyBone.Num(); ++b)
		{
			FBodyInstance* BI = ChaosMesh->GetBodyInstance(BoneNames[BodyBone[b]]);
			const float S = BodyStrength[b];
			if (!BI || S <= 0.f) continue;
			const FTransform Cur = BI->GetUnrealWorldTransform();
			const FVector V0 = BI->GetUnrealWorldVelocity(), W0 = BI->GetUnrealWorldAngularVelocityInRadians();
			const FVector VLin = (BodyTarget[b].GetLocation() - Cur.GetLocation()) / Dt;
			FQuat Delta = BodyTarget[b].GetRotation() * Cur.GetRotation().Inverse();
			if (Delta.W < 0.f) Delta = -Delta;
			FVector Axis; float Angle; Delta.ToAxisAndAngle(Axis, Angle);
			const FVector VAng = Angle > 1e-6f ? Axis * (Angle / Dt) : FVector::ZeroVector;
			const FVector VCom = VLin + FVector::CrossProduct(VAng, BI->GetCOMPosition() - Cur.GetLocation());
			BI->SetLinearVelocity(V0 + (VCom - V0) * S + FVector(0, 0, -G * Dt * S), false);
			BI->SetAngularVelocityInRadians(W0 + (VAng - W0) * S, false);
		}
		Metrics.PhysicsMs = float((FPlatformTime::Seconds() - T0) * 1000.0);
	}
}

void USphLivingHumanComponent::ReadBackend()
{
	if (Backend == ESphHumanBackend::Jolt && JoltRagdoll != INDEX_NONE)
	{
		USphJoltSubsystem* Sub = GetWorld()->GetSubsystem<USphJoltSubsystem>();
		for (int32 b = 0; b < BodyBone.Num(); ++b) BodyWorld[b] = Sub->GetJolt().GetBodyTransform(JoltRagdoll, b);
		Metrics.PhysicsMs = float(Sub->GetLastStepMs());
	}
	else if (Backend == ESphHumanBackend::Chaos && ChaosMesh)
	{
		for (int32 b = 0; b < BodyBone.Num(); ++b)
		{
			const FBodyInstance* BI = ChaosMesh->GetBodyInstance(BoneNames[BodyBone[b]]);
			BodyWorld[b] = BI ? BI->GetUnrealWorldTransform() : BodyTarget[b];
		}
	}
	else
	{
		for (int32 b = 0; b < BodyBone.Num(); ++b) BodyWorld[b] = BodyTarget[b];
	}
}

void USphLivingHumanComponent::HitRegion(int32 Body, float Severity)
{
	if (!BodyRegion.IsValidIndex(Body) || State != ESphHumanState::Locomotion) return;
	const uint8 R = BodyRegion[Body];
	const float Sev = FMath::Clamp(Severity, 0.f, 1.f);
	RegionStrength[R] = FMath::Min(RegionStrength[R], FMath::Lerp(BaseStrength[R], 0.05f, Sev));
	if (R != Core) RegionStrength[Core] = FMath::Min(RegionStrength[Core], FMath::Lerp(BaseStrength[Core], 0.35f, Sev * 0.6f));
	++Metrics.Impacts;
}

void USphLivingHumanComponent::ProcessImpacts()
{
	if (Backend != ESphHumanBackend::Jolt || JoltRagdoll == INDEX_NONE) return;
	for (const FSphJoltImpact& I : GetWorld()->GetSubsystem<USphJoltSubsystem>()->GetLastImpacts())
	{
		if (I.Ragdoll != JoltRagdoll) continue;
		if (I.bOtherIsStatic && (BodyRegion[I.Body] == LegL || BodyRegion[I.Body] == LegR)) continue; // stepping on the ground / a step is not a hit
		const float Thr = I.bOtherIsStatic ? ImpactSpeedThreshold * 2.f : ImpactSpeedThreshold;
		if (I.Speed > Thr) HitRegion(I.Body, (I.Speed - Thr) / 3.f);
	}
}

void USphLivingHumanComponent::OnChaosHit(UPrimitiveComponent* HitComp, AActor* Other, UPrimitiveComponent* OtherComp, FVector NormalImpulse, const FHitResult& Hit)
{
	const int32 Bone = BoneNames.IndexOfByKey(Hit.MyBoneName);
	const int32 Body = Bone != INDEX_NONE ? BoneBody[Bone] : INDEX_NONE;
	if (Body == INDEX_NONE) return;
	const float Speed = NormalImpulse.Size() * 0.01f / FMath::Max(BodyMass[Body], 0.1f); // kg cm/s -> m/s change of that body
	const bool bStatic = OtherComp && OtherComp->Mobility == EComponentMobility::Static;
	if (bStatic && (BodyRegion[Body] == LegL || BodyRegion[Body] == LegR)) return;
	const float Thr = bStatic ? ImpactSpeedThreshold * 2.f : ImpactSpeedThreshold;
	if (Speed > Thr) HitRegion(Body, (Speed - Thr) / 3.f);
}

void USphLivingHumanComponent::ApplyPush(FName Bone, FVector ImpulseSI, FVector PointWorld)
{
	int32 BoneIdx = BoneNames.IndexOfByKey(Bone);
	while (BoneIdx != INDEX_NONE && BoneBody[BoneIdx] == INDEX_NONE) BoneIdx = BoneParent[BoneIdx];
	if (BoneIdx == INDEX_NONE) return;
	const int32 Body = BoneBody[BoneIdx];
	// Whole-body consequence (balance decision from physics, not from a canned reaction): the push changes the centre-of-mass velocity by
	// dv = J / M. Capture point of an inverted pendulum (leg length ~0.95 m): x = dv / w0, w0 = sqrt(g / l). Inside the foot: local reaction;
	// within one step: catch step (the capsule - movement owner - receives the momentum); beyond one step: fall.
	const FVector Dv = ImpulseSI / FMath::Max(TotalMassKg, 1.f);                 // m/s
	const float W0 = FMath::Sqrt(9.81f / 0.95f);
	const float CaptureCm = float(Dv.Size2D()) / W0 * 100.f;
	ACharacter* C = Cast<ACharacter>(GetOwner());
	LastPushCaptureCm = CaptureCm;
	const bool bFall = CaptureCm > FallOffsetCm;
	if (Backend == ESphHumanBackend::Jolt && JoltRagdoll != INDEX_NONE)
	{
		FSphJoltWorld& J = GetWorld()->GetSubsystem<USphJoltSubsystem>()->GetJolt();
		J.AddImpulse(JoltRagdoll, Body, ImpulseSI * 0.35f, PointWorld);                 // the hit region takes a local share
		if (bFall) J.AddVelocityAll(JoltRagdoll, Dv * 65.f);                            // the rest moves the whole body (cm/s)
	}
	else if (Backend == ESphHumanBackend::Chaos && ChaosMesh)
	{
		if (FBodyInstance* BI = ChaosMesh->GetBodyInstance(BoneNames[BodyBone[Body]])) BI->AddImpulseAtPosition(ImpulseSI * 35.f, PointWorld);
		if (bFall) for (int32 b = 0; b < BodyBone.Num(); ++b) if (FBodyInstance* BI = ChaosMesh->GetBodyInstance(BoneNames[BodyBone[b]])) BI->SetLinearVelocity(Dv * 65.f, true);
	}
	HitRegion(Body, ImpulseSI.Size() / (0.25f * TotalMassKg));
	if (bFall) { BeginRagdoll(); return; }
	if (C && CaptureCm > CatchStepOffsetCm)
	{
		// catch step: the capsule (movement owner) receives the momentum, the locomotion clips make the steps. AddImpulse keeps the grounded
		// mode; LaunchCharacter enters Falling and makes a false landing dip on flat ground (shared lesson V552, 2026-12-03).
		C->GetCharacterMovement()->AddImpulse(FVector(Dv.X, Dv.Y, 0.f) * 100.f, true);
		LastCatchTime = GetWorld()->GetTimeSeconds();
	}
}

void USphLivingHumanComponent::ForceRagdoll() { BeginRagdoll(); }

void USphLivingHumanComponent::ResetBody()
{
	if (!bBuilt) return;
	DestroyBackends();
	State = ESphHumanState::Locomotion; StateTime = 0.f; OffsetTime = 0.f; SettleTime = 0.f;
	for (int32 r = 0; r < NumRegions; ++r) RegionStrength[r] = BaseStrength[r];
	Metrics = FSphHumanMetrics();
	if (ACharacter* C = Cast<ACharacter>(GetOwner())) C->GetCharacterMovement()->SetMovementMode(MOVE_Walking);
	EvaluateAnimation(0.f);
	ComputeTargets();
	CreateBackend();
	for (int32 i = 0; i < PrevOutRel.Num(); ++i) PrevOutRel[i] = AnimCS[i];
}

void USphLivingHumanComponent::BeginRagdoll()
{
	if (State == ESphHumanState::Ragdoll) return;
	{
		float MinS = 1.f; for (int32 r = 0; r < NumRegions; ++r) MinS = FMath::Min(MinS, RegionStrength[r]);
		const float PelvisH = (PelvisBody != INDEX_NONE && BodyWorld.IsValidIndex(PelvisBody)) ? BodyWorld[PelvisBody].GetLocation().Z - GroundZ(BodyWorld[PelvisBody].GetLocation()) : -1.f;
		UE_LOG(LogSphHuman, Display, TEXT("SphHuman %s: ragdoll (disturbance %.1f cm, offset time %.2f s, pelvis height %.1f cm, min strength %.2f, last push capture %.1f cm, worst body %s, track max %.1f)"),
			*GetNameSafe(GetOwner()), Metrics.DisturbanceCm, OffsetTime, PelvisH, MinS, LastPushCaptureCm, *Metrics.WorstBody.ToString(), Metrics.TrackMaxCm);
	}
	State = ESphHumanState::Ragdoll; StateTime = 0.f; SettleTime = 0.f;
	if (ACharacter* C = Cast<ACharacter>(GetOwner())) C->GetCharacterMovement()->DisableMovement();
}

void USphLivingHumanComponent::BeginGetup()
{
	if (PelvisBody == INDEX_NONE || HeadBody == INDEX_NONE) { EndGetup(); return; }
	const FVector Front = BodyWorld[PelvisBody].GetRotation().RotateVector(PelvisFrontLocal);
	GetupAnim = Front.Z > 0.f ? GetupFaceUpAnim : GetupFaceDownAnim;
	if (!GetupAnim) { EndGetup(); return; }
	// Align the clip's first frame with how the body lies: yaw from the pelvis->head direction, position from the pelvis.
	const TArray<FTransform>& RefPose = Mesh->GetRefSkeleton().GetRefBonePose();
	TArray<FTransform> L, CS; SampleInto(GetupAnim, 0.f, SkelIndex, RefPose, L);
	CS.SetNum(L.Num());
	for (int32 i = 0; i < L.Num(); ++i) CS[i] = BoneParent[i] == INDEX_NONE ? L[i] : L[i] * CS[BoneParent[i]];
	const FVector AnimDir = (CS[BodyBone[HeadBody]].GetLocation() - CS[BodyBone[PelvisBody]].GetLocation()) * FVector(1, 1, 0);
	const FVector WorldDir = (BodyWorld[HeadBody].GetLocation() - BodyWorld[PelvisBody].GetLocation()) * FVector(1, 1, 0);
	const float MeshYaw = MeshOffset.GetRotation().Rotator().Yaw;
	const float ActorYaw = FMath::RadiansToDegrees(FMath::Atan2(WorldDir.Y, WorldDir.X) - FMath::Atan2(AnimDir.Y, AnimDir.X)) - MeshYaw;
	const FQuat ActorQ = FRotator(0.f, ActorYaw, 0.f).Quaternion();
	const FVector PelvisMesh = CS[BodyBone[PelvisBody]].GetLocation() * FVector(1, 1, 0);
	const FVector PelvisRel = (MeshOffset.GetRotation() * ActorQ).RotateVector(PelvisMesh);
	ACharacter* C = Cast<ACharacter>(GetOwner());
	const float HH = C ? C->GetCapsuleComponent()->GetScaledCapsuleHalfHeight() : 90.f;
	const FVector P = BodyWorld[PelvisBody].GetLocation();
	FVector NewLoc = FVector(P.X, P.Y, 0.f) - FVector(PelvisRel.X, PelvisRel.Y, 0.f);
	NewLoc.Z = GroundZ(P) + HH;
	GetOwner()->SetActorLocationAndRotation(NewLoc, ActorQ, false, nullptr, ETeleportType::TeleportPhysics);
	State = ESphHumanState::GettingUp; StateTime = 0.f; GetupTime = 0.f;
}

void USphLivingHumanComponent::EndGetup()
{
	State = ESphHumanState::Locomotion; StateTime = 0.f;
	for (int32 r = 0; r < NumRegions; ++r) RegionStrength[r] = BaseStrength[r];
	if (ACharacter* C = Cast<ACharacter>(GetOwner())) C->GetCharacterMovement()->SetMovementMode(MOVE_Walking);
}

void USphLivingHumanComponent::UpdateBalance(float Dt)
{
	if (BodyBone.Num() == 0 || Backend == ESphHumanBackend::AnimOnly) { Metrics.CoMOffsetCm = 0.f; return; }
	// centre of mass of the simulated body
	FVector Com = FVector::ZeroVector; float M = 0.f;
	USphJoltSubsystem* Sub = Backend == ESphHumanBackend::Jolt ? GetWorld()->GetSubsystem<USphJoltSubsystem>() : nullptr;
	for (int32 b = 0; b < BodyBone.Num(); ++b)
	{
		FVector C = BodyWorld[b].GetLocation();
		if (Sub && JoltRagdoll != INDEX_NONE) C = Sub->GetJolt().GetBodyCenterOfMass(JoltRagdoll, b);
		else if (ChaosMesh) { if (const FBodyInstance* BI = ChaosMesh->GetBodyInstance(BoneNames[BodyBone[b]])) C = BI->GetCOMPosition(); }
		Com += C * BodyMass[b]; M += BodyMass[b];
	}
	Com /= FMath::Max(M, 1e-3f);
	{
		FVector CS = FVector::ZeroVector, CA = FVector::ZeroVector;
		for (int32 b = 0; b < BodyBone.Num(); ++b) { CS += BodyWorld[b].GetLocation() * BodyMass[b]; CA += BodyTarget[b].GetLocation() * BodyMass[b]; }
		Metrics.DisturbanceCm = float(((CS - CA) / FMath::Max(M, 1e-3f)).Size2D());
	}
	// support: planted feet of the VISIBLE pose (same measure for both backends)
	FVector Sup = FVector::ZeroVector; int32 NS = 0; FVector AllFeet = FVector::ZeroVector; int32 NF = 0;
	const FTransform MW = MeshToWorld();
	float MinClear = 1000.f;
	for (int32 f = 0; f < 4; ++f)
	{
		if (FootBones[f] == INDEX_NONE) continue;
		const FVector P = (OutCS[FootBones[f]] * MW).GetLocation();
		const float Clear = P.Z - GroundZ(P) - (f < 2 ? 8.f : 2.5f); // ankle bone ~8 cm, ball ~2.5 cm above the sole
		MinClear = FMath::Min(MinClear, Clear);
		AllFeet += P; ++NF;
		if (Clear < 4.f) { Sup += P; ++NS; }
	}
	Metrics.MinFootClearanceCm = MinClear;
	Metrics.PlantedFeet = NS;
	const FVector Center = NS > 0 ? Sup / float(NS) : (NF > 0 ? AllFeet / float(NF) : Com);
	const FVector Off = (Com - Center) * FVector(1, 1, 0);
	Metrics.CoMOffsetCm = Off.Size();
	float MinS = 1.f; for (int32 r = 0; r < NumRegions; ++r) MinS = FMath::Min(MinS, RegionStrength[r]);
	Metrics.MinRegionStrength = MinS;
	ACharacter* C = Cast<ACharacter>(GetOwner());
	if (State == ESphHumanState::Locomotion && C)
	{
		const bool bDisturbed = MinS < 0.8f;
		// a hit (moving object, wall) that pushed the simulated body away from the animated pose: catch step, or fall when it is too far
		if (bDisturbed && Metrics.DisturbanceCm > CatchStepOffsetCm && GetWorld()->GetTimeSeconds() - LastCatchTime > 0.45f && Metrics.DisturbanceCm < DisturbFallCm)
		{
			const FVector Dir = (BodyWorld.Num() && PelvisBody != INDEX_NONE) ? (BodyWorld[PelvisBody].GetLocation() - BodyTarget[PelvisBody].GetLocation()) * FVector(1, 1, 0) : FVector::ZeroVector;
			C->GetCharacterMovement()->AddImpulse(Dir.GetSafeNormal() * FMath::Min(Metrics.DisturbanceCm * 8.f, 260.f), true);
			LastCatchTime = GetWorld()->GetTimeSeconds();
		}
		OffsetTime = (bDisturbed && Metrics.DisturbanceCm > DisturbFallCm) ? OffsetTime + Dt : 0.f;
		const float PelvisH = PelvisBody != INDEX_NONE ? BodyWorld[PelvisBody].GetLocation().Z - GroundZ(BodyWorld[PelvisBody].GetLocation()) : 100.f;
		if (OffsetTime > 0.15f || (bDisturbed && PelvisH < 45.f)) BeginRagdoll();
	}
	else if (State == ESphHumanState::Ragdoll && C && PelvisBody != INDEX_NONE)
	{
		// capsule follows the body (one owner at a time: movement is off while the body falls)
		const FVector P = BodyWorld[PelvisBody].GetLocation();
		const FVector Old = C->GetActorLocation();
		const float HH = C->GetCapsuleComponent()->GetScaledCapsuleHalfHeight();
		C->SetActorLocation(FVector(P.X, P.Y, GroundZ(P) + HH), false, nullptr, ETeleportType::TeleportPhysics);
		const float Moving = (P - PrevPelvis).Size() / FMath::Max(Dt, 1e-3f);
		PrevPelvis = P;
		SettleTime = Moving < 30.f ? SettleTime + Dt : 0.f;
		(void)Old;
		if (StateTime > 1.2f && SettleTime > 0.5f) BeginGetup();
	}
	else if (State == ESphHumanState::GettingUp && GetupAnim && GetupTime >= GetupAnim->GetPlayLength() - 0.05f)
	{
		EndGetup();
	}
}

void USphLivingHumanComponent::WriteOutput()
{
	const FTransform MW = MeshToWorld();
	const int32 N = BoneNames.Num();
	for (int32 i = 0; i < N; ++i)
	{
		const int32 b = BoneBody[i];
		if (Backend != ESphHumanBackend::AnimOnly && b != INDEX_NONE) OutCS[i] = BodyWorld[b].GetRelativeTransform(MW);
		else OutCS[i] = BoneParent[i] == INDEX_NONE ? AnimLocal[i] : AnimLocal[i] * OutCS[BoneParent[i]];
	}
	if (Poseable && Poseable->BoneSpaceTransforms.Num() == N && Backend != ESphHumanBackend::Chaos)
	{
		for (int32 i = 0; i < N; ++i)
		{
			Poseable->BoneSpaceTransforms[i] = BoneParent[i] == INDEX_NONE ? OutCS[i] : OutCS[i].GetRelativeTransform(OutCS[BoneParent[i]]);
		}
		Poseable->MarkRefreshTransformDirty();
		Poseable->RefreshBoneTransforms();
	}
	// pose jump of the visible key bones relative to the capsule (a pop shows as a spike)
	float Jump = 0.f;
	const int32 Keys[] = { BoneNames.IndexOfByKey(FName(TEXT("pelvis"))), BoneNames.IndexOfByKey(FName(TEXT("head"))), BoneNames.IndexOfByKey(FName(TEXT("hand_l"))), BoneNames.IndexOfByKey(FName(TEXT("hand_r"))), FootBones[0], FootBones[1] };
	for (int32 k : Keys)
	{
		if (k == INDEX_NONE) continue;
		const FTransform Rel = OutCS[k];
		Jump = FMath::Max(Jump, float((Rel.GetLocation() - PrevOutRel[k].GetLocation()).Size()));
		PrevOutRel[k] = Rel;
	}
	Metrics.PoseJumpCm = Jump;
}

void USphLivingHumanComponent::PostPhysicsTick(float DeltaTime)
{
	if (!bBuilt) return;
	const double T0 = FPlatformTime::Seconds();
	ReadBackend();
	ProcessImpacts();
	float Sum = 0.f, Max = 0.f;
	for (int32 b = 0; b < BodyBone.Num(); ++b)
	{
		const float E = float((BodyWorld[b].GetLocation() - BodyTarget[b].GetLocation()).Size());
		Sum += E; if (E > Max) { Max = E; Metrics.WorstBody = BoneNames[BodyBone[b]]; }
	}
	Metrics.TrackAvgCm = BodyBone.Num() ? Sum / BodyBone.Num() : 0.f;
	Metrics.TrackMaxCm = Max;
	WriteOutput();
	UpdateBalance(DeltaTime);
	if (State == ESphHumanState::Ragdoll || State == ESphHumanState::GettingUp) WriteOutput(); // capsule moved: re-express in the new mesh frame
	Metrics.State = State;
	Metrics.ControllerMs += float((FPlatformTime::Seconds() - T0) * 1000.0);
}

FVector USphLivingHumanComponent::GetBoneWorld(FName Bone) const
{
	const int32 i = BoneNames.IndexOfByKey(Bone);
	return i == INDEX_NONE ? FVector::ZeroVector : (OutCS[i] * MeshToWorld()).GetLocation();
}
