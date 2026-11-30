# db_finalize.py: rename the CoPilot-created '/Game/Sphirus/Player/GASP/DB/Pack/PSDatabase' to DB_NAME and copy schema / biases / sampling from the
# Relaxed source DB of pack_db_spec.SPEC. Usage inside execute_python: DB_NAME = '...'; exec(open(...).read())
import unreal as u
P = u.Paths.project_dir() + 'Tools/AssetIntake_20261130/'
sp = {}; exec(compile(open(P + 'pack_db_spec.py', encoding='utf-8').read(), 'spec', 'exec'), sp)
D = sp['DBDIR'] + '/'
name = globals().get('DB_NAME')
ok = u.EditorAssetLibrary.rename_asset(D + 'PSDatabase', D + name)
ref = u.load_asset(sp['SPEC'][name][0]); db = u.load_asset(D + name)
for p in ('schema', 'continuing_pose_cost_bias', 'base_cost_bias', 'looping_cost_bias', 'normalization_set', 'exclude_from_database_parameters', 'additional_extrapolation_time', 'pose_search_mode', 'tags'):
    try: db.set_editor_property(p, ref.get_editor_property(p))
    except Exception: pass
FINAL = (ok, name, db.get_editor_property('schema').get_name())
