cd "/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"
A="exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_arm6.py',encoding='utf8').read())"
B="$A; exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_mode13.py',encoding='utf8').read()); exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_bones15.py',encoding='utf8').read()); exec(open(u.Paths.project_dir()+'Tools/UE59_20261126/hk_palm15.py',encoding='utf8').read())"
R=Saved/UE59Work/p4/rec.sh; P=Saved/UE59Work/b11; T=${1:-c17}
STAIRS="[[-5700,2000,9,60,400,18],[-5640,2000,18,60,400,36],[-5580,2000,27,60,400,54],[-5520,2000,36,60,400,72],[-5300,2000,36,380,400,72]]"
VSHOT=1 VSIDE="(330,-90,20,60)" bash $R ${T}_idle $P/plan_idle18.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
VSHOT=1 VSIDE="(420,-90,20,50)" bash $R ${T}_stops $P/plan_stops.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
bash $R ${T}_turns $P/plan_turns17.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
bash $R ${T}_back $P/plan_back17.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
VSHOT=1 VSIDE="(380,-90,20,70)" bash $R ${T}_stairs $P/plan_stairs17.txt "$STAIRS" "-6000 2000 92 0" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
bash $R ${T}_mix $P/plan_mix13.txt - "" 30 "builtins.CT_SET={}; $B" < /dev/null 2>&1 | grep -a "EXISTS\|VIDREC"
grep -a -c "Accessed None" "$(ls -t Saved/Logs/emb_*.log 2>/dev/null | head -1)" 2>/dev/null; echo BAT17_DONE
