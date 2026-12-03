// SphPhysicsLab.h - isolated physics test level (built at runtime, no map asset): lanes for walk/run/stop/turns, stairs, slope, wall,
// moving obstacle, pushes / falls / get-up, rapid inputs; every scenario is run with the AnimOnly, Jolt and Chaos backends of the
// Living Human, recorded (CSV + summary JSON + screenshots) and followed by a crowd performance test. Output: Saved/SphLab/<stamp>/.
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "GameFramework/GameModeBase.h"
#include "SphLivingHumanComponent.h"
#include "SphPhysicsLab.generated.h"

class USphLivingHumanComponent;
class ACameraActor;
class UStaticMeshComponent;

UCLASS()
class SPHIRUSJOLT_API ASphLabCharacter : public ACharacter
{
	GENERATED_BODY()
public:
	ASphLabCharacter(const FObjectInitializer& OI);
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Sphirus") TObjectPtr<USphLivingHumanComponent> Human;
};

UCLASS()
class SPHIRUSJOLT_API ASphPhysicsLabDirector : public AActor
{
	GENERATED_BODY()
public:
	ASphPhysicsLabDirector();
	virtual void BeginPlay() override;
	virtual void Tick(float DeltaSeconds) override;

private:
	struct FScenario
	{
		FString Name;
		float Duration = 4.f;
		FVector Start = FVector::ZeroVector;
		float Yaw = 0.f;
		TFunction<void(float)> Drive;
	};
	struct FAgg
	{
		int32 N = 0; double FrameMs = 0, FrameMsMax = 0, GameMs = 0, Track = 0, TrackMax = 0, Jump = 0, JumpMax = 0, CoMMax = 0, Ctrl = 0, Phys = 0;
		float MinClear = 1000.f; int32 Impacts = 0; float FirstRagdoll = -1.f, FirstGetup = -1.f, BackToLoco = -1.f; FString EndState;
		double PelvisLagMax = 0, DistMax = 0;
	};

	TArray<FScenario> Scenarios;
	TArray<ESphHumanBackend> Modes;
	int32 ModeIdx = 0, ScenIdx = -1;
	float ScenTime = 0.f;
	bool bDone = false, bPerf = false, bSkipPerf = false, bPerfOnly = false;
	double LastWall = 0.0;
	float ShotTimer = 0.f;
	int32 ShotIdx = 0;
	FString OutDir;
	FString Csv;
	TArray<TSharedPtr<class FJsonObject>> Summary;
	FAgg Agg;

	UPROPERTY() TObjectPtr<ASphLabCharacter> Hero;
	UPROPERTY() TArray<TObjectPtr<ASphLabCharacter>> Crowd;
	UPROPERTY() TObjectPtr<ACameraActor> Cam;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Mover;
	int32 MoverJolt = INDEX_NONE;
	FVector MoverBase = FVector::ZeroVector;

	// perf
	int32 PerfStep = 0;
	float PerfTime = 0.f;
	TArray<int32> PerfCounts;
	FAgg PerfAgg;

	void BuildLevel();
	UStaticMeshComponent* AddBox(const FString& Name, const FVector& Center, const FVector& Size, const FRotator& Rot = FRotator::ZeroRotator, bool bMirrorToJolt = true);
	void BuildScenarios();
	void StartScenario();
	void FinishScenario();
	void Move(float YawDeg, float Speed);
	void Record(float Dt, double WallMs);
	void UpdateCamera();
	void Shot(const FString& Tag);
	void TickPerf(float Dt, double WallMs);
	void WriteOutputs();
	static FString ModeName(ESphHumanBackend M);
};

UCLASS()
class SPHIRUSJOLT_API ASphPhysicsLabGameMode : public AGameModeBase
{
	GENERATED_BODY()
public:
	ASphPhysicsLabGameMode();
	virtual void StartPlay() override;
};
