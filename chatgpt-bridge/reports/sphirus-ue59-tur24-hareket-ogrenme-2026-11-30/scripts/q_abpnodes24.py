# q_abpnodes24.py (read-only control): visible body ABP AnimGraph skeletal-control nodes and the variables wired to them.
exec(open(__import__('unreal').Paths.project_dir()+'Tools/UE59_20261119/b59.py',encoding='utf8').read())
exec(open(__import__('unreal').Paths.project_dir()+'Tools/SF52_20261105/g_common.py',encoding='utf8').read())
from qa_graph import obj
import re
a = u.load_asset('/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'); ag = B.get_graph(a, 'AnimGraph'); out = []
for x in B.find_nodes(ag):
    p = pn(x); o = obj(p); tn = type(o).__name__
    if 'AnimGraphNode' not in tn: continue
    try: t = o.get_editor_property('node').export_text()
    except Exception: t = ''
    keys = re.findall(r'(IKBone=\([^)]*\)|BoneToModify=\([^)]*\)|EffectorLocationSpace=\w+|RotationMode=\w+|RotationSpace=\w+|TranslationMode=\w+|TranslationSpace=\w+|bMaintainEffectorRelRot=\w+|bTakeRotationFromEffectorSpace=\w+|EffectorTarget=\([^)]*\)|JointTargetLocationSpace=\w+)', t)
    ins = []
    try:
        for pin in info(p).input_pins:
            s = src((p, str(pin.name)))
            if s: ins.append('%s<-%s' % (pin.name, str(s[0][0])[-30:] + ':' + str(s[0][1])))
    except Exception as e: ins.append('err ' + str(e)[:40])
    if keys or 'Modify' in tn or 'TwoBone' in tn: out.append('%s %s | %s' % (tn, ' '.join(keys), ' '.join(ins)))
open(u.Paths.project_dir() + 'Saved/UE59Work/r23/abpnodes24.txt', 'w').write('\n'.join(out)); print('ABPN24', len(out))
