# Feedback loops that work in this project (best first)

| Loop | When | Notes / existing tools |
|---|---|---|
| Offline measurement on a recording | motion defects already captured | `Tools/MotionQA/` (`competence_suite.py` must reproduce C1-C4 first), recorder CSVs; world-space visible-body metrics, frame-id aligned |
| PIE scenario harness with telemetry | runtime behaviour, motion, camera, physics | existing `pie_qa.py`-style scripts and lab zones (`BP_Sph_TravZone`), real `IA_*` input injection; record achieved dt; run k times for pass@k / pass^k |
| Isolated sandbox project / level | engine experiments, risky physics, plugin code | e.g. `C:/Users/berat/SphirusBuild/JoltLab` (own uproject, never the game editor) |
| Automation / Functional test | deterministic gameplay logic, data validation | Session Frontend / `-ExecCmds="Automation RunTests ..."`; discovery works, running is per-task authorised |
| Capture + measure | visual defects (penetration, clipping, framing) | tick-driven captures, side + game camera; measure against the prop / floor, not the driver |
| Log / Insights trace | crashes, ordering, tick prerequisites, perf | `Saved/Logs`, Unreal Insights, Rewind Debugger for animation |
| Differential run | regression between two states | same scenario on checkpoint A vs B (manifest backups), or two CVar settings |
| Scripted human step | only a human can judge (feel, readability) | numbered steps with timestamps and what to look for; the result is a USER verdict |

Tighten every loop: smaller map/level, fixed seed, fixed start transform, scripted input, fixed-step run for logic plus a real-time run for feel (label which). A loop measuring the hidden driver when the defect is on the visible body is not red-capable.
