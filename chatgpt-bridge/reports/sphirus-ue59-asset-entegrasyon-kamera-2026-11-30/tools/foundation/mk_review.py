# mk_review.py TAG [zone ...]: review sheets from the sheet_zone.txt samples (anat/sheet/TAG):
#   <zone>_A.png  rows alternate VISIBLE body (side camera) / DRIVER mannequin (same camera, same instants), 6 per row, up to 12 instants
#   <zone>_B.png  visible body, front-quarter camera, up to 12 instants
# and review/TAG/index.json {zone: {n, dur, end, picks (sample indices), times, montages}}.
import sys, os, json, math, subprocess
W = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\anat\sheet'; tag = sys.argv[1]; D = os.path.join(W, tag); OUT = os.path.join(D, 'review'); os.makedirs(OUT, exist_ok=True)
PS = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201\sheet.ps1'
zs = sys.argv[2:] or sorted(f[:-5] for f in os.listdir(D) if f.endswith('.json'))
def pick(n, k):
    if n <= k: return list(range(n))
    return sorted(set(int(round(i * (n - 1) / (k - 1))) for i in range(k)))
def sheet(out, files, cols, h):
    r = subprocess.run(['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', PS, '-Out', out, '-H', str(h), '-Cols', str(cols), '-Files', ','.join(files), '-Dir', D, '-Label'], capture_output=True, text=True); return r.stdout.strip().split('\n')[-1]
idx = {}
for z in zs:
    m = json.load(open(os.path.join(D, z + '.json'))); n = m['n']
    if n == 0: idx[z] = {'n': 0}; continue
    pa = pick(n, 12); pa += [pa[-1]] * ((-len(pa)) % 6); files = []          # full rows of 6 (the last instant repeats), so visible / driver rows stay aligned
    for i in range(0, len(pa), 6):
        row = pa[i:i + 6]; files += ['%s_side_%02d.png' % (z, k) for k in row] + ['%s_drv_%02d.png' % (z, k) for k in row]
    a = sheet('review\%s_A.png' % z, files, 6, 400)
    pb = pick(n, 12); pb += [pb[-1]] * ((-len(pb)) % 6); b = sheet('review\%s_B.png' % z, ['%s_front_%02d.png' % (z, k) for k in pb], 6, 400)
    idx[z] = {'n': n, 'dur': m['dur'], 'end': m['end'], 'busy': m['busy'], 'A': pa, 'B': pb, 'meta': m['meta']}; print(z, n, a, '|', b)
json.dump(idx, open(os.path.join(OUT, 'index.json'), 'w'), indent=0)
