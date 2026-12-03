// SphJoltWorld.h - a self-contained Jolt Physics 5.7.0 world for Sphirus experiments.
//
// Ownership rule (Sphirus): Chaos stays the physics authority of the game world. Jolt bodies created here are a SEPARATE simulation:
//  - static / kinematic Jolt bodies are read-only MIRRORS of Unreal geometry (Unreal owns them, Jolt never writes back),
//  - dynamic Jolt bodies (ragdolls) drive only VISUAL output (a poseable mesh); they never own a Chaos body or the movement capsule.
// Units: Unreal cm <-> Jolt m (x 0.01). Axes are identical (Z up, gravity -Z); FQuat and JPH::Quat are the same rotation math.
// Threading: every call below is game-thread only. Jolt runs its own job threads inside Step(); contact callbacks from those threads only
// append to a mutex-protected buffer that is swapped on the game thread after the step.
#pragma once

#include "CoreMinimal.h"

struct FSphJoltShape
{
	enum class EType : uint8 { Sphere, Capsule, TaperedCapsule, Box };
	EType Type = EType::Capsule;
	FTransform Local;          // in body (bone) space, cm
	float Radius = 0.f;        // sphere / capsule (cm)
	float Radius1 = 0.f;       // tapered capsule second radius (cm)
	float HalfLength = 0.f;    // capsule / tapered: half of the cylinder length along the element's local Z (cm)
	FVector HalfExtent = FVector::ZeroVector; // box (cm)
};

struct FSphJoltBodyDesc
{
	FName Name;
	int32 Parent = INDEX_NONE;  // index into the ragdoll's body array (parent always before child)
	FTransform BindWorld;       // body frame = bone frame, world, cm
	TArray<FSphJoltShape> Shapes;
	float MassKg = 1.f;
};

struct FSphJoltJointDesc
{
	int32 Child = INDEX_NONE;
	FTransform ChildFrameWorld;  // constraint frame (X twist, Y plane) attached to the child, world at bind
	FTransform ParentFrameWorld; // same frame attached to the parent, world at bind
	float Swing1Deg = 45.f;      // Unreal Swing1 (XY plane, about Z) -> Jolt normal half cone
	float Swing2Deg = 45.f;      // Unreal Swing2 (XZ plane, about Y) -> Jolt plane half cone
	float TwistDeg = 45.f;       // symmetric twist about X
};

struct FSphJoltRagdollDesc
{
	TArray<FSphJoltBodyDesc> Bodies;
	TArray<FSphJoltJointDesc> Joints;
	float MaxLinearVelocity = 12.f; // m/s
	TArray<TPair<int32, int32>> NoCollisionPairs; // body pairs that never collide (Physics Asset disable table, neighbours)
};

struct FSphJoltImpact
{
	int32 Ragdoll = INDEX_NONE;
	int32 Body = INDEX_NONE;
	FVector PointWorld = FVector::ZeroVector; // cm
	FVector Normal = FVector::ZeroVector;
	float Speed = 0.f;                        // approach speed along the normal, m/s
	bool bOtherIsStatic = false;
};

class SPHIRUSJOLT_API FSphJoltWorld
{
public:
	FSphJoltWorld();
	~FSphJoltWorld();

	bool Init(int32 NumWorkerThreads);
	void Shutdown();
	bool IsValid() const { return Impl != nullptr; }

	// Mirrors of Unreal geometry (Unreal is the owner)
	int32 AddStaticBox(const FTransform& WorldTM, const FVector& HalfExtentCm, float Friction = 0.8f);
	int32 AddKinematicBox(const FTransform& WorldTM, const FVector& HalfExtentCm);
	void MoveKinematic(int32 BoxId, const FTransform& TargetWorldTM, float Dt);
	void OptimizeBroadPhase();

	// Ragdolls (visual-only dynamic bodies)
	int32 CreateRagdoll(const FSphJoltRagdollDesc& Desc, uint32 CollisionGroup);
	void DestroyRagdoll(int32 Handle);
	int32 NumBodies(int32 Handle) const;
	FTransform GetBodyTransform(int32 Handle, int32 Body) const;        // world, cm
	FVector GetBodyCenterOfMass(int32 Handle, int32 Body) const;          // world, cm
	float GetBodyMass(int32 Handle, int32 Body) const;
	void TeleportToPose(int32 Handle, const TArray<FTransform>& BodyWorld); // zero velocities
	// Soft keyframe: blend each body's velocity toward the velocity that reaches TargetWorld[i] in Dt, by Strength[i] (0..1),
	// and compensate gravity by the same strength. Strength 1 = follows animation (still collides), 0 = free.
	void DriveSoftKeyframed(int32 Handle, const TArray<FTransform>& TargetWorld, const TArray<float>& Strength, float Dt);
	// Constraint motors toward the target relative rotations (child relative to parent). Strength scales the spring frequency.
	void DriveMotors(int32 Handle, const TArray<FTransform>& TargetWorld, const TArray<float>& Strength, float Frequency, float Damping, float TorquePerKg);
	void MotorsOff(int32 Handle);
	void AddImpulse(int32 Handle, int32 Body, const FVector& ImpulseSI, const FVector& PointWorldCm); // kg m/s
	void AddVelocityAll(int32 Handle, const FVector& DeltaVelocityCmS);
	static bool GGravityCancelSubtract; // true: soft keyframe cancels gravity by -g dt (A/B: false = the Jolt sample's +g dt)
	bool BodyHadContact(int32 Handle, int32 Body) const;                // any contact during the last step

	// Stepping
	void Step(float Dt);
	double LastStepMs() const { return StepMs; }
	void ConsumeImpacts(TArray<FSphJoltImpact>& Out);
	int32 NumAllBodies() const;

private:
	struct FImpl;
	FImpl* Impl = nullptr;
	double StepMs = 0.0;
};
