#!/bin/bash
# vz.sh LABEL ZN "SEQ" [NAME=val ...]: start PIE, run vis_zone.txt for one zone, stop PIE. Output anat/vis/LABEL.json + shots.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; A=Tools/Anatomy_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"
L=$1; Z=$2; S=$3; shift 3
"$PY" $A/mc.py EditorToolset.EditorAppToolset.StartPIE '{}' | cut -c1-120; sleep 6
"$PY" $A/xp.py $A/vis_zone.txt "LABEL='$L'" "ZN='$Z'" "SEQ=$S" "TOTAL=${TOTAL:-14}" "$@" > Saved/UE59Work/anat/vis/$L.out 2>&1; head -c 300 Saved/UE59Work/anat/vis/$L.out; echo
"$PY" $A/mc.py EditorToolset.EditorAppToolset.StopPIE '{}' | cut -c1-120
