#!/bin/bash
# mk_sheet.sh TAG ZONE VIEW [STEP=1] [COLS=6] [H=360]: contact sheet anat/sheet/TAG/_ZONE_VIEW.png from the sheet_zone.txt samples (every STEP-th).
D="C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/UE59Work/anat/sheet/$1"; U="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/UE59Work/anat/sheet/$1"
S=${4:-1}; C=${5:-6}; H=${6:-360}; F=""; i=0
for f in $(ls "$U" | grep "^$2_$3_[0-9]*\.png$" | sort); do if [ $((i % S)) -eq 0 ]; then F="$F,$f"; fi; i=$((i+1)); done
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Tools/Anatomy_20261201/sheet.ps1" -Out "_$2_$3.png" -H $H -Cols $C -Files "${F:1}" -Dir "$D" -Label 2>&1 | tail -1
