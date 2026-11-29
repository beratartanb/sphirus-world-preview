# cw_tune.py: set MI_Sph_PondCalystoLake params from Saved/UE59Work/r17/cw_tune.json (in memory).
import unreal as u, json
P = json.load(open(u.Paths.project_saved_dir() + 'UE59Work/r17/cw_tune.json')); mi = u.load_asset('/Game/Sphirus/World/Water/MI_Sph_PondCalystoLake'); L = u.MaterialEditingLibrary
for k, v in P.items():
    if isinstance(v, list): L.set_material_instance_vector_parameter_value(mi, k, u.LinearColor(*v))
    else: L.set_material_instance_scalar_parameter_value(mi, k, v)
L.update_material_instance(mi); print('CWTUNE', P)
