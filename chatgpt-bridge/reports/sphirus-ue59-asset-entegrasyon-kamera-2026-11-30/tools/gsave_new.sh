#!/bin/bash
# gsave_new.sh <owner> <name> <listfile> : like gsave.sh, but for packages CREATED in memory (retargets, new assets).
# listfile = one /Game package per line (CRLF tolerated). Existing packages get a verified backup (--assets), absent ones go to --new.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"; T=Tools/ClaudeUnreal_20261105
PY="/c/Program Files/Epic Games/UE_5.9/Engine/Binaries/ThirdParty/Python3/Win64/python.exe"
O=$1; N=$2_$(date +%H%M%S); L=$3
CLEAN="$T/_gsave_list.txt"
[ -s "$L" ] || { echo "GSAVE_NEW REFUSED: list $L missing or empty"; exit 1; }
tr -d '\r' < "$L" > "$CLEAN"
EX=(); NW=()
while read -r p; do [ -z "$p" ] && continue; f="Content/${p#/Game/}"; if [ -f "$f.uasset" ] || [ -f "$f.umap" ]; then EX+=("$p"); else NW+=("$p"); fi; done < "$CLEAN"
ARGS=(); [ ${#EX[@]} -gt 0 ] && ARGS+=(--assets "${EX[@]}"); [ ${#NW[@]} -gt 0 ] && ARGS+=(--new "${NW[@]}")
echo "GSAVE_NEW existing ${#EX[@]} new ${#NW[@]}"
[ $(( ${#EX[@]} + ${#NW[@]} )) -gt 0 ] || { echo "GSAVE_NEW REFUSED: nothing to save"; exit 1; }
MSYS_NO_PATHCONV=1 "$PY" Tools/SHME_V233_20261027/manifest233.py $N "${ARGS[@]}" | tail -1 | cut -c1-160
SHME_OWNER=$O SHME_KIND=write SHME_MANIFEST="Saved/Codex/SHME_V233_20261027/checkpoint/manifests/$N.json" bash Tools/SHME_V2_20261014/run_v2.sh "$P/$T/_gsave_job.py" gsave 600 | tail -3 | cut -c1-300
tail -1 Saved/Codex/SHME_V233_20261027/gate233.log | cut -c1-220
