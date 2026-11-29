#!/bin/bash
cd "/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"
A="exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_arm6.py',encoding='utf8').read())"
B="$A; exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_mode13.py',encoding='utf8').read()); exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_bones15.py',encoding='utf8').read()); exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_palm15.py',encoding='utf8').read())"
R=Saved/UE59Work/p4/rec.sh; P=Saved/UE59Work/b11
VSHOT=1 bash $R a17v_turns $P/plan_turns17.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
VSHOT=1 bash $R a17v_mix $P/plan_mix13.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
VSHOT=1 bash $R a17v_back $P/plan_back17.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
echo VID17_DONE
