# light_probe.py (read-only): round 17 PBL phase - PBL Database tables + current lighting / exposure owners of L_GR_SphirusHouse.
import unreal as u, json
out = {'pbl': {}, 'lights': [], 'ppv': [], 'sky': [], 'fog': [], 'controllers': []}
for dt_path in ('/PBL_Database/Dependencies/Datatable/DT_PhysData', '/PBL_Database/Dependencies/Datatable/DT_CameraSettings', '/PBL_Database/Dependencies/Datatable/DT_FactorsOfVariation'):
    dt = u.load_asset(dt_path)
    try:
        csv = u.DataTableFunctionLibrary.export_data_table_to_csv_string(dt) if hasattr(u.DataTableFunctionLibrary, 'export_data_table_to_csv_string') else dt.export_to_csv_string() if hasattr(dt, 'export_to_csv_string') else None
    except Exception as e:
        csv = 'ERR ' + repr(e)
    if csv is None:
        rows = [str(n) for n in u.DataTableFunctionLibrary.get_data_table_row_names(dt)]
        csv = 'ROWS ' + ', '.join(rows)
    out['pbl'][dt_path.split('/')[-1]] = csv[:20000]
w = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
def g(o, n):
    try: v = o.get_editor_property(n); return v if isinstance(v, (int, float, bool, str)) else str(v)
    except Exception: return None
for a in u.GameplayStatics.get_all_actors_of_class(w, u.Actor):
    cls = a.get_class().get_name(); lab = a.get_actor_label(); l = a.get_actor_location()
    for c in a.get_components_by_class(u.LightComponent):
        out['lights'].append({'actor': lab, 'class': c.get_class().get_name(), 'loc': [round(l.x), round(l.y), round(l.z)], 'intensity': g(c, 'intensity'),
                              'units': g(c, 'intensity_units'), 'temp': g(c, 'temperature'), 'use_temp': g(c, 'use_temperature'), 'color': g(c, 'light_color'),
                              'shadows': g(c, 'cast_shadows'), 'visible': c.is_visible(), 'atten': g(c, 'attenuation_radius'), 'mobility': g(c, 'mobility')})
    for c in a.get_components_by_class(u.SkyLightComponent):
        out['sky'].append({'actor': lab, 'intensity': g(c, 'intensity'), 'real_time': g(c, 'real_time_capture'), 'source': g(c, 'source_type'), 'lower_black': g(c, 'lower_hemisphere_is_black')})
    for c in a.get_components_by_class(u.ExponentialHeightFogComponent):
        out['fog'].append({'actor': lab, 'density': g(c, 'fog_density'), 'falloff': g(c, 'fog_height_falloff'), 'volumetric': g(c, 'volumetric_fog'), 'scatter': g(c, 'volumetric_fog_scattering_distribution'), 'extinction': g(c, 'volumetric_fog_extinction_scale'), 'start': g(c, 'start_distance')})
    if isinstance(a, u.PostProcessVolume):
        s = a.get_editor_property('settings')
        def ps(n):
            try: return g(s, n)
            except Exception: return None
        out['ppv'].append({'actor': lab, 'loc': [round(l.x), round(l.y), round(l.z)], 'unbound': a.get_editor_property('unbound'), 'priority': a.get_editor_property('priority'), 'blend_weight': a.get_editor_property('blend_weight'), 'enabled': a.get_editor_property('enabled'),
                           'ae_method_ov': ps('override_auto_exposure_method'), 'ae_method': ps('auto_exposure_method'), 'ae_min_ov': ps('override_auto_exposure_min_brightness'), 'ae_min': ps('auto_exposure_min_brightness'), 'ae_max': ps('auto_exposure_max_brightness'),
                           'ae_bias_ov': ps('override_auto_exposure_bias'), 'ae_bias': ps('auto_exposure_bias'), 'bloom': ps('bloom_intensity'), 'bloom_ov': ps('override_bloom_intensity'), 'vign': ps('vignette_intensity'),
                           'wb_temp': ps('white_temp'), 'sat': str(ps('color_saturation'))[:60], 'lumen_gi': ps('dynamic_global_illumination_method')})
    if any(k in cls.lower() for k in ('atmos', 'sky', 'weather', 'daycycle', 'time')) and 'Light' not in cls:
        out['controllers'].append({'actor': lab, 'class': cls})
open(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()) + 'UE59Work/r17/light_probe.json', 'w', encoding='utf8').write(json.dumps(out, indent=1, default=str))
print('LIGHTPROBE', len(out['lights']), 'lights', len(out['ppv']), 'ppv', out['controllers'][:6])
