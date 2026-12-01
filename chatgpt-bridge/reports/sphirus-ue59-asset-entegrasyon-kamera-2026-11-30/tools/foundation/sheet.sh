#!/bin/bash
# sheet.sh TAG "['Zone1','Zone2']" [NAME=val ...]: PIE, sheet_zone.txt, stop PIE.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; A=Tools/Anatomy_20261201; F=Tools/Foundation_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"; T=$1; Z=$2; shift 2
"$PY" $A/mc.py EditorToolset.EditorAppToolset.StartPIE '{}' | cut -c1-60; sleep 6
"$PY" $A/xp.py $F/sheet_zone.txt "TAG='$T'" "ZONES=$Z" "$@" | cut -c1-1200
"$PY" $A/mc.py EditorToolset.EditorAppToolset.StopPIE '{}' | cut -c1-60
