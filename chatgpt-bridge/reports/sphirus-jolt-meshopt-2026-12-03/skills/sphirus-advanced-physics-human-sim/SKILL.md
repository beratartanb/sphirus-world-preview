---
name: sphirus-advanced-physics-human-sim
description: "SPHIRUS Advanced Physics & Human Simulation: the Jolt Physics research integration (isolated SphirusJolt plugin + JoltLab sandbox) and the transferable 'living human' physics methods - soft-keyframe body drive, region strength and recovery, capture-point push decision, catch step through CMC impulse, ragdoll follow, get-up chosen from the lying pose - with the A/B lab that compares Jolt, Chaos and animation-only on walk/run/stop/turns/stairs/slope/wall/mover/push/fall/rapid input and crowd cost. Use when evaluating a physics engine or method for the character, building or running the physics lab, or porting a lab method to the production pawn. Not a second runtime owner."
---

# SPHIRUS Advanced Physics & Human Simulation

## Boundaries
- **Production owners stay single.** The production reaction / recovery / balance work belongs to:
  - `sphirus-active-physical-reactions`: diagnosis and integration criteria for reactions;
  - `sphirus-balance-recovery`: support and capture-point decisions in locomotion;
  - `ue-physics-and-chaos`: engine mechanics;
  - the live pawn owners, read first in `Docs/AssetRegistry/open-issues.md` and the Codex Rehab ledger in `Docs/AgentKnowledge/`.
- **This skill owns** the research lab, the Jolt integration and the proof that a method works before it is ported. It never adds a contact or physics layer to the pawn: traversal contacts have one owner, the contact plan.
- **Jolt is not in the game project.** Decision 2026-12-03: it is not measurably better on the single-character path. It lives only in the sandbox `C:/Users/berat/SphirusBuild/JoltLab`:
  - plugin `SphirusJolt` (`EnabledByDefault: false`);
  - runtime switch `sph.Jolt.Enable 0`.
  Re-open the decision only with a new lab result.
- **No two engines own one body.** Chaos is the authority for the world, capsule and game bodies; Jolt holds mirrors plus its own ragdolls.

## Run the lab (sandbox only; never the game editor)
```
Build.bat JoltLabEditor Win64 Development -Project=C:/Users/berat/SphirusBuild/JoltLab/JoltLab.uproject -WaitMutex -NoHotReloadFromIDE
UnrealEditor.exe JoltLab.uproject -game -windowed -ResX=1280 -ResY=720 -UseFixedTimeStep -FPS=60 -NoSound -unattended -abslog=<log>
```

| Option | Effect |
|---|---|
| `-SphLabModes=Jolt,Chaos` | backends to run |
| `-SphLabNoPerf` / `-SphLabPerfOnly` | skip the crowd test / run only the crowd test |
| `-SphLabPerfCounts=1,8,24` | crowd sizes |
| `-DPCVars=sph.Human.ChaosDrive=0,...` | CVar A/B: `sph.Jolt.Threads`, `sph.Jolt.GravityCancel`, `sph.Human.ChaosNotify`, `ChaosDrive`, `ChaosBodyVsBody`, `ChaosGrandparentFilter` |

Output goes to `Saved/SphLab/<stamp>/`:
- `metrics.csv`, one row per frame;
- `summary.json`, per scenario and per crowd step;
- `shots/`, 4 shots/s.

The outputs are written after every scenario. Guards:
- a lost hero ends the run with an error;
- a perf step slower than 150 ms is aborted and recorded.

Debug order when a run misbehaves:
1. the `BeginRagdoll` log line (reason, disturbance, worst body);
2. hero below the floor;
3. `not_in_locomotion` in the crowd;
4. then the traps in the reference.

**Verify.** Read the summary numbers AND look at the shot sequences per backend before any verdict. Metric artefacts are known: the stairs clearance trace, and the get-up teleport pose jump.

## Methods proven in the lab (port these, not the engine)
1. **Catch step momentum** through `CharacterMovement->AddImpulse(dv, true)`, never `LaunchCharacter`. Pose jump was 3–4× lower on both backends; this matches the V552 lesson.
2. **Soft-keyframe velocity drive per body.** `v = v0 + (vt − v0)·S − g·dt·S`, with region strengths and recovery tau 0.35 s, plus a 0.25 ragdoll muscle tone.
3. **Push decision from the capture-point offset:**
   - < 8 cm: local reaction;
   - < 55 cm: catch step;
   - otherwise: fall;
   - a sustained disturbance above 30 cm for 0.15 s also triggers a fall.
4. **Ragdoll follow.** CMC off; the capsule follows the pelvis at ground + half height. The simulated mesh is DETACHED from the capsule. A ground-probe miss returns the probe point.
5. **Get-up selected from the lying pose.** Face up / face down; align yaw and position; ramp strength over 0.6 s. The visible pose is always the simulated pose.

Each port goes through `sphirus-safe-unreal-iteration` into the existing owner, with an A/B against the current production behaviour. The same scenario names make the lab and game results comparable.

## Not done yet (do not claim)
- hand protection;
- wall reach and touch;
- climbing;
- CharacterVirtual comparison inside UE;
- Black Eye camera coupling;
- real-input latency;
- full-speed video review.

All of these are NOT_TESTED.

## References
- [references/jolt-integration.md](references/jolt-integration.md): pinned sources and licences, stand-alone test status (UnitTests 646/649 with the 3 failures explained), module build rules, frames and units, constraint mapping, tick order, drive model, traps, lab result tables and the promotion decision.
- Shared knowledge: [Docs/AgentKnowledge/README.md](../../../Docs/AgentKnowledge/README.md). Append new lessons to `lessons-inbox.md` in the same task.
