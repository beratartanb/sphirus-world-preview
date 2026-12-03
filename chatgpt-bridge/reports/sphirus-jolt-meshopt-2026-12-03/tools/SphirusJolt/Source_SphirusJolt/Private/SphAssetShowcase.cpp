#include "SphAssetShowcase.h"
#include "Camera/CameraActor.h"
#include "Camera/CameraComponent.h"
#include "Components/DirectionalLightComponent.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Components/SkyAtmosphereComponent.h"
#include "Components/SkyLightComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Dom/JsonObject.h"
#include "Engine/DirectionalLight.h"
#include "Engine/SkyLight.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "HAL/FileManager.h"
#include "HAL/PlatformMisc.h"
#include "HAL/PlatformTime.h"
#include "Misc/DateTime.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"
#include "RHI.h"
#include "Serialization/JsonSerializer.h"
#include "Serialization/JsonWriter.h"
#include "UnrealClient.h"

DEFINE_LOG_CATEGORY_STATIC(LogSphShowcase, Log, All);

// Steps: for each asset, a close shot per LOD (forced), then the cost test per LOD (forced) plus "auto" (engine LOD selection, -1).
// Same sun / sky / camera rule for every shot, so pixel differences are the mesh, not the light.
ASphAssetShowcase::ASphAssetShowcase()
{
	PrimaryActorTick.bCanEverTick = true;
	PrimaryActorTick.TickGroup = TG_PostUpdateWork;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
}

void ASphAssetShowcase::BeginPlay()
{
	Super::BeginPlay();
	OutDir = FPaths::ConvertRelativePathToFull(FPaths::ProjectSavedDir() / TEXT("SphLab") / (TEXT("showcase_") + FDateTime::Now().ToString(TEXT("%Y%m%d_%H%M%S"))));
	IFileManager::Get().MakeDirectory(*(OutDir / TEXT("shots")), true);

	ADirectionalLight* Sun = GetWorld()->SpawnActor<ADirectionalLight>(FVector(0, 0, 1000), FRotator(-35.f, 40.f, 0.f));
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

	UStaticMeshComponent* Floor = NewObject<UStaticMeshComponent>(this, TEXT("Floor"));
	Floor->SetStaticMesh(LoadObject<UStaticMesh>(nullptr, TEXT("/Engine/BasicShapes/Plane.Plane")));
	Floor->SetupAttachment(RootComponent); Floor->SetWorldScale3D(FVector(400.f)); Floor->SetWorldLocation(FVector(0, 0, -0.5f));
	Floor->RegisterComponent();

	const TCHAR* Paths[] = { TEXT("/Game/AssetFactory/rock/SM_rock.SM_rock"), TEXT("/Game/AssetFactory/window/SM_window.SM_window"), TEXT("/Game/AssetFactory/mask/SM_mask.SM_mask") };
	const TCHAR* Nm[] = { TEXT("rock"), TEXT("window"), TEXT("mask") };
	for (int32 i = 0; i < 3; ++i)
	{
		UStaticMesh* M = LoadObject<UStaticMesh>(nullptr, Paths[i]);
		if (!M) { UE_LOG(LogSphShowcase, Error, TEXT("Showcase: missing %s"), Paths[i]); continue; }
		Meshes.Add(M); Names.Add(Nm[i]);
	}
	Single = NewObject<UStaticMeshComponent>(this, TEXT("Single"));
	Single->SetupAttachment(RootComponent); Single->RegisterComponent();
	Crowd = NewObject<UInstancedStaticMeshComponent>(this, TEXT("Crowd"));
	Crowd->SetupAttachment(RootComponent); Crowd->RegisterComponent();
	Cam = GetWorld()->SpawnActor<ACameraActor>(FVector(0, -400, 150), FRotator::ZeroRotator);
	Cam->GetCameraComponent()->SetFieldOfView(40.f);
	Cam->GetCameraComponent()->bConstrainAspectRatio = false;
	if (APlayerController* PC = GetWorld()->GetFirstPlayerController()) PC->SetViewTarget(Cam);

	for (int32 a = 0; a < Meshes.Num(); ++a)
	{
		const int32 NL = Meshes[a]->GetNumLODs();
		for (int32 l = 0; l < NL; ++l) { Steps.Add({ a, l, false, true }); Steps.Add({ a, l, false, false }); }
		for (int32 l = -1; l < NL; ++l) Steps.Add({ a, l, true, false });
	}
	UE_LOG(LogSphShowcase, Display, TEXT("Showcase: %d assets, %d steps, out %s"), Meshes.Num(), Steps.Num(), *OutDir);
	LastWall = FPlatformTime::Seconds();
	BeginStep();
}

void ASphAssetShowcase::Frame(UStaticMesh* M, bool bClose, float DistScale)
{
	const FBoxSphereBounds B = M->GetBounds();
	const float R = B.SphereRadius;
	const float Fov = FMath::DegreesToRadians(Cam->GetCameraComponent()->FieldOfView * 0.5f);
	// close: the mesh fills the frame; mid: 4x further (where a player would usually see a prop of this size)
	const float D = R / FMath::Tan(Fov) * (bClose ? 1.05f : 4.f) * DistScale;
	const FVector C = Single->GetComponentTransform().TransformPosition(B.Origin);
	const FVector Dir = FRotator(-12.f, 60.f, 0.f).Vector();
	Cam->SetActorLocationAndRotation(C - Dir * D, Dir.Rotation());
}

void ASphAssetShowcase::BeginStep()
{
	++StepIdx; StepTime = 0.f; N = 0; FrameMs = GpuMs = FrameMax = 0;
	if (StepIdx >= Steps.Num()) { Finish(); return; }
	const FStep& S = Steps[StepIdx];
	UStaticMesh* M = Meshes[S.Asset];
	const FBoxSphereBounds B = M->GetBounds();
	if (!S.bPerf)
	{
		Crowd->ClearInstances(); Crowd->SetVisibility(false);
		Single->SetStaticMesh(M); Single->SetVisibility(true);
		// stand the mesh on the floor
		Single->SetWorldLocation(FVector(0, 0, -(B.Origin.Z - B.BoxExtent.Z)));
		Single->SetForcedLodModel(S.Lod + 1); // 0 = auto, n = LOD n-1
		Frame(M, S.bClose);
	}
	else
	{
		Single->SetVisibility(false);
		Crowd->ClearInstances(); Crowd->SetStaticMesh(M); Crowd->SetVisibility(true);
		Crowd->SetForcedLodModel(S.Lod + 1);
		const float Sp = FMath::Max(B.SphereRadius * 2.4f, 60.f);
		const int32 Side = FMath::CeilToInt(FMath::Sqrt(float(Instances)));
		for (int32 i = 0; i < Instances; ++i)
		{
			const FVector P((i % Side) * Sp, (i / Side) * Sp, -(B.Origin.Z - B.BoxExtent.Z));
			Crowd->AddInstance(FTransform(FRotator(0.f, (i * 37) % 360, 0.f), P));
		}
		// the whole grid in view from a raised angle: every instance is drawn, LOD choice (auto) sees a spread of distances
		const FVector Mid(Side * Sp * 0.5f, Side * Sp * 0.5f, 0.f);
		const FVector Eye = Mid + FVector(-Side * Sp * 0.75f, -Side * Sp * 0.75f, Side * Sp * 0.55f);
		Cam->SetActorLocationAndRotation(Eye, (Mid - Eye).Rotation());
	}
}

void ASphAssetShowcase::EndStep()
{
	const FStep& S = Steps[StepIdx];
	const FString Lod = S.Lod < 0 ? TEXT("auto") : FString::Printf(TEXT("LOD%d"), S.Lod);
	TSharedPtr<FJsonObject> O = MakeShared<FJsonObject>();
	O->SetStringField(TEXT("asset"), Names[S.Asset]);
	O->SetStringField(TEXT("lod"), Lod);
	O->SetBoolField(TEXT("nanite"), Meshes[S.Asset]->IsNaniteEnabled());
	if (S.bPerf)
	{
		const double Nd = FMath::Max(N, 1);
		O->SetStringField(TEXT("kind"), TEXT("cost"));
		O->SetNumberField(TEXT("instances"), Instances);
		O->SetNumberField(TEXT("frames"), N);
		O->SetNumberField(TEXT("frame_ms_avg"), FrameMs / Nd); O->SetNumberField(TEXT("frame_ms_max"), FrameMax);
		O->SetNumberField(TEXT("gpu_ms_avg"), GpuMs / Nd);
		O->SetNumberField(TEXT("triangles_per_instance"), S.Lod < 0 ? -1 : Meshes[S.Asset]->GetNumTriangles(S.Lod));
		UE_LOG(LogSphShowcase, Display, TEXT("Showcase cost %s %s x%d: frame %.2f ms (max %.2f), gpu %.2f ms"), *Names[S.Asset], *Lod, Instances, FrameMs / Nd, FrameMax, GpuMs / Nd);
	}
	else
	{
		O->SetStringField(TEXT("kind"), S.bClose ? TEXT("shot_close") : TEXT("shot_mid"));
		O->SetNumberField(TEXT("triangles"), Meshes[S.Asset]->GetNumTriangles(FMath::Max(S.Lod, 0)));
	}
	Results.Add(O);
}

void ASphAssetShowcase::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	const double Now = FPlatformTime::Seconds();
	const double WallMs = (Now - LastWall) * 1000.0;
	LastWall = Now;
	if (StepIdx >= Steps.Num()) return;
	const FStep& S = Steps[StepIdx];
	StepTime += DeltaSeconds;
	if (!S.bPerf)
	{
		// let streaming, Lumen and the sky capture settle, then one shot
		if (StepTime > 1.2f && N == 0)
		{
			const FString Tag = FString::Printf(TEXT("%s_%s_%s"), *Names[S.Asset], S.bClose ? TEXT("close") : TEXT("mid"), *FString::Printf(TEXT("LOD%d"), S.Lod));
			FScreenshotRequest::RequestScreenshot(OutDir / TEXT("shots") / (Tag + TEXT(".png")), false, false);
			N = 1;
		}
		if (StepTime > 1.5f) { EndStep(); BeginStep(); }
		return;
	}
	if (StepTime > 1.0f)
	{
		++N; FrameMs += WallMs; FrameMax = FMath::Max(FrameMax, WallMs);
		GpuMs += FPlatformTime::ToMilliseconds(RHIGetGPUFrameCycles(0));
	}
	if (StepTime > 1.0f && N == 30)
	{
		const FString Tag = FString::Printf(TEXT("%s_cost_%s"), *Names[S.Asset], S.Lod < 0 ? TEXT("auto") : *FString::Printf(TEXT("LOD%d"), S.Lod));
		FScreenshotRequest::RequestScreenshot(OutDir / TEXT("shots") / (Tag + TEXT(".png")), false, false);
	}
	if (StepTime > 4.0f) { EndStep(); BeginStep(); }
}

void ASphAssetShowcase::Finish()
{
	TArray<TSharedPtr<FJsonValue>> Arr;
	for (const TSharedPtr<FJsonObject>& O : Results) Arr.Add(MakeShared<FJsonValueObject>(O));
	TSharedPtr<FJsonObject> Root = MakeShared<FJsonObject>();
	Root->SetArrayField(TEXT("results"), Arr);
	Root->SetStringField(TEXT("rhi"), GDynamicRHI ? GDynamicRHI->GetName() : TEXT("?"));
	Root->SetStringField(TEXT("gpu"), GRHIAdapterName);
	FString Out;
	TSharedRef<TJsonWriter<>> W = TJsonWriterFactory<>::Create(&Out);
	FJsonSerializer::Serialize(Root.ToSharedRef(), W);
	FFileHelper::SaveStringToFile(Out, *(OutDir / TEXT("summary.json")));
	UE_LOG(LogSphShowcase, Display, TEXT("Showcase: DONE, wrote %s"), *OutDir);
	FPlatformMisc::RequestExit(false);
}
