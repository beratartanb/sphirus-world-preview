#!/bin/bash
# sweep_all.sh TAG: sweep_zone.txt over all 72 chain zones, 18 per PIE session.
P="/c/Users/berat/Documents/Unreal Projects/sphirus_UE59"; cd "$P"
for b in 0 18 36 54; do bash Tools/Anatomy_20261201/sweep.sh $1 $b $((b+18)) | grep "returnValue': \"" | cut -c1-200; done; echo SWEEP_DONE
