// SphJoltSubsystem.h - one Jolt world per game world, stepped once per frame in TG_DuringPhysics
// (after every Living Human has written its drive in TG_PrePhysics, before they read results in TG_PostPhysics).
// Disable: plugin off (uproject), or console variable sph.Jolt.Enable 0 before the world starts (the subsystem is not created and
// Living Human components fall back to the Chaos / AnimOnly backends).
#pragma once

#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "Engine/EngineBaseTypes.h"
#include "SphJoltWorld.h"
#include "SphJoltSubsystem.generated.h"

class USphJoltSubsystem;

USTRUCT()
struct FSphJoltStepTick : public FTickFunction
{
	GENERATED_BODY()
	USphJoltSubsystem* Owner = nullptr;
	virtual void ExecuteTick(float DeltaTime, ELevelTick TickType, ENamedThreads::Type CurrentThread, const FGraphEventRef& MyCompletionGraphEvent) override;
	virtual FString DiagnosticMessage() override { return TEXT("SphJoltStep"); }
};
template<> struct TStructOpsTypeTraits<FSphJoltStepTick> : public TStructOpsTypeTraitsBase2<FSphJoltStepTick> { enum { WithCopy = false }; };

UCLASS()
class SPHIRUSJOLT_API USphJoltSubsystem : public UWorldSubsystem
{
	GENERATED_BODY()
public:
	virtual bool ShouldCreateSubsystem(UObject* Outer) const override;
	virtual void OnWorldBeginPlay(UWorld& InWorld) override;
	virtual void Deinitialize() override;

	static bool IsJoltEnabled();
	FSphJoltWorld& GetJolt() { return Jolt; }
	void Step(float Dt);
	double GetLastStepMs() const { return Jolt.LastStepMs(); }
	int32 GetStepCount() const { return Steps; }
	const TArray<FSphJoltImpact>& GetLastImpacts() const { return LastImpacts; } // impacts of the last step (all ragdolls)

	// Mirrors of Unreal geometry (Unreal / Chaos stays the owner)
	int32 MirrorStaticBox(const FTransform& WorldTM, const FVector& HalfExtentCm) { return Jolt.AddStaticBox(WorldTM, HalfExtentCm); }
	int32 MirrorKinematicBox(const FTransform& WorldTM, const FVector& HalfExtentCm) { return Jolt.AddKinematicBox(WorldTM, HalfExtentCm); }

private:
	FSphJoltWorld Jolt;
	FSphJoltStepTick StepTick;
	int32 Steps = 0;
	TArray<FSphJoltImpact> LastImpacts;
};
