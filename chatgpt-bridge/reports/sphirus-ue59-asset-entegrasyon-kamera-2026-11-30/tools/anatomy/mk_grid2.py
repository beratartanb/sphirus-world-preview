# mk_grid2.py: derive lab_grid2.py from AssetIntake lab_grid.py with the geometry refit of 2026-12-01 (contacts from lab_sim.py, real ladder rungs).
s = open(r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\AssetIntake_20261130\lab_grid.py', encoding='utf-8').read()
a = s.index("GEO = {"); b = s.index("OUT = {}")
geo = """GEO = {   # zone: (start height above floor, boxes (name, x-from-zone, y-half-width, height-from-floor, depth)). Refit 2026-12-01 from lab_sim.py
          # (simulated hand / foot contacts of the continuous body path), not from root travel.
 'Grid_LedgeHang':  (262.0, [('Ledge', -250.0, 310.0, 262.0, 413.0)]),   # v2: face +163 (fingertips x 164), 262 high (toes were 2-4 cm in the floor at 228)            # face at +165: hang wrists at x 175, 37 cm under the top (lip below)
 'Grid_BracedHang': (132.0, [('From', -250.0, 360.0, 132.0, 288.0)]),   # v2: face +38 (toes), grip lip +38..+50 with its top 13 cm under the walk surface   # after the root-yaw fix she turns and hangs on the edge she stood on (wrists x 56, face +50)
 'Grid_WallClimb':  (0.0,   [('Wall', 50.0, 310.0, 443.0, 252.0)]),   # v2: fingertips x 45-46, driver knee x 46.5 (+5 skin)
 'Grid_Ladder':     (0.0,   [('Platform', 47.0, 150.0, 523.0, 255.0)]),
 'Grid_Pole':       (0.0,   []),
}
def ladder(zn, x, y0, top):
    # rails + rungs where the clip puts hands and feet: rung tops at 49.0 + 28.6 k (two rungs per climb loop), plane 42 cm in front of the capsule
    for sd in (-1, 1): box('%s_Rail%d' % (zn, sd), x + 40, y0 + sd * 28 - 2, Z0, 4, 4, top + 110)
    k = 0
    while 49.0 + 28.6 * k < top - 2:
        box('%s_Rung%02d' % (zn, k), x + 40, y0 - 28, Z0 + 49.0 + 28.6 * k - 3.5, 4, 56, 3.5); k += 1
"""
s = s[:a] + geo + s[b:]
old = "    if zn == 'Grid_Pole': box('Grid_Pole_Pole', X + 75, y0 - 10, Z0, 20, 20, 3 * 124 + 220, CYL)"
assert old in s
s = s.replace(old, "    if zn == 'Grid_Pole': box('Grid_Pole_Pole', X + 113.5, y0 - 3, Z0, 10, 10, 3 * 124 + 220, CYL)\n    if zn == 'Grid_Ladder': ladder(zn, X, y0, 523.0)\n    if zn == 'Grid_LedgeHang': box('Grid_LedgeHang_Lip', X + 163, y0 - 310, Z0 + H - 37.5, 9, 620, 6)\n    if zn == 'Grid_BracedHang': box('Grid_BracedHang_Lip', X + 38, y0 - 360, Z0 + H - 19, 12, 720, 6)")
open(r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Tools\Anatomy_20261201\lab_grid2.py', 'w', encoding='utf-8').write(s)
print('ok', len(s))
