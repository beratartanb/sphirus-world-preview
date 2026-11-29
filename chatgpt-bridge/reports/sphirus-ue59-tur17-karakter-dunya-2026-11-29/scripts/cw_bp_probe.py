import unreal as u
for p in ('/Game/Calysto/World/Blueprint/Utility/BP_LakeSpline', '/Game/Calysto/Shared/Blueprint/BP_CalystoWaterAudio', '/Game/Calysto/World/Blueprint/Editor/PropertySet/BP_LakeProperty'):
    b = u.load_asset(p); gc = b.generated_class(); print('CWB', p, gc.get_super_class().get_name() if hasattr(gc,'get_super_class') else '')
    scs = u.get_engine_subsystem(u.SubobjectDataSubsystem); SD = u.SubobjectDataBlueprintFunctionLibrary
    try:
        for h in scs.k2_gather_subobject_data_for_blueprint(b):
            o = SD.get_object(SD.get_data(h)); print('CWB   comp', o.get_class().get_name() if o else None, o.get_name() if o else None)
    except Exception as e: print('CWB  err', e)
    cdo = u.get_default_object(gc)
    print('CWB   props', [n for n in dir(cdo) if not n.startswith('_') and n[0].isupper()][:60])
    print('CWB   deps', u.EditorAssetLibrary.find_package_referencers_for_asset(p, False)[:8])
