using System.IO;
using UnrealBuildTool;

// Jolt Physics 5.7.0 (MIT, github.com/jrouwe/JoltPhysics @ cf16769) compiled from source as its own module.
// No PCH, no unity: the Jolt translation units never see Unreal headers. The JPH_* definitions below are PUBLIC so every
// module that includes Jolt headers is compiled with the same configuration (Jolt checks this with JPH_VERSION_ID / ConfigurationString).
public class SphJoltCore : ModuleRules
{
	public SphJoltCore(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.NoPCHs;
		bUseUnity = false;
		bEnableExceptions = false;
		OptimizeCode = CodeOptimization.Always;
		CppCompileWarningSettings.UndefinedIdentifierWarningLevel = WarningLevel.Off;
		CppCompileWarningSettings.ShadowVariableWarningLevel = WarningLevel.Off;
		CppCompileWarningSettings.UnsafeTypeCastWarningLevel = WarningLevel.Off;
		bDisableStaticAnalysis = true;

		PublicIncludePaths.Add(ModuleDirectory);
		PrivateDependencyModuleNames.Add("Core");

		// Single precision, no debug renderer / profiler / object stream, asserts off: smallest and deterministic per build.
		PublicDefinitions.Add("JPH_OBJECT_LAYER_BITS=16");
		if (Target.LinkType == TargetLinkType.Modular)
		{
			// Editor / modular builds: Jolt lives in this DLL and is used from SphirusJolt.
			PublicDefinitions.Add("JPH_SHARED_LIBRARY");
			PrivateDefinitions.Add("JPH_BUILD_SHARED_LIBRARY");
		}
	}
}
