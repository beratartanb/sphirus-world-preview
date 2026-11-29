import unreal as u
b = u.load_asset('/Game/Calysto/World/Blueprint/Utility/BP_LakeSpline'); cdo = u.get_default_object(b.generated_class())
for n in ('WaterMeshScale', 'WaterOffset', 'Water Material', 'Lake Audio Cue', 'Lake Audio Max Distance', 'Detail', 'DetailCenter', 'Vegetation', 'VegetationCenter', 'AttachedDetails', 'MassiveWorld'):
    try: v = cdo.get_editor_property(n); print('CDO', n, (v.get_path_name() if hasattr(v, 'get_path_name') else v))
    except Exception as e: print('CDO', n, 'ERR', str(e)[:100])
for c in cdo.get_components_by_class(u.ActorComponent): print('CDOC', c.get_name(), c.get_class().get_name())
p = [c for c in cdo.get_components_by_class(u.PCGComponent)]
if p:
    g = p[0].get_editor_property('graph_instance'); print('CDOPCG graph', g.get_editor_property('graph').get_path_name() if g and g.get_editor_property('graph') else None, 'trigger', p[0].get_editor_property('generation_trigger'), 'activated', p[0].get_editor_property('activated'))
a = [c for c in cdo.get_components_by_class(u.AudioComponent)]
if a: print('CDOAUD', a[0].get_editor_property('sound'), a[0].get_editor_property('auto_activate'))
