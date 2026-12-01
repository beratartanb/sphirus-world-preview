# gen_accept.py <sweep TAG> <sheet TAG>: per-motion acceptance table -> Docs/AssetRegistry/motion-acceptance.md
# Sources: anat/sweep_<TAG>.json (a_sweep: signed distance to props, self overlap), anat/ct_all_<TAG>.json (ct_all: joint angles, contact offset,
# slide), anat/sheet/<sheet TAG>/<zone>.json (start / end), anat/lab_test2.json (end position of the previous accepted battery),
# anat/sheet/<sheet TAG>/review/verdict_*.json (visual review: {zone: {verdict, issues: [...]}}).
# A motion is FAIL / PARTIAL whenever one visible defect of the brief is present; a number that got better is not a pass. User acceptance is a
# separate, empty column.
import sys, os, json, glob, datetime
W = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Saved/UE59Work/anat/'; OUT = 'C:/Users/berat/Documents/Unreal Projects/sphirus_UE59/Docs/AssetRegistry/motion-acceptance.md'
st = sys.argv[1]; sh = sys.argv[2]
SW = json.load(open(W + 'sweep_%s.json' % st)); CT = json.load(open(W + 'ct_all_%s.json' % st)); OLD = json.load(open(W + 'lab_test2.json'))
V = {}
for f in glob.glob(W + 'sheet/%s/review/verdict_*.json' % sh):
    try: V.update(json.load(open(f, encoding='utf-8')))
    except Exception as e: print('bad verdict file', f, e)
G = ('hand', 'knee', 'trunk', 'head', 'elbow'); rows = []; cnt = {}
for z in sorted(SW):
    s = SW[z]; c = CT.get(z, {}); m = json.load(open(W + 'sheet/%s/%s.json' % (sh, z))) if os.path.exists(W + 'sheet/%s/%s.json' % (sh, z)) else None
    tech = []; drv = min(s[g]['D'] for g in G); vis = min(s[g]['V'] for g in G); fd = s['foot']['D']; fv = s['foot']['V']
    if m is None or not m.get('busy'): tech.append('does not start')
    elif z in OLD and max(abs(m['end'][0] - OLD[z][4]), abs(m['end'][1] - OLD[z][5]), abs(m['end'][2] - 93 - OLD[z][6])) > 25 and z not in ('Bound', 'FrontFlip', 'FrontRoll', 'WallRun_L', 'WallRun_R'): tech.append('ends elsewhere')
    if drv < -6: tech.append('prop: driver body %d cm inside %s' % (round(-drv), (s[min(G, key=lambda g: s[g]['D'])]['at'] or ['', '', '', '?'])[3]))
    elif vis < -6: tech.append('visible body %d cm inside a prop' % round(-vis))
    if fd < -6 or fv < -6: tech.append('feet %d cm inside a prop' % round(-min(fd, fv)))
    so = s['self'][0] if s['self'] else None
    if so and so[3] - max(so[2], 0) > 5: tech.append('limb overlap %s %.0f cm (driver %.0f)' % (so[1], so[3], so[2]))
    if c:
        if c['elbow_c'][3] and c['elbow_c'][1] > 20: tech.append('elbow at contact %.0f deg off the source' % c['elbow_c'][1])
        if c['knee_c'][3] and c['knee_c'][1] > 20: tech.append('knee at contact %.0f deg off the source' % c['knee_c'][1])
        if c['elbow_f'][1] > 20 or c['knee_f'][1] > 20: tech.append('free limb %.0f deg off the source' % max(c['elbow_f'][1], c['knee_f'][1]))
        if c['hand_off'][1] > 3: tech.append('hand %.0f cm off its hold' % c['hand_off'][1])
        if c.get('pop', [0])[0] > 6: tech.append('pop %.0f cm in one frame (%s)' % (c['pop'][0], c['pop'][1]))
        if c['hand_slide'][1] > 3 or c['foot_slide'][1] > 3: tech.append('contact slides %.0f cm' % max(c['hand_slide'][1], c['foot_slide'][1]))
    v = V.get(z); vis_s = 'NOT REVIEWED'; vis_i = ''
    if v: vis_s = v.get('verdict', '?'); vis_i = '; '.join(v.get('issues', []))[:260]
    hard = any(t.startswith(('prop:', 'does not', 'visible body', 'ends')) for t in tech)
    if hard or vis_s == 'FAIL': status = 'FAIL'
    elif tech or vis_s in ('PARTIAL', 'NOT REVIEWED'): status = 'PARTIAL'
    else: status = 'PASS (agent)'
    cnt[status] = cnt.get(status, 0) + 1
    rows.append('| %s | %s | %s | %s | %s | |' % (z, status, '; '.join(tech) or 'clean', vis_s, vis_i.replace('|', '/')))
head = ['# Per-motion acceptance — 72 lab moves', '',
        'Generated %s by `Tools/Foundation_20261201/gen_accept.py %s %s`. Technical test, visual review and user acceptance are separate columns.' % (datetime.date.today().isoformat(), st, sh),
        'Technical = offline measures of a full recorded run (props: signed distance of driver / visible bones; limb overlap: body capsules, not yet calibrated on the mesh;',
        'pose: joint angle against the driver; contacts: offset and extra slide at full plan weight). Visual = full-motion sheets (visible rows against driver rows + front camera)',
        'looked at start to end. FAIL = a hard defect (body through geometry, wrong end, does not start, reviewer FAIL). PARTIAL = any other open defect or not reviewed.', '',
        'Totals: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(cnt.items())), '',
        '| Motion | Status | Technical findings | Visual review | Visual issues | User |', '|---|---|---|---|---|---|']
open(OUT, 'w', encoding='utf-8').write('\n'.join(head + rows) + '\n'); print('written', OUT, cnt, 'verdicts', len(V))
