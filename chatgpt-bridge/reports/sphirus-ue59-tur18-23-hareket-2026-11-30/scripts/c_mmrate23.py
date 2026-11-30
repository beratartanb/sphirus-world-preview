# c_mmrate23.py (control, in-memory; saved by the pawn save chain's ABP list): Motion Matching node play-rate range of ABP_Sph_GASP
# (builtins.MMRATE23 = (min, max); was (0.85, 1.15)). Round 23: min 1.0 keeps the walk clip at its own cadence (121/min) when the capsule
# walks slower than the clip (200 cm/s), so the locked stance feet give a shorter step (v / cadence) instead of a slow, long-stepped walk.
import unreal as u, builtins, re
T = u.BlueprintToolset; a = u.load_asset('/Game/Sphirus/Player/GASP/ABP_Sph_GASP'); lo, hi = getattr(builtins, 'MMRATE23', (1.0, 1.15)); done = 0
for g in T.list_graphs(a):
    for n in T.find_nodes(g):
        if n.get_class().get_name() == 'AnimGraphNode_MotionMatching':
            nd = n.get_editor_property('node'); t = nd.export_text()
            m = re.search(r'PlayRate=\(Min=[-0-9.]+,Max=[-0-9.]+\)', t); assert m, t[:300]
            nd.import_text(t.replace(m.group(0), 'PlayRate=(Min=%.6f,Max=%.6f)' % (lo, hi))); n.modify(); n.set_editor_property('node', nd); done += 1
            print('MMRATE23', m.group(0), '->', re.search(r'PlayRate=\([^)]*\)', n.get_editor_property('node').export_text()).group(0))
assert done == 1
u.BlueprintEditorLibrary.compile_blueprint(a); print('MMRATE23 status', a.get_editor_property('status'))
