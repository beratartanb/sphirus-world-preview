# c_palmorder24.py (control job, in-memory build on ABP_Sph_Body_GASP; saved later by w_save18b): round 24 wall-press wrist.
# Chain was: reach IK (RPt) -> PalmR/PalmL ModifyBone (world rotation, Replace) -> foot IK R/L -> LedgeTR/TL TwoBoneIK
# (bMaintainEffectorRelRot True) -> next. The wall touch drives LedgeT*, whose IK turns the hand with the forearm AFTER the palm node,
# so every palm-rotation change was overwritten (round 23: three variants, identical 72-99 deg wrists). New chain: reach IK -> foot IK R/L
# -> LedgeTR/TL -> PalmR/PalmL -> next. PalmA is 0 while a ledge hang owns the hand, so ledge hands are unchanged.
exec(open(__import__('unreal').Paths.project_dir()+'Tools/UE59_20261119/b59.py',encoding='utf8').read())
exec(open(__import__('unreal').Paths.project_dir()+'Tools/SF52_20261105/g_common.py',encoding='utf8').read())
from qa_graph import obj
a = u.load_asset('/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'); ag = B.get_graph(a, 'AnimGraph')
N = [pn(x) for x in B.find_nodes(ag)]
def kind(p):
    o = obj(p); tn = type(o).__name__
    try: t = o.get_editor_property('node').export_text()
    except Exception: t = ''
    return tn, t
def pose_in(p): return [str(x.name) for x in info(p).input_pins if 'Pose' in str(x.name)][0]
def pose_out(p): return [str(x.name) for x in info(p).output_pins][0]
palm, foot, ledge = {}, {}, {}
for p in N:
    tn, t = kind(p)
    for s in ('l', 'r'):
        if tn == 'AnimGraphNode_ModifyBone' and 'BoneName="hand_%s"' % s in t and 'RotationSpace=BCS_WorldSpace' in t and 'RotationMode=BMM_Replace' in t: palm[s] = p
        if tn == 'AnimGraphNode_TwoBoneIK' and 'IKBone=(BoneName="foot_%s")' % s in t: foot[s] = p
        if tn == 'AnimGraphNode_TwoBoneIK' and 'IKBone=(BoneName="hand_%s")' % s in t and 'bMaintainEffectorRelRot=True' in t: ledge[s] = p
assert len(palm) == len(foot) == len(ledge) == 2, (palm.keys(), foot.keys(), ledge.keys())
def srcn(p): s = src((p, pose_in(p))); assert len(s) == 1, s; return s[0]
# expected current chain
X = srcn(palm['r']); assert srcn(palm['l'])[0] == palm['r'] and srcn(foot['r'])[0] == palm['l'] and srcn(ledge['r'])[0] == foot['l'] and srcn(ledge['l'])[0] == ledge['r'], 'chain differs'
cons = [(p, pose_in(p)) for p in N if p not in (palm['r'], palm['l'], foot['r'], foot['l'], ledge['r'], ledge['l']) and any('Pose' in str(x.name) for x in info(p).input_pins) and src((p, pose_in(p))) and src((p, pose_in(p)))[0][0] == ledge['l']]
assert len(cons) == 1, cons; C = cons[0]
disconnect((palm['r'], pose_in(palm['r']))); disconnect((foot['r'], pose_in(foot['r']))); disconnect(C)
connect(X, (foot['r'], pose_in(foot['r'])))
connect((ledge['l'], pose_out(ledge['l'])), (palm['r'], pose_in(palm['r'])))
connect((palm['l'], pose_out(palm['l'])), C)
L.compile_blueprint(a); e = errs(a); print('PALM24 ERR', e); assert not e
print('PALM24 chain ok', srcn(foot['r'])[0] == X[0], srcn(palm['r'])[0] == ledge['l'], src(C)[0][0] == palm['l'], 'status', a.get_editor_property('status'))
