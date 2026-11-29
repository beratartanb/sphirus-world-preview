import unreal as u
for n in ('GeometryScript_MeshSelection', 'GeometryScript_MeshSelectionFunctions', 'GeometryScriptLibrary_MeshSelectionFunctions', 'GeometryScript_MeshEdits', 'GeometryScript_MeshBasicEdits', 'GeometryScriptLibrary_MeshBasicEditFunctions', 'GeometryScript_MeshQueries'):
    o = getattr(u, n, None); print('GSN', n, bool(o), [m for m in dir(o) if any(k in m for k in ('normal', 'delete', 'invert', 'select'))][:20] if o else '')
