# verify17.py (read-only): round 17 saved-state check after editor relaunch.
import unreal as u, json
W = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(); A = {x.get_actor_label(): x for x in u.GameplayStatics.get_all_actors_of_class(W, u.Actor)}
o = {'map': W.get_name()}
cam = u.get_default_object(u.load_asset('/Game/Sphirus/Player/Camera/AC_Sph_Camera').generated_class())
o['cam'] = {k: cam.get_editor_property(k) for k in ('BE_InspShake', 'BE_ResShake', 'SB_K', 'SB_In', 'SB_Out', 'SB_Spr', 'HeadX')}
pw = u.get_default_object(u.load_asset('/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player').generated_class())
o['tb'] = {k: pw.get_editor_property(k) for k in ('TB_K', 'TB_A0', 'TB_A1', 'TB_V0', 'TB_V1')}
gs = [a for l, a in A.items() if l.startswith('GravityScatter_HISM_')]
o['gs'] = [len(gs), sum(c.get_instance_count() for a in gs for c in a.get_components_by_class(u.HierarchicalInstancedStaticMeshComponent))]
lk = A.get('EX_Pond_CalystoLake')
if lk:
    d = lk.get_components_by_class(u.DynamicMeshComponent)[0]
    o['lake'] = {'tri': d.get_dynamic_mesh().get_triangle_count(), 'mat': d.get_material(0).get_name() if d.get_material(0) else None, 'lc': str(d.get_editor_property('lighting_channels'))[-55:], 'coll': str(d.get_collision_enabled()), 'pcg_active': [c.get_editor_property('activated') for c in lk.get_components_by_class(u.PCGComponent)]}
op = A['EX_Pond_CalmSurface']; o['oldplane'] = {'visible': op.static_mesh_component.is_visible(), 'hidden_game': op.is_hidden_ed() if hasattr(op, 'is_hidden_ed') else None, 'coll': str(op.static_mesh_component.get_collision_enabled())}
o['sun'] = A['EX_PostRain_Sun'].light_component.intensity
print('VERIFY17', json.dumps(o, default=str))
