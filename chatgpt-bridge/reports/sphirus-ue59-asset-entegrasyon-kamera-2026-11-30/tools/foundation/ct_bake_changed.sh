#!/bin/bash
# ct_bake_changed.sh: bake only the clips listed in Saved/UE59Work/found/changed.json (names), 5 per call.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; A=Tools/Anatomy_20261201; F=Tools/Foundation_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"
"$PY" -c "
import json
ch=set(json.load(open(r'Saved/UE59Work/found/changed.json'))); al=sorted(set(x[0] for v in json.load(open(r'Saved/UE59Work/anat/zone_clips.json')).values() for x in v['seqs']))
ps=[p for p in al if p.split('/')[-1] in ch]
for i in range(0,len(ps),5): print(repr(ps[i:i+5]))" > Saved/UE59Work/found/_chunks.txt
while IFS= read -r line; do
  r=$(timeout 110 "$PY" $A/xp.py $F/ct_bake.txt "CLIPS=$line" 2>&1 | tail -1 | cut -c1-140); echo "$r"; sleep 3
done < Saved/UE59Work/found/_chunks.txt
echo BAKE_DONE
