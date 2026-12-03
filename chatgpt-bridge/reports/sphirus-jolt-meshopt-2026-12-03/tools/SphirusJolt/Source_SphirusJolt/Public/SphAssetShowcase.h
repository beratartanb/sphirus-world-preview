// SphAssetShowcase.h - in-engine check of the asset factory output (lab, -SphLabShowcase): every LOD of each imported asset rendered from the
// same camera and light (screenshots), then a render-cost test - N instances per forced LOD - recording frame and GPU time.
// Output: Saved/SphLab/showcase_<stamp>/ (summary.json + shots).
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "SphAssetShowcase.generated.h"

class UStaticMesh;
class UStaticMeshComponent;
class UInstancedStaticMeshComponent;
class ACameraActor;

UCLASS()
class SPHIRUSJOLT_API ASphAssetShowcase : public AActor
{
	GENERATED_BODY()
public:
	ASphAssetShowcase();
	virtual void BeginPlay() override;
	virtual void Tick(float DeltaSeconds) override;

private:
	struct FStep { int32 Asset = 0; int32 Lod = 0; bool bPerf = false; bool bClose = false; };
	TArray<FStep> Steps;
	int32 StepIdx = -1;
	float StepTime = 0.f;
	double LastWall = 0.0;
	int32 N = 0; double FrameMs = 0, GpuMs = 0, FrameMax = 0;
	FString OutDir;
	TArray<TSharedPtr<class FJsonObject>> Results;

	UPROPERTY() TArray<TObjectPtr<UStaticMesh>> Meshes;
	TArray<FString> Names;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Single;
	UPROPERTY() TObjectPtr<UInstancedStaticMeshComponent> Crowd;
	UPROPERTY() TObjectPtr<ACameraActor> Cam;
	int32 Instances = 400;

	void BeginStep();
	void EndStep();
	void Frame(UStaticMesh* M, bool bClose, float DistScale = 1.f);
	void Finish();
};
