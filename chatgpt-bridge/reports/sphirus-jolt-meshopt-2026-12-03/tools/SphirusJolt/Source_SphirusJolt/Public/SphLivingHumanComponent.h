// SphLivingHumanComponent.h - "Living Human" physical body prototype for Sphirus (lab).
//
// One controller, two physics backends:
//   AnimOnly : the animation pose is shown as is (baseline).
//   Jolt     : a Jolt ragdoll built from the mesh's Physics Asset is driven toward the animation pose ("soft keyframed": every body gets the
//              velocity that reaches its animated transform, blended by a per-region strength, plus optional joint motors). The VISIBLE
//              mesh (a poseable mesh) shows the simulated bodies. Jolt never owns a Chaos body or the capsule.
//   Chaos    : the same controller on Chaos bodies (a skeletal mesh with all bodies simulating) - "Jolt method transferred to Chaos".
// Movement ownership: Character Movement (Chaos capsule) owns locomotion in every backend. The body reacts (hits lower the strength of the
// hit region, which recovers), a push that moves the centre of mass outside the support asks the capsule for a catch step (LaunchCharacter),
// a push that cannot be caught switches to ragdoll (capsule movement off, capsule follows the pelvis), and the get-up clip is chosen from
// how the body lies and blended in by strength (no pose pop: the visible pose is always the simulated pose).
#pragma once

#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "Engine/EngineBaseTypes.h"
#include "SphLivingHumanComponent.generated.h"

class USkeletalMesh;
class UPhysicsAsset;
class UAnimSequence;
class UPoseableMeshComponent;
class USkeletalMeshComponent;
class USphLivingHumanComponent;

UENUM(BlueprintType)
enum class ESphHumanBackend : uint8 { AnimOnly, Jolt, Chaos };

UENUM(BlueprintType)
enum class ESphHumanState : uint8 { Locomotion, Ragdoll, GettingUp };

USTRUCT()
struct FSphHumanPostPhysicsTick : public FTickFunction
{
	GENERATED_BODY()
	USphLivingHumanComponent* Owner = nullptr;
	virtual void ExecuteTick(float DeltaTime, ELevelTick TickType, ENamedThreads::Type CurrentThread, const FGraphEventRef& MyCompletionGraphEvent) override;
	virtual FString DiagnosticMessage() override { return TEXT("SphHumanPostPhysics"); }
};
template<> struct TStructOpsTypeTraits<FSphHumanPostPhysicsTick> : public TStructOpsTypeTraitsBase2<FSphHumanPostPhysicsTick> { enum { WithCopy = false }; };

USTRUCT(BlueprintType)
struct FSphHumanMetrics
{
	GENERATED_BODY()
	UPROPERTY(BlueprintReadOnly) float TrackAvgCm = 0.f;      // simulated body origin vs animated bone origin
	UPROPERTY(BlueprintReadOnly) float TrackMaxCm = 0.f;
	UPROPERTY(BlueprintReadOnly) float CoMOffsetCm = 0.f;     // horizontal centre of mass vs support centre
	UPROPERTY(BlueprintReadOnly) float DisturbanceCm = 0.f;   // horizontal centre of mass of the simulated body vs the animated pose
	UPROPERTY(BlueprintReadOnly) FName WorstBody;              // body with the largest tracking error this frame
	UPROPERTY(BlueprintReadOnly) int32 PlantedFeet = 0;
	UPROPERTY(BlueprintReadOnly) float MinFootClearanceCm = 0.f; // lowest foot/ball bone above ground (negative = below)
	UPROPERTY(BlueprintReadOnly) float PoseJumpCm = 0.f;     // largest per-frame change of (visible - capsule) over the key bones
	UPROPERTY(BlueprintReadOnly) float PhysicsMs = 0.f;      // Jolt step (whole Jolt world) or Chaos drive cost on the game thread
	UPROPERTY(BlueprintReadOnly) float ControllerMs = 0.f;   // this component's own game-thread time
	UPROPERTY(BlueprintReadOnly) float MinRegionStrength = 1.f;
	UPROPERTY(BlueprintReadOnly) ESphHumanState State = ESphHumanState::Locomotion;
	UPROPERTY(BlueprintReadOnly) int32 Impacts = 0;
};

UCLASS(ClassGroup = (Sphirus), meta = (BlueprintSpawnableComponent))
class SPHIRUSJOLT_API USphLivingHumanComponent : public UActorComponent
{
	GENERATED_BODY()
public:
	USphLivingHumanComponent();

	UPROPERTY(EditAnywhere, Category = "Body") TObjectPtr<USkeletalMesh> Mesh;
	UPROPERTY(EditAnywhere, Category = "Body") TObjectPtr<UPhysicsAsset> PhysicsAsset;
	UPROPERTY(EditAnywhere, Category = "Body") float TotalMassKg = 58.f;       // adult woman; segment split from de Leva 1996 (female)
	UPROPERTY(EditAnywhere, Category = "Body") FTransform MeshOffset = FTransform(FRotator(0.f, -90.f, 0.f), FVector(0.f, 0.f, -90.f));
	UPROPERTY(EditAnywhere, Category = "Anim") TObjectPtr<UAnimSequence> IdleAnim;
	UPROPERTY(EditAnywhere, Category = "Anim") TObjectPtr<UAnimSequence> WalkAnim;
	UPROPERTY(EditAnywhere, Category = "Anim") TObjectPtr<UAnimSequence> RunAnim;
	UPROPERTY(EditAnywhere, Category = "Anim") TObjectPtr<UAnimSequence> GetupFaceUpAnim;
	UPROPERTY(EditAnywhere, Category = "Anim") TObjectPtr<UAnimSequence> GetupFaceDownAnim;
	UPROPERTY(EditAnywhere, Category = "Anim") float WalkSpeed = 160.f;
	UPROPERTY(EditAnywhere, Category = "Anim") float RunSpeed = 380.f;

	UPROPERTY(EditAnywhere, Category = "Control") ESphHumanBackend Backend = ESphHumanBackend::Jolt;
	UPROPERTY(EditAnywhere, Category = "Control") bool bUseMotors = true;               // Jolt only
	UPROPERTY(EditAnywhere, Category = "Control") float MotorFrequency = 6.f;
	UPROPERTY(EditAnywhere, Category = "Control") float MotorDamping = 1.f;
	UPROPERTY(EditAnywhere, Category = "Control") float MotorTorquePerKg = 40.f;
	UPROPERTY(EditAnywhere, Category = "Control") float RecoverTau = 0.35f;              // s, strength recovery after a hit
	UPROPERTY(EditAnywhere, Category = "Control") float ImpactSpeedThreshold = 1.0f;    // m/s
	UPROPERTY(EditAnywhere, Category = "Control") float CatchStepOffsetCm = 8.f;   // capture-point offset that asks for a catch step
	UPROPERTY(EditAnywhere, Category = "Control") float FallOffsetCm = 55.f;       // capture-point offset beyond one step: fall
	UPROPERTY(EditAnywhere, Category = "Control") float DisturbFallCm = 30.f;      // simulated CoM pushed this far from the animated CoM: fall
	UPROPERTY(EditAnywhere, Category = "Control") float GetupBlendTime = 0.6f;

	UFUNCTION(BlueprintCallable, Category = "Sphirus") void SetBackend(ESphHumanBackend NewBackend);
	// Push a bone (impulse in kg m/s, point in world cm). Lowers the strength of the region, which then recovers.
	UFUNCTION(BlueprintCallable, Category = "Sphirus") void ApplyPush(FName Bone, FVector ImpulseSI, FVector PointWorld);
	UFUNCTION(BlueprintCallable, Category = "Sphirus") void ForceRagdoll();
	// Rebuild the simulated body at the current animation pose (after a teleport); state back to locomotion.
	UFUNCTION(BlueprintCallable, Category = "Sphirus") void ResetBody();
	UFUNCTION(BlueprintPure, Category = "Sphirus") const FSphHumanMetrics& GetMetrics() const { return Metrics; }
	UFUNCTION(BlueprintPure, Category = "Sphirus") ESphHumanState GetState() const { return State; }
	UFUNCTION(BlueprintPure, Category = "Sphirus") FVector GetBoneWorld(FName Bone) const;

	void PostPhysicsTick(float DeltaTime);
	UFUNCTION() void OnChaosHit(UPrimitiveComponent* HitComp, AActor* Other, UPrimitiveComponent* OtherComp, FVector NormalImpulse, const FHitResult& Hit);

	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;
	virtual void TickComponent(float DeltaTime, ELevelTick TickType, FActorComponentTickFunction* ThisTickFunction) override;
	virtual void RegisterComponentTickFunctions(bool bRegister) override;

private:
	enum ERegion : uint8 { Core, Head, ArmL, ArmR, LegL, LegR, NumRegions };

	// skeleton / anim
	TArray<FName> BoneNames;
	TArray<int32> BoneParent;
	TArray<int32> SkelIndex;
	TArray<FTransform> AnimLocal, AnimCS, AnimWorld, OutCS, PrevOutRel;
	float Phase = 0.f, IdleTime = 0.f, GetupTime = 0.f;
	TObjectPtr<UAnimSequence> GetupAnim;

	// bodies
	TArray<int32> BodyBone;   // body -> mesh bone
	TArray<int32> BoneBody;   // mesh bone -> body or INDEX_NONE
	TArray<uint8> BodyRegion;
	TArray<float> BodyMass, BodyStrength;
	TArray<FTransform> BodyTarget, BodyWorld;
	float RegionStrength[NumRegions];
	float BaseStrength[NumRegions];
	int32 FootBones[4] = { INDEX_NONE, INDEX_NONE, INDEX_NONE, INDEX_NONE };
	int32 PelvisBody = INDEX_NONE, HeadBody = INDEX_NONE;
	FVector PelvisFrontLocal = FVector::ForwardVector;

	int32 JoltRagdoll = INDEX_NONE;
	UPROPERTY(Transient) TObjectPtr<UPoseableMeshComponent> Poseable;
	UPROPERTY(Transient) TObjectPtr<USkeletalMeshComponent> ChaosMesh;
	FSphHumanPostPhysicsTick PostTick;

	ESphHumanState State = ESphHumanState::Locomotion;
	float StateTime = 0.f, OffsetTime = 0.f, LastCatchTime = -10.f, SettleTime = 0.f;
	FVector PrevPelvis = FVector::ZeroVector;
	float LastPushCaptureCm = 0.f;
	FSphHumanMetrics Metrics;
	bool bBuilt = false;

	void BuildSkeleton();
	void BuildBodies();
	void DestroyBackends();
	void CreateBackend();
	void EvaluateAnimation(float Dt);
	void ComputeTargets();
	void DriveBackend(float Dt);
	void ReadBackend();
	void WriteOutput();
	void UpdateBalance(float Dt);
	void ProcessImpacts();
	void HitRegion(int32 Body, float Severity);
	void BeginRagdoll();
	void BeginGetup();
	void EndGetup();
	FTransform MeshToWorld() const;
	float GroundZ(const FVector& At) const;
	static uint8 RegionOfBone(const FString& Bone);
	static float SegmentFraction(const FString& Bone);
};
