#!/bin/bash
# sheet_all.sh TAG [batch=9]: sheet_zone.txt over every chain zone (non Grid_), one PIE session per batch. Log: Saved/UE59Work/found/sheet_<TAG>.log
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; F=Tools/Foundation_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"; T=$1; B=${2:-9}; shift; shift
"$PY" -c "
import json
z=sorted(n for n in json.load(open(r'Saved/UE59Work/anat/props.json'))['zones'] if not n.startswith('Grid_'))
for i in range(0,len(z),$B): print(repr(z[i:i+$B]))" > Saved/UE59Work/found/_zb.txt
while IFS= read -r line; do bash $F/sheet.sh $T "$line" "$@" 2>&1 | grep returnValue | grep -v "None" | cut -c1-900; sleep 3; done < Saved/UE59Work/found/_zb.txt
echo SHEETS_DONE
