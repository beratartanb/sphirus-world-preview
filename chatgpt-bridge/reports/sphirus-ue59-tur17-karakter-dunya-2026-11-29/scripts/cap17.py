# cap17.py <prefix>: fixed world review set for round 17 (same cameras before/after). Editor viewport camera via Epic MCP
# EditorAppToolset.SetCameraTransform, image via Nwiro Integration Kit take_screenshot (PNG in Saved/NwiroScreenshots/<prefix>_<view>.png).
# Views: the 12 automatic Bridge-export cameras (run 2026-11-29_025650) + 3 interior points on the existing GOTO house route.
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ClaudeUnreal_20261105')); import umcp; umcp.init()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import mcpc
pre = sys.argv[1]
V = [('01_overview', (7406, -5405, 9952), (-42.0, 135.0)), ('02_env_a', (3036, -1185, 508), (0.0, 135.0)), ('03_env_b', (-559, 2410, 122), (0.0, -45.0)),
     ('04_env_c', (3036, 2410, 253), (0.0, -135.0)), ('05_top', (191, 1810, 27779), (-90.0, 0.0)), ('06_house_ext', (-559, -1185, 417), (3.8, 45.0)),
     ('07_house_to_env', (535, 2267, 148), (-2.8, 113.1)), ('08_water_to_house', (-650, 5050, -75), (7.8, -66.9)), ('09_house_to_forest', (852, 2368, 144), (0.0, 102.4)),
     ('10_forest_to_house', (-349, 7816, 131), (3.5, -77.6)), ('11_forest_edge', (-349, 7816, 131), (0.0, 102.4)),
     ('12_int_hall', (845, 1100, 300), (-5.0, -90.0)), ('13_int_stairhall', (800, 700, 300), (-5.0, -150.0)), ('14_int_workshop', (600, 380, 300), (-8.0, -120.0)),
     ('g1_shore', (-300, 2480, 230), (-16.0, 80.0)), ('g2_path', (1700, 250, 380), (-20.0, 80.0)), ('g3_backyard', (1600, -300, 380), (-22.0, -70.0)),
     ('g4_steps', (760, 60, 290), (-24.0, -55.0)), ('g5_woodpile', (1250, 1257, 330), (-26.0, 0.0)), ('g6_woodpile2', (2060, -765, 420), (-26.0, 0.0))]
only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
sid = mcpc.session('nwiro'); out = []
for n, loc, rot in V:
    if only and n not in only: continue
    r = umcp.tool('call_tool', {'toolset_name': 'EditorToolset.EditorAppToolset', 'tool_name': 'SetCameraTransform',
                                'arguments': {'translation': {'x': loc[0], 'y': loc[1], 'z': loc[2]}, 'rotation': {'pitch': rot[0], 'yaw': rot[1], 'roll': 0.0}}})
    if isinstance(r, dict) and r.get('isError'): out.append((n, 'CAMERR ' + str(r)[:200])); continue
    time.sleep(2.5)
    s = mcpc.tool('nwiro', 'take_screenshot', {'filename': '%s_%s' % (pre, n)}, sid)
    txt = s.get('result', {}).get('content', [{}])[0].get('text', '') if isinstance(s, dict) else ''
    out.append((n, 'ok' if '"success": true' in txt or '"success":true' in txt else (str(r)[:200] + ' | ' + txt[:200])))
print('CAP17', pre, out)
