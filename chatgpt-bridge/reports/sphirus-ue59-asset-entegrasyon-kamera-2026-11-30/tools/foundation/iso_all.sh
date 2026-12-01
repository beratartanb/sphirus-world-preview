#!/bin/bash
# iso_all.sh "src cur fk" [chunk]: run iso_make.txt over Saved/UE59Work/found/clips_all.json in chunks.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; A=Tools/Anatomy_20261201; F=Tools/Foundation_20261201
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"
N=$("$PY" -c "import json;print(len(json.load(open(r'Saved/UE59Work/found/clips_all.json'))))"); C=${2:-20}
for ((i=0;i<N;i+=C)); do
  VV="$1" I=$i CC=$C "$PY" -c "import json,os;i=int(os.environ['I']);c=json.load(open(r'Saved/UE59Work/found/clips_all.json'))[i:i+int(os.environ['CC'])];print('CLIPS=%r'%c);print('VARS=%r; S=%s'%(os.environ['VV'].split(),os.environ.get('SF','1.075')))" > Saved/UE59Work/found/_run.txt
  cat $F/iso_make.txt >> Saved/UE59Work/found/_run.txt
  echo "$i $("$PY" $A/xp.py Saved/UE59Work/found/_run.txt | cut -c1-200)"
done
echo ISO_DONE
