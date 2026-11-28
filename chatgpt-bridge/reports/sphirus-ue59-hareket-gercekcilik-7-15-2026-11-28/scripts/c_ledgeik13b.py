exec(open(__import__('unreal').Paths.project_dir()+'Tools/UE59_20261119/b59.py',encoding='utf8').read())
# c_ledgeik13b.py (control job, in-memory; saved by the gated save job): the ledge hand TwoBoneIK nodes (effector LedgeTL / LedgeTR) keep the
# hand's component-space rotation (bMaintainEffectorRelRot) so the palm stays flat as in the driver pose instead of turning with the forearm.
exec(open(__import__('unreal').Paths.project_dir()+'Tools/SF52_20261105/g_common.py',encoding='utf8').read())
from qa_graph import obj
import re as _re
a=u.load_asset('/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP'); ag=B.get_graph(a,'AnimGraph'); n_=0
for x in B.find_nodes(ag):
    p=pn(x); ii=info(p)
    if 'TwoBoneIK' not in str(ii.node.get_name()): continue
    srcs=[str(s_[1]) for s_ in src((p,'EffectorLocation'))] if 'EffectorLocation' in [str(q.name) for q in ii.input_pins] else []
    if not any(v in ('LedgeTL','LedgeTR') for v in srcs): continue
    nd=ii.node.get_editor_property('node'); tx=nd.export_text()
    t2,c=_re.subn(r'bMaintainEffectorRelRot=(True|False)','bMaintainEffectorRelRot=True',tx)
    if not c: t2=tx[:-1]+',bMaintainEffectorRelRot=True)'
    nd.import_text(t2); ii.node.set_editor_property('node',nd); n_+=1
    print('LIK13B', str(ii.node.get_name()), srcs, 'bMaintainEffectorRelRot=True' in ii.node.get_editor_property('node').export_text())
L.compile_blueprint(a); print('LIK13B n',n_,'err',errs(a))
