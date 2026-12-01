# lab_trig.py (in the OPEN lab level): natural entry per zone (BP_Sph_TravZone.Trig). The Use key (LMB / pad X) still starts every zone.
# 1 = Jump (Space / pad A) while moving toward the zone: obstacles, vaults, windows, run-up moves.
# 2 = walk into it (forward input toward the surface for 0.2 s): ladders, walls, poles, narrow gaps, beams, crawl / duck.
# 3 = caught in the air (falling into the zone): falling ledge grabs.
# 0 = deliberate action only (Use): doors, flips, rolls, drops from an edge, paired help, scripted falls.
import unreal as u
EAS = u.get_editor_subsystem(u.EditorActorSubsystem)
cls = u.load_asset('/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone').generated_class()
J = ('Fence', 'Hurdle', 'LazyVault', 'HoodSlide', 'RollVault', 'GateVault', 'TicTac', 'Window_', 'WallClimb_FromRun', 'WallRun', 'GapJump', 'RoofLeap', 'BarSwing', 'ZipLine', 'DoubleTicTac',
     'SingleLegHops', 'FrogJump', 'Bound', 'BarelyMadeIt', 'Platform', 'StepUp', 'DiveRoll', 'Monkey', 'Kong', 'Speed', 'Dash', 'Thief', 'Reverse', 'Side', 'Cat')
M = ('Ladder_Up', 'Grid_Ladder', 'WallClimb', 'Grid_WallClimb', 'Pole', 'Grid_Pole', 'NarrowSpace', 'LedgeWalk', 'BalanceBeam', 'Crawl', 'DuckUnder', 'Squeeze', 'CliffClimb')
A = ('FallingLedgeGrab', 'HitWall', 'FreehangStruggle')
out = {0: [], 1: [], 2: [], 3: []}
RUNG = {}; SNAP = []
for a in EAS.get_all_level_actors():
    lb = a.get_actor_label()
    if '_Rung0' in lb: o, e = a.get_actor_bounds(False); RUNG[lb] = o.z + e.z
for a in EAS.get_all_level_actors():
    if a.get_class() != cls: continue
    zn = str(a.get_editor_property('ZoneName')); t = 0
    if any(zn.startswith(x) for x in A): t = 3
    elif zn in M or any(zn.startswith(x) for x in ('NarrowSpace', 'LedgeWalk', 'Crawl', 'DuckUnder')): t = 2
    elif zn == 'WallClimb_FromRun' or any(zn.startswith(x) for x in J): t = 1
    if zn in ('Window_Bust', 'Door_Kick', 'Ladder_SlideDown'): t = 0
    ck = 4 if t == 1 else 0
    if zn.startswith('Paired'): ck = 6
    elif 'Ladder' in zn or 'Pole' in zn: ck = 1
    elif zn in ('WallClimb', 'Grid_WallClimb', 'CliffClimb', 'WallClimb_FromRun'): ck = 2
    elif any(x in zn for x in ('Hang', 'Freehang', 'LedgeGrab', 'BarelyMadeIt', 'WallSlide', 'QuickDropBelow')): ck = 3
    elif t == 0 and any(x in zn for x in ('Flip', 'Roll', 'Cartwheel', 'handspring', 'Slide', 'Fall', 'Hole', 'JumpDown')): ck = 5
    a.set_editor_property('CamKind', ck)
    # finger grip while a hand is planted (pawn TZ_Grip): 1.0 = bar / rung, 0.7 = ledge / pole / chain-link, 0.6 = wall holds, 0 = clip fingers
    gr = 1.0 if any(x in zn for x in ('Ladder', 'BarSwing', 'ZipLine')) else (0.7 if any(x in zn for x in ('Pole', 'Hang', 'Freehang', 'LedgeGrab', 'BarelyMadeIt', 'Fence345', 'DoubleTicTac', 'QuickDropBelow', 'Paired_PullUp')) else (0.6 if any(x in zn for x in ('WallClimb', 'CliffClimb')) else 0.0))
    a.set_editor_property('Grip', gr)
    # contact layer v2 (m_p08): toes to the wall on flat climb walls; rung lattice for the hand snap (from the zone's own rung props)
    a.set_editor_property('FootWall', 1.0 if any(x in zn for x in ('WallClimb', 'CliffClimb')) else 0.0)
    r0 = RUNG.get(zn + '_Rung00'); r1 = RUNG.get(zn + '_Rung01')
    a.set_editor_property('SnapP', (r1 - r0) if (r0 is not None and r1 is not None) else 0.0); a.set_editor_property('SnapZ', (r0 - a.get_actor_location().z) if r0 is not None else 0.0)
    if r0 is not None: SNAP.append((zn, round(r0 - a.get_actor_location().z, 1), round(r1 - r0, 1)))
    a.set_editor_property('Trig', t); a.set_editor_property('NatR', 90.0 if t == 1 else 75.0); out[t].append(zn)
TRIG = (SNAP, {k: len(v) for k, v in out.items()})
