using UnrealBuildTool;

// Unreal side of the Jolt lab: a separate Jolt world (never touches Chaos bodies), the Living Human controller with a Jolt and a Chaos
// backend, and the isolated lab level actors. Jolt headers are only included from .cpp files (pimpl), never from public headers.
public class SphirusJolt : ModuleRules
{
	public SphirusJolt(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		bUseUnity = false;
		PublicDependencyModuleNames.AddRange(new string[] { "Core", "CoreUObject", "Engine", "PhysicsCore", "AnimationCore" });
		PrivateDependencyModuleNames.AddRange(new string[] { "SphJoltCore", "RenderCore", "RHI", "Json" });
	}
}
