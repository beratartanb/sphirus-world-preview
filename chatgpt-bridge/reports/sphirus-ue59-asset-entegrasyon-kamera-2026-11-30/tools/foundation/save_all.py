# save_all.py clips|abp|pawn|zone ...: gated saves of the contact-plan work through gsave.sh (manifest + verified backup + write job).
# Clips go in chunks of 20 (one manifest each); the AnimBP and the pawn each alone (never an AnimBP compile and a pawn save in one job).
import sys, json, subprocess, os
P = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59'; os.chdir(P)
BASH = r'C:\Program Files\Git\bin\bash.exe'
def gsave(name, pkgs):
    env = dict(os.environ); env['MSYS_NO_PATHCONV'] = '1'
    r = subprocess.run([BASH, 'Tools/ClaudeUnreal_20261105/gsave.sh', 'emb', name] + pkgs, capture_output=True, text=True, env=env)
    out = (r.stdout + r.stderr).strip().split('\n'); print('---', name, len(pkgs)); print('\n'.join(x[:200] for x in out[-4:])); sys.stdout.flush()
for w in sys.argv[1:]:
    if w == 'clips':
        al = sorted(set(x[0] for v in json.load(open('Saved/UE59Work/anat/zone_clips.json')).values() for x in v['seqs']))
        for i in range(0, len(al), 20): gsave('ctclips%d' % (i // 20 + 1), al[i:i + 20])
    if w == 'abp': gsave('ctabp', ['/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'])
    if w == 'pawn': gsave('ctpawn', ['/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'])
    if w == 'zone': gsave('ctzone', ['/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone'])
print('SAVE_DONE')
