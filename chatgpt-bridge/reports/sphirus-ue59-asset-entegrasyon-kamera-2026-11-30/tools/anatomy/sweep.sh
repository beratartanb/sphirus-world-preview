#!/bin/bash
# sweep.sh TAG B0 B1 [NAME=val ...]: PIE, sweep_zone.txt for zones [B0:B1), stop PIE.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; A=Tools/Anatomy_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"
T=$1; B0=$2; B1=$3; shift 3
"$PY" $A/mc.py EditorToolset.EditorAppToolset.StartPIE '{}' | cut -c1-80; sleep 6
"$PY" $A/xp.py $A/sweep_zone.txt "TAG='$T'" "B0=$B0" "B1=$B1" "$@" | cut -c1-1600
"$PY" $A/mc.py EditorToolset.EditorAppToolset.StopPIE '{}' | cut -c1-80; sleep 2
