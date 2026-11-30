# pack_remap.py: route every Relaxed key of pack_db_spec.SPEC to its X_* pack DB in ABP_Sph_GASP CM_Keys/CM_Vals and the pawn's
# GR_NormVals / GR_TempoVals (same length, written into CM_Vals on tempo enter/exit). Existing key -> value replaced; missing key -> appended.
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
sp = {}; exec(compile(open(P + 'pack_db_spec.py', encoding='utf-8').read(), 'spec', 'exec'), sp)
abp = u.load_asset('/Game/Sphirus/Player/GASP/ABP_Sph_GASP'); cdo = u.get_default_object(abp.generated_class())
pb = u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player'); pc = u.get_default_object(pb.generated_class())
K = list(cdo.get_editor_property('CM_Keys')); V = list(cdo.get_editor_property('CM_Vals'))
N = list(pc.get_editor_property('GR_NormVals')); T = list(pc.get_editor_property('GR_TempoVals'))
assert len(K) == len(V) == len(N) == len(T)
names = [k.get_name() if k else '' for k in K]; ch = []
for db, (src, clips, keys) in sp['SPEC'].items():
    d = u.load_asset(sp['DBDIR'] + '/' + db); assert d and d.get_num_animation_assets() == len(clips), db
    for kn in keys:
        k = u.load_asset(sp['R'] + kn); assert k, kn
        if kn in names:
            i = names.index(kn); V[i] = d; N[i] = d; T[i] = d; ch.append(('set', i, kn, db))
        else:
            K.append(k); V.append(d); N.append(d); T.append(d); names.append(kn); ch.append(('add', len(K) - 1, kn, db))
cdo.set_editor_property('CM_Keys', K); cdo.set_editor_property('CM_Vals', V)
pc.set_editor_property('GR_NormVals', N); pc.set_editor_property('GR_TempoVals', T)
REMAP = (len(K), len(ch), ch)
