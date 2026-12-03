#include "SphPhysicsLab.h"
#include "SphAssetShowcase.h"
#include "SphJoltSubsystem.h"
#include "SphLivingHumanComponent.h"
#include "Animation/AnimSequence.h"
#include "Camera/CameraActor.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "Components/DirectionalLightComponent.h"
#include "Components/SkyLightComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/DirectionalLight.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/SkyLight.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "Components/SkyAtmosphereComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "HAL/FileManager.h"
#include "HAL/PlatformMisc.h"
#include "HAL/PlatformTime.h"
#include "Misc/App.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "Misc/DateTime.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"
#include "PhysicsEngine/PhysicsAsset.h"
#include "RenderTimer.h"
#include "Serialization/JsonSerializer.h"
#include "Serialization/JsonWriter.h"
#include "Dom/JsonObject.h"
#include "UnrealClient.h"
#include "Kismet/GameplayStatics.h"

DEFINE_LOG_CATEGORY_STATIC(LogSphLab, Log, All);

static const TCHAR* GMannequin = TEXT("/Game/Characters/UEFN_Mannequin");

// ---------------------------------------------------------------- character
ASphLabCharacter::ASphLabCharacter(const FObjectInitializer& OI) : Super(OI)
{
	GetCapsuleComponent()->InitCapsuleSize(34.f, 90.f);
	bUseControllerRotationYaw = false;
	UCharacterMovementComponent* M = GetCharacterMovement();
	M->bOrientRotationToMovement = true;
	M->RotationRate = FRotator(0.f, 540.f, 0.f);
	M->MaxWalkSpeed = 160.f;
	M->BrakingDecelerationWalking = 1400.f;
	M->MaxAcceleration = 1600.f;
	M->bRunPhysicsWithNoController = true;
	Human = CreateDefaultSubobject<USphLivingHumanComponent>(TEXT("Human"));
	GetMesh()->SetVisibility(false);
	AutoPossessAI = EAutoPossessAI::Disabled;
}

// ---------------------------------------------------------------- game mode
ASphPhysicsLabGameMode::ASphPhysicsLabGameMode()
{
	DefaultPawnClass = nullptr;
}

void ASphPhysicsLabGameMode::StartPlay()
{
	Super::StartPlay();
	// -SphLabShowcase: asset-factory render / cost check instead of the physics scenarios
	if (FParse::Param(FCommandLine::Get(), TEXT("SphLabShowcase"))) { GetWorld()->SpawnActor<ASphAssetShowcase>(FVector::ZeroVector, FRotator::ZeroRotator); return; }
	GetWorld()->SpawnActor<ASphPhysicsLabDirector>(FVector::ZeroVector, FRotator::ZeroRotator);
}

// ---------------------------------------------------------------- director
ASphPhysicsLabDirector::ASphPhysicsLabDirector()
{
	PrimaryActorTick.bCanEverTick = true;
	PrimaryActorTick.TickGroup = TG_PostUpdateWork;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
}

FString ASphPhysicsLabDirector::ModeName(ESphHumanBackend M)
{
	switch (M) { case ESphHumanBackend::AnimOnly: return TEXT("AnimOnly"); case ESphHumanBackend::Jolt: return TEXT("Jolt"); default: return TEXT("Chaos"); }
}

UStaticMeshComponent* ASphPhysicsLabDirector::AddBox(const FString& Name, const FVector& Center, const FVector& Size, const FRotator& Rot, bool bMirrorToJolt)
{
	UStaticMesh* Cube = LoadObject<UStaticMesh>(nullptr, TEXT("/Engine/BasicShapes/Cube.Cube"));
	UStaticMeshComponent* C = NewObject<UStaticMeshComponent>(this, *Name);
	C->SetStaticMesh(Cube);
	C->SetupAttachment(RootComponent);
	C->SetWorldLocationAndRotation(Center, Rot);
	C->SetWorldScale3D(Size / 100.f);
	C->SetCollisionProfileName(TEXT("BlockAll"));
	C->RegisterComponent();
	if (bMirrorToJolt)
	{
		if (USphJoltSubsystem* Sub = GetWorld()->GetSubsystem<USphJoltSubsystem>()) Sub->MirrorStaticBox(FTransform(Rot, Center), Size * 0.5f);
	}
	return C;
}

void ASphPhysicsLabDirector::BuildLevel()
{
	// light
	ADirectionalLight* Sun = GetWorld()->SpawnActor<ADirectionalLight>(FVector(0, 0, 1000), FRotator(-40.f, 35.f, 0.f));
	Sun->GetComponent()->SetMobility(EComponentMobility::Movable);
	Sun->GetComponent()->SetIntensity(6.f);
	Sun->GetComponent()->SetAtmosphereSunLight(true);
	AActor* Sky = GetWorld()->SpawnActor<AActor>(AActor::StaticClass(), FTransform::Identity);
	USkyAtmosphereComponent* Atm = NewObject<USkyAtmosphereComponent>(Sky, TEXT("Atmosphere"));
	Sky->SetRootComponent(Atm); Atm->RegisterComponent();
	ASkyLight* SkyL = GetWorld()->SpawnActor<ASkyLight>(FVector::ZeroVector, FRotator::ZeroRotator);
	SkyL->GetLightComponent()->SetMobility(EComponentMobility::Movable);
	SkyL->GetLightComponent()->bRealTimeCapture = true;
	SkyL->GetLightComponent()->RecaptureSky();
	// geometry: floor + lanes along +X (lane y = 0 run, 800 stairs, 1600 slope, 2400 wall, 3200 mover, 4000 push)
	AddBox(TEXT("Floor"), FVector(0, 0, -10), FVector(7000, 10000, 20));
	for (int32 k = 0; k < 12; ++k)
	{
		const float H = 15.f * (k + 1);
		AddBox(FString::Printf(TEXT("Step%02d"), k), FVector(600 + 35 * k + 17.5f, 800, H * 0.5f), FVector(35, 220, H));
	}
	AddBox(TEXT("StairTop"), FVector(600 + 35 * 12 + 300, 800, 90), FVector(600, 220, 180));
	const float Pitch = 20.f, Len = 800.f;
	AddBox(TEXT("Ramp"), FVector(600 + 0.5f * Len * FMath::Cos(FMath::DegreesToRadians(Pitch)), 1600, 0.5f * Len * FMath::Sin(FMath::DegreesToRadians(Pitch)) - 9.f), FVector(Len, 240, 20), FRotator(Pitch, 0, 0));
	AddBox(TEXT("RampTop"), FVector(600 + Len * FMath::Cos(FMath::DegreesToRadians(Pitch)) + 290, 1600, 0.5f * Len * FMath::Sin(FMath::DegreesToRadians(Pitch)) * 2.f - 140.f), FVector(600, 240, 280));
	AddBox(TEXT("Wall"), FVector(700, 2400, 150), FVector(40, 600, 300));
	AddBox(TEXT("NarrowL"), FVector(1400, 2290, 120), FVector(400, 20, 240));
	AddBox(TEXT("NarrowR"), FVector(1400, 2510, 120), FVector(400, 20, 240));
	MoverBase = FVector(650, 3200 - 700, 80);
	Mover = AddBox(TEXT("Mover"), MoverBase, FVector(80, 200, 160), FRotator::ZeroRotator, false);
	Mover->SetMobility(EComponentMobility::Movable);
	if (USphJoltSubsystem* Sub = GetWorld()->GetSubsystem<USphJoltSubsystem>())
	{
		MoverJolt = Sub->MirrorKinematicBox(FTransform(MoverBase), FVector(40, 100, 80));
		Sub->GetJolt().OptimizeBroadPhase();
	}
	Cam = GetWorld()->SpawnActor<ACameraActor>(FVector(0, -450, 150), FRotator::ZeroRotator);
	Cam->GetCameraComponent()->SetFieldOfView(55.f);
	Cam->GetCameraComponent()->bConstrainAspectRatio = false;
}

void ASphPhysicsLabDirector::Move(float YawDeg, float Speed)
{
	if (!Hero) return;
	Hero->GetCharacterMovement()->MaxWalkSpeed = Speed;
	Hero->AddMovementInput(FRotator(0.f, YawDeg, 0.f).Vector(), 1.f);
}

void ASphPhysicsLabDirector::BuildScenarios()
{
	auto Push = [this](FName Bone, const FVector& ImpulseSI)
	{
		const FVector P = Hero->Human->GetBoneWorld(Bone);
		Hero->Human->ApplyPush(Bone, ImpulseSI, P);
	};
	Scenarios = {
		{ TEXT("walk"), 4.f, FVector(-400, 0, 100), 0.f, [this](float T) { Move(0.f, 160.f); } },
		{ TEXT("run"), 4.f, FVector(-900, 0, 100), 0.f, [this](float T) { Move(0.f, 380.f); } },
		{ TEXT("stop"), 4.2f, FVector(-900, 0, 100), 0.f, [this](float T) { if (T < 2.2f) Move(0.f, 380.f); } },
		{ TEXT("turn45"), 3.4f, FVector(-900, 0, 100), 0.f, [this](float T) { Move(T < 1.6f ? 0.f : 45.f, 380.f); } },
		{ TEXT("turn90"), 3.4f, FVector(-900, 0, 100), 0.f, [this](float T) { Move(T < 1.6f ? 0.f : 90.f, 380.f); } },
		{ TEXT("turn180"), 3.8f, FVector(-900, 0, 100), 0.f, [this](float T) { Move(T < 1.6f ? 0.f : 180.f, 380.f); } },
		{ TEXT("stairs"), 5.5f, FVector(250, 800, 100), 0.f, [this](float T) { Move(0.f, 160.f); } },
		{ TEXT("slope"), 6.f, FVector(250, 1600, 100), 0.f, [this](float T) { Move(0.f, 160.f); } },
		{ TEXT("wall"), 4.f, FVector(250, 2400, 100), 0.f, [this](float T) { Move(0.f, 160.f); } },
		{ TEXT("narrow"), 6.5f, FVector(900, 2400, 100), 0.f, [this](float T) { Move(0.f, 160.f); } },
		{ TEXT("mover"), 4.5f, FVector(300, 3200, 100), 0.f, [this](float T) { Move(0.f, 160.f); } },
		{ TEXT("push_small"), 3.5f, FVector(0, 4000, 100), 0.f, [this, Push](float T) { if (T > 1.f && T - FApp::GetDeltaTime() <= 1.f) Push(TEXT("spine_05"), FVector(0, 12, 0)); } },
		{ TEXT("push_catch"), 4.f, FVector(0, 4000, 100), 0.f, [this, Push](float T) { if (T > 1.f && T - FApp::GetDeltaTime() <= 1.f) Push(TEXT("spine_05"), FVector(0, 30, 0)); } },
		{ TEXT("push_fall"), 10.f, FVector(0, 4000, 100), 0.f, [this, Push](float T) { if (T < 1.2f) Move(0.f, 160.f); if (T > 1.2f && T - FApp::GetDeltaTime() <= 1.2f) Push(TEXT("spine_05"), FVector(0, 120, 10)); } },
		{ TEXT("rapid"), 3.2f, FVector(-900, 0, 100), 0.f, [this](float T) { const int32 K = FMath::FloorToInt(T / 0.15f); Move(float((K % 4) * 90), 380.f); } },
	};
	Modes = { ESphHumanBackend::AnimOnly, ESphHumanBackend::Jolt, ESphHumanBackend::Chaos };
	// -SphLabModes=Jolt,Chaos  : run only these backends (A/B runs);  -SphLabNoPerf : skip the crowd test
	FString Sel;
	if (FParse::Value(FCommandLine::Get(), TEXT("SphLabModes="), Sel, false)) // false: do not stop at the comma
	{
		TArray<FString> Parts; Sel.ParseIntoArray(Parts, TEXT(","));
		Modes.Reset();
		for (const FString& P : Parts)
		{
			if (P == TEXT("AnimOnly")) Modes.Add(ESphHumanBackend::AnimOnly);
			else if (P == TEXT("Jolt")) Modes.Add(ESphHumanBackend::Jolt);
			else if (P == TEXT("Chaos")) Modes.Add(ESphHumanBackend::Chaos);
		}
		if (Modes.Num() == 0) Modes = { ESphHumanBackend::Jolt };
	}
	bSkipPerf = FParse::Param(FCommandLine::Get(), TEXT("SphLabNoPerf"));
	// -SphLabPerfCounts=8,24 : crowd sizes;  -SphLabPerfOnly : skip the scenarios
	PerfCounts = { 1, 8, 24 };
	if (FParse::Value(FCommandLine::Get(), TEXT("SphLabPerfCounts="), Sel, false))
	{
		TArray<FString> Parts; Sel.ParseIntoArray(Parts, TEXT(","));
		PerfCounts.Reset();
		for (const FString& P : Parts) if (FCString::Atoi(*P) > 0) PerfCounts.Add(FCString::Atoi(*P));
		if (PerfCounts.Num() == 0) PerfCounts = { 1 };
	}
	bPerfOnly = FParse::Param(FCommandLine::Get(), TEXT("SphLabPerfOnly"));
}

void ASphPhysicsLabDirector::BeginPlay()
{
	Super::BeginPlay();
	OutDir = FPaths::ConvertRelativePathToFull(FPaths::ProjectSavedDir() / TEXT("SphLab") / FDateTime::Now().ToString(TEXT("%Y%m%d_%H%M%S")));
	IFileManager::Get().MakeDirectory(*(OutDir / TEXT("shots")), true);
	Csv = TEXT("mode,scenario,t,frame_ms,game_ms,ctrl_ms,phys_ms,track_avg,track_max,com_off,planted,min_clear,pose_jump,min_strength,state,impacts,cap_x,cap_y,cap_z,speed,pelvis_lag,disturbance,worst_body\n");
	BuildLevel();
	BuildScenarios();
	Hero = GetWorld()->SpawnActorDeferred<ASphLabCharacter>(ASphLabCharacter::StaticClass(), FTransform(Scenarios[0].Start));
	USphLivingHumanComponent* H = Hero->Human;
	H->Mesh = LoadObject<USkeletalMesh>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Meshes/SKM_UEFN_Mannequin.SKM_UEFN_Mannequin"));
	H->PhysicsAsset = LoadObject<UPhysicsAsset>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Rigs/PA_UEFN_Mannequin.PA_UEFN_Mannequin"));
	H->IdleAnim = LoadObject<UAnimSequence>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Animations/Idle/M_Neutral_Stand_Idle_Loop.M_Neutral_Stand_Idle_Loop"));
	H->WalkAnim = LoadObject<UAnimSequence>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Animations/Walk/M_Neutral_Walk_Loop_F.M_Neutral_Walk_Loop_F"));
	H->RunAnim = LoadObject<UAnimSequence>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Animations/Run/M_Neutral_Run_Loop_F.M_Neutral_Run_Loop_F"));
	H->GetupFaceUpAnim = LoadObject<UAnimSequence>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Animations/Ragdoll/M_ragdoll_getup_stand_B.M_ragdoll_getup_stand_B"));
	H->GetupFaceDownAnim = LoadObject<UAnimSequence>(nullptr, TEXT("/Game/Characters/UEFN_Mannequin/Animations/Ragdoll/M_ragdoll_getup_stand_F.M_ragdoll_getup_stand_F"));
	H->Backend = Modes[0];
	UGameplayStatics::FinishSpawningActor(Hero, FTransform(Scenarios[0].Start));
	UE_LOG(LogSphLab, Display, TEXT("SphLab: mesh %s, physics asset %s (%d bodies, %d constraints), anims %d/%d/%d/%d/%d, Jolt %s, out %s"),
		*GetNameSafe(H->Mesh), *GetNameSafe(H->PhysicsAsset), H->PhysicsAsset ? H->PhysicsAsset->SkeletalBodySetups.Num() : -1, H->PhysicsAsset ? H->PhysicsAsset->ConstraintSetup.Num() : -1,
		H->IdleAnim != nullptr, H->WalkAnim != nullptr, H->RunAnim != nullptr, H->GetupFaceUpAnim != nullptr, H->GetupFaceDownAnim != nullptr,
		USphJoltSubsystem::IsJoltEnabled() ? TEXT("on") : TEXT("off"), *OutDir);
	if (APlayerController* PC = GetWorld()->GetFirstPlayerController()) { PC->Possess(Hero); PC->SetViewTarget(Cam); }
	LastWall = FPlatformTime::Seconds();
	ScenIdx = -1;
	if (bPerfOnly) { bPerf = true; PerfStep = 0; PerfTime = 0.f; return; }
	StartScenario();
}

void ASphPhysicsLabDirector::StartScenario()
{
	++ScenIdx;
	if (ScenIdx >= Scenarios.Num())
	{
		ScenIdx = 0;
		++ModeIdx;
		if (ModeIdx >= Modes.Num() && bSkipPerf) { ModeIdx = Modes.Num() - 1; bDone = true; WriteOutputs(); FPlatformMisc::RequestExit(false); return; }
		if (ModeIdx >= Modes.Num()) { bPerf = true; PerfStep = 0; PerfTime = 0.f; ModeIdx = 0; return; }
	}
	const FScenario& S = Scenarios[ScenIdx];
	Hero->GetCharacterMovement()->StopMovementImmediately();
	Hero->SetActorLocationAndRotation(S.Start, FRotator(0.f, S.Yaw, 0.f), false, nullptr, ETeleportType::TeleportPhysics);
	if (APlayerController* PC = Cast<APlayerController>(Hero->GetController())) PC->SetControlRotation(FRotator(0.f, S.Yaw, 0.f));
	Hero->Human->SetBackend(Modes[ModeIdx]);
	Hero->Human->ResetBody();
	ScenTime = 0.f; ShotTimer = 0.f; ShotIdx = 0;
	Agg = FAgg();
	UE_LOG(LogSphLab, Display, TEXT("SphLab: start %s / %s"), *ModeName(Modes[ModeIdx]), *S.Name);
}

void ASphPhysicsLabDirector::FinishScenario()
{
	TSharedPtr<FJsonObject> O = MakeShared<FJsonObject>();
	const double N = FMath::Max(Agg.N, 1);
	O->SetStringField(TEXT("mode"), ModeName(Modes[ModeIdx]));
	O->SetStringField(TEXT("scenario"), Scenarios[ScenIdx].Name);
	O->SetNumberField(TEXT("frames"), Agg.N);
	O->SetNumberField(TEXT("frame_ms_avg"), Agg.FrameMs / N); O->SetNumberField(TEXT("frame_ms_max"), Agg.FrameMsMax);
	O->SetNumberField(TEXT("game_ms_avg"), Agg.GameMs / N);
	O->SetNumberField(TEXT("controller_ms_avg"), Agg.Ctrl / N); O->SetNumberField(TEXT("physics_ms_avg"), Agg.Phys / N);
	O->SetNumberField(TEXT("track_cm_avg"), Agg.Track / N); O->SetNumberField(TEXT("track_cm_max"), Agg.TrackMax);
	O->SetNumberField(TEXT("pose_jump_cm_avg"), Agg.Jump / N); O->SetNumberField(TEXT("pose_jump_cm_max"), Agg.JumpMax);
	O->SetNumberField(TEXT("com_offset_cm_max"), Agg.CoMMax);
	O->SetNumberField(TEXT("disturbance_cm_max"), Agg.DistMax);
	O->SetNumberField(TEXT("min_foot_clearance_cm"), Agg.MinClear);
	O->SetNumberField(TEXT("impacts"), Agg.Impacts);
	O->SetNumberField(TEXT("t_ragdoll"), Agg.FirstRagdoll); O->SetNumberField(TEXT("t_getup"), Agg.FirstGetup); O->SetNumberField(TEXT("t_back_to_loco"), Agg.BackToLoco);
	O->SetNumberField(TEXT("pelvis_lag_cm_max"), Agg.PelvisLagMax);
	O->SetStringField(TEXT("end_state"), Agg.EndState);
	Summary.Add(O);
	WriteOutputs(); // partial results survive a crash / kill
}

void ASphPhysicsLabDirector::Record(float Dt, double WallMs)
{
	const FSphHumanMetrics& M = Hero->Human->GetMetrics();
	const double GameMs = FPlatformTime::ToMilliseconds(GGameThreadTime);
	const FVector C = Hero->GetActorLocation();
	const float Speed = Hero->GetVelocity().Size2D();
	// pelvis lag: visible pelvis vs where the animation puts it on the capsule (horizontal), shows body response delay / drift
	const FVector Pel = Hero->Human->GetBoneWorld(TEXT("pelvis"));
	const double Lag = FVector::Dist2D(Pel, C);
	Csv += FString::Printf(TEXT("%s,%s,%.3f,%.3f,%.3f,%.3f,%.3f,%.2f,%.2f,%.2f,%d,%.2f,%.2f,%.3f,%d,%d,%.1f,%.1f,%.1f,%.1f,%.2f,%.2f,%s\n"),
		*ModeName(Modes[ModeIdx]), *Scenarios[ScenIdx].Name, ScenTime, WallMs, GameMs, M.ControllerMs, M.PhysicsMs, M.TrackAvgCm, M.TrackMaxCm, M.CoMOffsetCm, M.PlantedFeet,
		M.MinFootClearanceCm, M.PoseJumpCm, M.MinRegionStrength, int32(M.State), M.Impacts, C.X, C.Y, C.Z, Speed, Lag, M.DisturbanceCm, *M.WorstBody.ToString());
	if (ScenTime < 0.25f) return; // first frames after the teleport / rebuild are not part of the motion
	++Agg.N; Agg.FrameMs += WallMs; Agg.FrameMsMax = FMath::Max(Agg.FrameMsMax, WallMs); Agg.GameMs += GameMs;
	Agg.Ctrl += M.ControllerMs; Agg.Phys += M.PhysicsMs;
	Agg.Track += M.TrackAvgCm; Agg.TrackMax = FMath::Max(Agg.TrackMax, double(M.TrackMaxCm));
	Agg.Jump += M.PoseJumpCm; Agg.JumpMax = FMath::Max(Agg.JumpMax, double(M.PoseJumpCm));
	Agg.CoMMax = FMath::Max(Agg.CoMMax, double(M.CoMOffsetCm));
	Agg.DistMax = FMath::Max(Agg.DistMax, double(M.DisturbanceCm));
	Agg.MinClear = FMath::Min(Agg.MinClear, M.MinFootClearanceCm);
	Agg.Impacts = M.Impacts;
	Agg.PelvisLagMax = FMath::Max(Agg.PelvisLagMax, Lag);
	if (M.State == ESphHumanState::Ragdoll && Agg.FirstRagdoll < 0.f) Agg.FirstRagdoll = ScenTime;
	if (M.State == ESphHumanState::GettingUp && Agg.FirstGetup < 0.f) Agg.FirstGetup = ScenTime;
	if (M.State == ESphHumanState::Locomotion && Agg.FirstGetup >= 0.f && Agg.BackToLoco < 0.f) Agg.BackToLoco = ScenTime;
	Agg.EndState = M.State == ESphHumanState::Locomotion ? TEXT("Locomotion") : (M.State == ESphHumanState::Ragdoll ? TEXT("Ragdoll") : TEXT("GettingUp"));
}

void ASphPhysicsLabDirector::UpdateCamera()
{
	if (!Cam || !Hero) return;
	const FVector P = Hero->GetActorLocation();
	const FVector Eye = P + FVector(-120.f, -430.f, 70.f);
	Cam->SetActorLocationAndRotation(Eye, (P + FVector(0, 0, 10) - Eye).Rotation());
}

void ASphPhysicsLabDirector::Shot(const FString& Tag)
{
	FScreenshotRequest::RequestScreenshot(OutDir / TEXT("shots") / (Tag + TEXT(".png")), false, false);
}

void ASphPhysicsLabDirector::TickPerf(float Dt, double WallMs)
{
	const int32 NumSteps = Modes.Num() * PerfCounts.Num();
	if (PerfStep >= NumSteps) { bDone = true; WriteOutputs(); FPlatformMisc::RequestExit(false); return; }
	const ESphHumanBackend Mode = Modes[PerfStep / PerfCounts.Num()];
	const int32 Count = PerfCounts[PerfStep % PerfCounts.Num()];
	if (PerfTime == 0.f)
	{
		for (ASphLabCharacter* C : Crowd) if (C) C->Destroy();
		Crowd.Reset();
		Hero->GetCharacterMovement()->StopMovementImmediately();
		Hero->SetActorLocation(FVector(-2600, -1400, 100), false, nullptr, ETeleportType::TeleportPhysics);
		Hero->Human->SetBackend(Mode);
		Hero->Human->ResetBody();
		for (int32 k = 1; k < Count; ++k)
		{
			const FTransform T(FVector(-2600 + (k % 6) * 150.f, -1550 - (k / 6) * 150.f - (k % 6) * 10.f, 100));
			ASphLabCharacter* C = GetWorld()->SpawnActorDeferred<ASphLabCharacter>(ASphLabCharacter::StaticClass(), T);
			USphLivingHumanComponent* H = C->Human; const USphLivingHumanComponent* R = Hero->Human;
			H->Mesh = R->Mesh; H->PhysicsAsset = R->PhysicsAsset; H->IdleAnim = R->IdleAnim; H->WalkAnim = R->WalkAnim; H->RunAnim = R->RunAnim;
			H->GetupFaceUpAnim = R->GetupFaceUpAnim; H->GetupFaceDownAnim = R->GetupFaceDownAnim; H->Backend = Mode;
			UGameplayStatics::FinishSpawningActor(C, T);
			Crowd.Add(C);
		}
		PerfAgg = FAgg();
	}
	PerfTime += Dt;
	Move(0.f, 160.f);
	for (ASphLabCharacter* C : Crowd) { C->GetCharacterMovement()->MaxWalkSpeed = 160.f; C->AddMovementInput(FVector::ForwardVector, 1.f); }
	UpdateCamera();
	if (PerfTime > 1.0f)
	{
		double Ctrl = Hero->Human->GetMetrics().ControllerMs;
		for (ASphLabCharacter* C : Crowd) Ctrl += C->Human->GetMetrics().ControllerMs;
		++PerfAgg.N; PerfAgg.FrameMs += WallMs; PerfAgg.FrameMsMax = FMath::Max(PerfAgg.FrameMsMax, WallMs);
		PerfAgg.GameMs += FPlatformTime::ToMilliseconds(GGameThreadTime); PerfAgg.Ctrl += Ctrl;
		PerfAgg.Phys += Mode == ESphHumanBackend::Jolt ? Hero->Human->GetMetrics().PhysicsMs : 0.0;
	}
	// watchdog: a pathological configuration ends its step early instead of stalling the run
	const bool bSlow = PerfAgg.N >= 20 && PerfAgg.FrameMs / PerfAgg.N > 150.0;
	if (PerfTime > 4.0f || bSlow)
	{
		int32 Ragdolls = Hero->Human->GetState() != ESphHumanState::Locomotion ? 1 : 0;
		for (ASphLabCharacter* C : Crowd) if (C && C->Human->GetState() != ESphHumanState::Locomotion) ++Ragdolls;
		TSharedPtr<FJsonObject> O = MakeShared<FJsonObject>();
		const double N = FMath::Max(PerfAgg.N, 1);
		O->SetStringField(TEXT("mode"), ModeName(Mode)); O->SetStringField(TEXT("scenario"), FString::Printf(TEXT("perf_%d_characters"), Count));
		O->SetNumberField(TEXT("frames"), PerfAgg.N);
		O->SetNumberField(TEXT("frame_ms_avg"), PerfAgg.FrameMs / N); O->SetNumberField(TEXT("frame_ms_max"), PerfAgg.FrameMsMax);
		O->SetNumberField(TEXT("game_ms_avg"), PerfAgg.GameMs / N); O->SetNumberField(TEXT("controller_ms_sum_avg"), PerfAgg.Ctrl / N);
		O->SetNumberField(TEXT("jolt_step_ms_avg"), PerfAgg.Phys / N);
		O->SetNumberField(TEXT("not_in_locomotion"), Ragdolls);
		O->SetBoolField(TEXT("aborted_slow"), bSlow && PerfTime <= 4.0f);
		Summary.Add(O);
		WriteOutputs();
		Shot(FString::Printf(TEXT("perf_%s_%02d"), *ModeName(Mode), Count));
		UE_LOG(LogSphLab, Display, TEXT("SphLab perf %s x%d: frame %.2f ms, game %.2f ms, controller sum %.3f ms, jolt step %.3f ms"), *ModeName(Mode), Count, PerfAgg.FrameMs / N, PerfAgg.GameMs / N, PerfAgg.Ctrl / N, PerfAgg.Phys / N);
		++PerfStep; PerfTime = 0.f;
	}
}

void ASphPhysicsLabDirector::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	const double Now = FPlatformTime::Seconds();
	const double WallMs = (Now - LastWall) * 1000.0;
	LastWall = Now;
	if (bDone) return;
	if (!IsValid(Hero))
	{
		// never stall silently: report and end the run with what was measured
		UE_LOG(LogSphLab, Error, TEXT("SphLab: hero lost (destroyed / out of world) - ending run"));
		bDone = true; WriteOutputs(); FPlatformMisc::RequestExit(false); return;
	}
	if (Hero->GetActorLocation().Z < -3000.f) UE_LOG(LogSphLab, Error, TEXT("SphLab: hero below the floor (z %.0f) in %s"), Hero->GetActorLocation().Z, bPerf ? TEXT("perf") : *Scenarios[ScenIdx].Name);
	// moving obstacle (Unreal owns it; the Jolt copy is a kinematic mirror)
	if (Mover)
	{
		const bool bMoverScen = !bPerf && Scenarios.IsValidIndex(ScenIdx) && Scenarios[ScenIdx].Name == TEXT("mover");
		const FVector P = bMoverScen ? MoverBase + FVector(0, 320.f * ScenTime, 0) : MoverBase;
		Mover->SetWorldLocation(P, false, nullptr, ETeleportType::None);
		if (USphJoltSubsystem* Sub = GetWorld()->GetSubsystem<USphJoltSubsystem>()) Sub->GetJolt().MoveKinematic(MoverJolt, FTransform(P), FMath::Max(DeltaSeconds, 1e-3f));
	}
	if (bPerf) { TickPerf(DeltaSeconds, WallMs); return; }
	const FScenario& S = Scenarios[ScenIdx];
	ScenTime += DeltaSeconds;
	if (S.Drive) S.Drive(ScenTime);
	UpdateCamera();
	Record(DeltaSeconds, WallMs);
	ShotTimer += DeltaSeconds;
	if (ShotTimer >= 0.25f) { ShotTimer = 0.f; Shot(FString::Printf(TEXT("%s_%s_%03d"), *ModeName(Modes[ModeIdx]), *S.Name, ShotIdx++)); }
	if (ScenTime >= S.Duration) { FinishScenario(); StartScenario(); }
}

void ASphPhysicsLabDirector::WriteOutputs()
{
	FFileHelper::SaveStringToFile(Csv, *(OutDir / TEXT("metrics.csv")));
	TArray<TSharedPtr<FJsonValue>> Arr;
	for (const TSharedPtr<FJsonObject>& O : Summary) Arr.Add(MakeShared<FJsonValueObject>(O));
	TSharedPtr<FJsonObject> Root = MakeShared<FJsonObject>();
	Root->SetArrayField(TEXT("results"), Arr);
	Root->SetStringField(TEXT("jolt"), TEXT("5.7.0 cf16769bb0ede9c45d57d06068ff0689e9702f5c"));
	Root->SetNumberField(TEXT("jolt_threads"), IConsoleManager::Get().FindConsoleVariable(TEXT("sph.Jolt.Threads"))->GetInt());
	FString Out;
	TSharedRef<TJsonWriter<>> W = TJsonWriterFactory<>::Create(&Out);
	FJsonSerializer::Serialize(Root.ToSharedRef(), W);
	FFileHelper::SaveStringToFile(Out, *(OutDir / TEXT("summary.json")));
	UE_LOG(LogSphLab, Display, TEXT("SphLab: DONE, wrote %s"), *OutDir);
}
