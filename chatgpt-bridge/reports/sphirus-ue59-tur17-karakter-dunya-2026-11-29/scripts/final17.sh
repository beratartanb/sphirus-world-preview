#!/bin/bash
# final17.sh: round 17 final recordings from the reloaded saved state - player-camera route video + after-character battery (tag a17).
cd "/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"
A="exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_arm6.py',encoding='utf8').read())"; HC="$A; exec(open(u.Paths.project_dir()+'Tools/UE59_20261129/hk_cam17.py',encoding='utf8').read())"
MAP=/Game/GraceRanger/Maps/L_GR_SphirusHouse VSHOT=1 bash Saved/UE59Work/p4/rec.sh r17_route_final Saved/UE59Work/b11/plan_route17e.txt - "845 1250 245 -90" 30 "builtins.CT_SET={}; builtins.CAM17_T=(999,999,999); $HC" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
bash Saved/UE59Work/r17/bat17.sh a17 2>&1 | tail -8
echo FINAL17_DONE
