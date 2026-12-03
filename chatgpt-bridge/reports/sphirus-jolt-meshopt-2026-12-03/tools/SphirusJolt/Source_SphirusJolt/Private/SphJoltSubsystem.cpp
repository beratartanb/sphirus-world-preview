#include "SphJoltSubsystem.h"
#include "Engine/World.h"
#include "Engine/Level.h"
#include "HAL/IConsoleManager.h"
#include "HAL/PlatformMisc.h"

static TAutoConsoleVariable<int32> CVarSphJoltEnable(TEXT("sph.Jolt.Enable"), 1,
	TEXT("1: create the Sphirus Jolt world for game worlds (lab). 0: no Jolt world; Living Human falls back to Chaos/AnimOnly. Read when a world starts."));
static TAutoConsoleVariable<int32> CVarSphJoltThreads(TEXT("sph.Jolt.Threads"), 4, TEXT("Jolt job threads (1..16)."));

void FSphJoltStepTick::ExecuteTick(float DeltaTime, ELevelTick TickType, ENamedThreads::Type CurrentThread, const FGraphEventRef& MyCompletionGraphEvent)
{
	if (Owner) Owner->Step(DeltaTime);
}

bool USphJoltSubsystem::IsJoltEnabled() { return CVarSphJoltEnable.GetValueOnGameThread() != 0; }

bool USphJoltSubsystem::ShouldCreateSubsystem(UObject* Outer) const
{
	const UWorld* W = Cast<UWorld>(Outer);
	return W && W->IsGameWorld() && IsJoltEnabled();
}

void USphJoltSubsystem::OnWorldBeginPlay(UWorld& InWorld)
{
	Super::OnWorldBeginPlay(InWorld);
	Jolt.Init(CVarSphJoltThreads.GetValueOnGameThread());
	StepTick.Owner = this;
	StepTick.bCanEverTick = true;
	StepTick.bTickEvenWhenPaused = false;
	StepTick.TickGroup = TG_DuringPhysics;
	StepTick.RegisterTickFunction(InWorld.PersistentLevel);
}

void USphJoltSubsystem::Deinitialize()
{
	if (StepTick.IsTickFunctionRegistered()) StepTick.UnRegisterTickFunction();
	Jolt.Shutdown();
	Super::Deinitialize();
}

void USphJoltSubsystem::Step(float Dt)
{
	Jolt.Step(Dt);
	Jolt.ConsumeImpacts(LastImpacts);
	++Steps;
}
