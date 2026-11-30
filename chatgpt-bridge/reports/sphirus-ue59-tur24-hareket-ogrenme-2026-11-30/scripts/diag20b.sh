#!/bin/bash
cd "/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; S=$1; shift; D=Saved/UE59Work/r20
H="exec(open(u.Paths.project_dir()+'Tools/UE59_20261129/hk_tr19.py',encoding='utf8').read()); exec(open(u.Paths.project_dir()+'Tools/UE59_20261130/hk_body20.py',encoding='utf8').read()); exec(open(u.Paths.project_dir()+'Tools/UE59_20261130/hk_outfit24.py',encoding='utf8').read())"
rec() { VSHOT=1 VSIDE="$1" bash Saved/UE59Work/p4/rec.sh d20${S}_$2 $D/$3 "$4" "$5" 30 "builtins.CT_SET={${CTS}}; $H" < /dev/null 2>&1 | grep -a "VIDREC"; }
W300="[[-5905,2000,150,100,600,300]]"; B130="[[-5555,2000,65,100,600,130]]"; ST=$(cat $D/stairs.txt)
for t in "$@"; do case $t in
 hitwalk) rec "(330,-70,35,50)" hitwalk p_walk.txt "[[-5905,2000,150,100,300,300]]" "-6250 2000 92 0";;
 hang) rec "(450,-90,90,65)" hang p_hang.txt "$W300" "-6000 2000 92 0";;
 climb360) rec "(450,-90,90,65)" climb360 ../r19/plan_cj2.txt "[[-5905,2000,180,100,600,360]]" "-6000 2000 92 0";;
 runclimb) rec "(450,-90,90,65)" runclimb ../r19/plan_jhit.txt "$W300" "-6500 2000 92 0";;
 back) rec "(380,-90,20,70)" back p_back.txt - "-6000 2000 92 0";;
 stops) rec "(420,180,20,60)" stops ../b11/plan_stops.txt - "";;
 stairjog) rec "(500,-90,80,60)" stairjog p_stair.txt "$ST" "-6100 2000 92 0";;
 stairspr) rec "(500,-90,80,60)" stairspr p_stairs.txt "$ST" "-6400 2000 92 0";;
 drop150|drop250|drop400) hh=${t#drop}; rec "(480,-90,15,65)" $t p_drop.txt "[[-5600,2000,$((hh/2)),500,300,$hh]]" "-5800 2000 $((hh+95)) 0";;
 hop) rec "(380,-90,40,60)" hop ../r19/plan_hop.txt - "-6000 2000 92 0";;
 pillar) rec "(450,-90,60,60)" pillar p_spr.txt "[[-5905,2000,150,40,40,300]]" "-6900 2012 92 0";;
 touchside) rec "(280,0,25,45)" touchside ../r18/plan_touch.txt "[[-5650,2070,150,300,20,300],[-5150,2082,150,300,20,300]]" "-6000 2000 92 0";;
 press) rec "(250,165,30,55)" press p_walk35.txt "[[-5905,2000,150,100,700,300]]" "-6200 2000 92 0";;
 press35) rec "(250,165,30,55)" press35 p_walk35.txt "[[-5905,2000,150,100,700,300]]" "-6200 1830 92 35";;
 corridor) rec "(300,180,40,60)" corridor p_jog.txt "[[-5600,1935,150,800,20,300],[-5600,2065,150,800,20,300]]" "-6500 2000 92 0";;
 sidewalk) rec "(300,180,40,60)" sidewalk p_walk35.txt "[[-5600,2050,150,1200,20,300]]" "-6200 2000 92 0";;
 crouch) rec "(330,-70,10,55)" crouch p_crouch.txt - "-6000 2000 92 0";;
 dropni) rec "(480,-90,15,65)" dropni p_dropni.txt "[[-5600,2000,125,500,300,250]]" "-5800 2000 345 0";;
 climb230) rec "(450,-90,90,65)" climb230 ../r19/plan_cj2.txt "[[-5905,2000,115,100,600,230]]" "-6000 2000 92 0";;
 climb160) rec "(450,-90,90,65)" climb160 ../r19/plan_cj2.txt "[[-5905,2000,80,100,600,160]]" "-6000 2000 92 0";;
 trip) rec "(480,-90,20,65)" trip p_trip.txt "[[-5900,2000,18,30,300,36]]" "-6900 2000 92 0";;
 walk7) rec "(380,-90,20,70)" walk7 p_walk7.txt - "-6000 2000 92 0";;
 runlong) rec "(380,-90,20,70)" runlong p_runlong.txt - "-9000 2000 92 0";;
 runlong2) rec "(380,-90,20,70)" runlong2 p_runlong2.txt - "-6500 2000 92 0";;
 runwall) rec "(450,-90,90,65)" runwall ../r19/plan_jhit2.txt "$W300" "-6300 2000 92 0";;
 runwall2) rec "(450,-90,90,65)" runwall2 ../r19/plan_jhit3.txt "$W300" "-6700 2000 92 0";;
 runwall3) rec "(450,-90,90,65)" runwall3 ../r19/plan_jhit4.txt "$W300" "-6700 2000 92 0";;
 mix) rec "(380,-90,20,70)" mix ../b11/plan_mix13.txt - "";;
esac; done; echo DIAG20B_DONE
