#!/bin/bash
# ct_bake_all.sh [chunk] [extra NAME=val]: ct_bake.txt over every zone clip in small chunks (a single big batch crashed the editor's DDC HTTP client).
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; A=Tools/Anatomy_20261201; F=Tools/Foundation_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"; C=${1:-5}; shift
N=$("$PY" -c "import json;print(len(set(x[0] for v in json.load(open(r'Saved/UE59Work/anat/zone_clips.json')).values() for x in v['seqs'])))")
for ((i=0;i<N;i+=C)); do
  r=$(timeout 110 "$PY" $A/xp.py $F/ct_bake.txt "ALL=True" "I0=$i" "I1=$((i+C))" "$@" 2>&1 | tail -1 | cut -c1-160); echo "$i $r"
  case "$r" in *"isError': False"*) ;; *) n=0; until timeout 40 "$PY" $A/xp.py Saved/UE59Work/found/dirty.txt 2>&1 | tail -1 | grep -q "isError': False"; do sleep 10; n=$((n+1)); [ $n -gt 30 ] && { echo STUCK; exit 1; }; done;; esac
  sleep 4
done
echo BAKE_DONE
