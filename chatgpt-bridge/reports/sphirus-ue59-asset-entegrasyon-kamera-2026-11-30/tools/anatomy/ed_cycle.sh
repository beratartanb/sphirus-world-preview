#!/bin/bash
# ed_cycle.sh <log_name> [editor args...] : quit the running editor (no dirty packages expected), start a fresh one with optional extra arguments
# (e.g. -UseFixedTimeStep -FPS=60), wait for the runner + MCP, load the lab play map. Never kills a process: waits for a clean exit.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P" || exit 1
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"; L=$1; shift
if tasklist 2>/dev/null | grep -qi "UnrealEditor.exe"; then
  D=$("$PY" Tools/AssetIntake_20261130/list_dirty_mcp.py 2>&1 | tail -1)
  case "$D" in *"'returnValue': ''"*) ;; *) echo "REFUSED: dirty packages: $D"; exit 2;; esac
  echo 'import unreal as u' > Saved/UE59Work/anat/_quit.txt; echo 'u.SystemLibrary.quit_editor()' >> Saved/UE59Work/anat/_quit.txt
  "$PY" Tools/Anatomy_20261201/xp.py Saved/UE59Work/anat/_quit.txt > /dev/null 2>&1
  for i in $(seq 1 90); do tasklist 2>/dev/null | grep -qi "UnrealEditor.exe" || break; sleep 2; done
  tasklist 2>/dev/null | grep -qi "UnrealEditor.exe" && { echo "EDITOR_STILL_RUNNING"; exit 3; }
fi
V219_EDARGS="$*" SHME_OWNER=emb bash Tools/SHME_V2_20261014/v2_editor_launch.sh "$L" | tail -2
for i in $(seq 1 60); do "$PY" Tools/Anatomy_20261201/xp.py Tools/Anatomy_20261201/lab_apply.txt "STEP='where'" 2>/dev/null | grep -q "returnValue" && break; sleep 5; done
"$PY" Tools/Anatomy_20261201/xp.py Tools/Anatomy_20261201/lab_apply.txt "STEP='open'" "MAP='/Game/Sphirus/Test/L_Sph_TraversalLab_Play'" | cut -c1-120
# PoseSearch index build must finish before PIE time advances
for i in $(seq 1 60); do n=$(grep -a -c "BuildIndex" "Saved/Logs/$L.log" 2>/dev/null); [ "${n:-0}" -gt 80 ] && break; sleep 5; done
echo "CYCLE_DONE $L buildindex=${n:-0}"
