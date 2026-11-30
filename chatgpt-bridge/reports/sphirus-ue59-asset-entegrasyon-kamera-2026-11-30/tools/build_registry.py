# build_registry.py (2026-11-30): seeds Docs/AssetRegistry/registry.json = curated records for the products that own capabilities
# + an automatic "folder" record for every other top-level Content folder and every plugin found by the inventory scan
# (Docs/AssetRegistry/research/inventory_scan_20261130.json). Re-running keeps curated records from CURATED below; edit the JSON
# afterwards only through this script or by hand with a CHANGELOG line. Engine python, no editor needed.
import json, os, datetime
P = r'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59'
R = P + r'\Docs\AssetRegistry'
inv = json.load(open(R + r'\research\inventory_scan_20261130.json', encoding='utf-8'))
TODAY = '2026-11-30'

def rec(id, name, kind, paths, status, caps, use_for, vendor='', version='', compat='', source=None, owner_of=(), deps=(), relations='',
        issues=(), perf='', lic=None, alts=(), method='', ver_state='NOT_TESTED', ver_ev='', decisions=()):
    return {'id': id, 'name': name, 'vendor': vendor, 'kind': kind, 'version': version, 'ue_compat': compat,
            'source': source or {'location': None, 'deleted': None}, 'project_paths': list(paths), 'owned_copies': [],
            'status': status, 'capabilities': list(caps), 'use_for': list(use_for), 'owner_of': list(owner_of), 'dependencies': list(deps),
            'relations': relations, 'known_issues': list(issues), 'performance': perf,
            'licence': lic or {'type': 'Fab Standard License (verify per listing)', 'noai': None, 'notes': 'NoAI flag not yet checked per listing'},
            'alternatives': list(alts), 'integration_method': method,
            'verification': {'state': ver_state, 'date': TODAY, 'evidence': ver_ev}, 'accepted_by_user': False,
            'decisions': [dict(date=d[0], decision=d[1], reason=d[2]) for d in decisions]}

OD = r'C:\Users\berat\OneDrive\Documents\Unreal Projects'
CURATED = [
 rec('ultimate-traversal', 'Ultimate Traversal Animations (v1.3 / 2.0 / 2.1 / 2.2 content)', 'anim-pack', ['/Game/UltimateTraversals'], 'available',
     ['ledge hang/shimmy/corners', 'free wall climb 4-limb', 'cliff leaps + grip slip / fail / recover', 'ledge walk (narrow ledge)', 'narrow side-step',
      'balance beam', 'fence 91/130/345 cm', 'platform gap jump', 'ladder', 'pole', 'slope slide', 'duck under', 'step-up 100 cm', 'tic-tac wall',
      'crawl + sneak 8-way (2.2)', 'paired help-up (2.1)', 'window/gate/door', 'locomotion 8-way'],
     ['traversal/climb animation source', 'stealth sneak gait source'], compat='UE5 Manny skeleton, saved 5.8, copied 2026-11-30',
     source={'location': OD + r'\ActionAdventureMovementS\Content\UltimateTraversals (5.8 project, kept)', 'deleted': None},
     deps=['own SK_Mannequin copy', 'RTG_UE5_to_UEFN for the driver'], relations='candidate content for BP_HybridA_Player traversal blocks',
     issues=['many InPlace duplicates', 'arcade clips (flips, wall run, cartwheels) must stay out of active selection'],
     alts=['parkour-anim-set-v2', 'unarmed-locomotion-v02'], method='Tools/AssetIntake_20261130/rt_pack.py -> /Game/Sphirus/Player/Anim/Traversal',
     decisions=[(TODAY, 'classified per move', 'Docs/AssetRegistry/packs/traversal-capability-inventory.md')]),
 rec('parkour-anim-set-v2', 'Parkour Animation Set Vol 2 (PAS2)', 'anim-pack', ['/Game/ParkourAnimationSet_Vol2'], 'available',
     ['braced/free hang incl. STRUGGLE mantles', 'barely-made-it catch', 'hit wall midair -> hang', 'running/standing drops 1-3 m', 'midair fall states',
      'face-down fall + get up', 'double tic-tac wall-to-wall + ledge grab', 'wall slide', 'window vault/jump-through incl. fails', 'running slide'],
     ['effortful climb / mantle', 'drop landings by height', 'wall-to-wall', 'failure reactions'], compat='UE5 Manny skeleton, copied 2026-11-30',
     source={'location': OD + r'\ActionAdventureMovementS\Content\ParkourAnimationSet_Vol2 (5.8 project, kept)', 'deleted': None},
     deps=['RTG_UE5_to_UEFN'], alts=['ultimate-traversal', 'unarmed-locomotion-v02'], method='rt_pack.py -> /Game/Sphirus/Player/Anim/Parkour'),
 rec('girl-walk-run', 'Girl Walk & Run Anims (IG_GirlWalks)', 'anim-pack', ['/Game/IG_GirlWalks'], 'available',
     ['female walk variants (bouncy, broll x2, bstep, cool, moon, skip, strut x4)', 'fear walk', 'stealth walk', 'run x3', 'sprint'],
     ['locomotion style states (fear, stealth)', 'female walk/run reference'], compat='UE5 Manny/Quinn skeleton, saved 5.8',
     source={'location': OD + r'\GirlWalkRunAnims', 'deleted': None}, deps=['RTG_UE5_to_UEFN'],
     issues=['strong hip sway in walks (to be reduced on project copies only)', 'strut/moon/skip/bouncy = stylised, not for this character'],
     alts=['core-motion', 'gasp', 'unarmed-locomotion-v02'], method='rt_pack.py -> /Game/Sphirus/Player/Anim/GirlWalk; sway: anim_sway.py'),
 rec('electric-dreams', 'Electric Dreams Environment (Epic sample)', 'env-pack',
     ['/Game/Megascans', '/Game/SmartAssets', '/Game/Custom', '/Game/Asmbly', '/Game/PCG', '/Game/Meshes', '/Game/MSPresets', '/Game/Substrate',
      '/Game/FX', '/Game/Effects', '/Game/Landscape', '/Game/Textures', '/Game/PhysicalMaterials', '/Game/Levels/PCG', '/Game/Audio (ED files)',
      '/Game/Input (ED files)', '/Game/Blueprints (ED files)'], 'available',
     ['Megascans forest plants/rocks (hornbeam, elderberry, ferns...)', 'PCG assemblies (cliffs, embankments, ditches, shrubs)', 'PCG breakdown levels',
      'Soundscape ambience + MetaSounds', 'mist cards, puddle water, lens flares', 'Substrate material functions'],
     ['forest/cliff dressing reference and source', 'PCG assembly method', 'ambient audio source'], compat='saved 5.8; C++ sample module NOT migrated',
     source={'location': OD + r'\ElectricDreamsEnv; also Launcher VaultCache ElectricDreamsSample_5.8', 'deleted': None},
     deps=['PCG (engine default-on 5.9)', 'Soundscape/AudioModulation/AudioGameplay(Volume) enabled 2026-11-30', 'Virtual Textures off in Sphirus (VT textures fall back)'],
     issues=['lands in shared root folders (provenance list research/provenance_electric_dreams.txt)', 'drone/camera BPs + ElectricDreams_Env map not migrated (need SP_Camera/HoverDrone C++)',
             'jungle-leaning species: check biome fit before use'], perf='Nanite Megascans, large textures: measure before placing',
     lic={'type': 'Epic sample content (Fab, free)', 'noai': None, 'notes': 'Epic Content License; re-downloadable'},
     alts=['pine-forest-pcg', 'gravity-scatter', 'oak-forest'], method='file copy of /Game paths (same mount) 2026-11-30',
     decisions=[(TODAY, 'demo main map + drone camera not imported', 'needs ED C++ plugins; the user asked not to copy demo maps into the world')]),
 rec('pine-forest-pcg', 'Pine Forest - PCG Biome (EasyBiomes)', 'env-pack', ['/Game/EasyBiomes'], 'partial',
     ['BP_Biome_Pine PCG biome', 'pine meshes (Nanite, SM_Pine_01 444 MB)', 'debris/ground cover', 'demo + lighting maps'],
     ['forest scatter source'], source={'location': OD + r'\PineForestPCGBiome', 'deleted': None},
     issues=['auto trees gave thin bare stems on this map (2026-11-06)', 'PCG output lands in PCGPartitionActor actors'],
     alts=['electric-dreams', 'gravity-scatter'], method='Migrate 2026-11-05 + 174 soft refs copied + 6 demo maps copied 2026-11-30'),
 rec('smart-terrain', 'Smart Terrain', 'tool', ['/Game/SmartTerrain', 'sphirus_UE59/SmartTerrain (standalone project copy, not mounted)'], 'available',
     ['auto landscape material (ground/cliff/shoreline/snow layers)', 'water planes (simple/advanced)', 'HDRI sky, clouds', 'paint-layer level'],
     ['terrain material / layer reference'], source={'location': OD + r'\ActionAdventureMovementS\SmartTerrain', 'deleted': None},
     issues=['Sphirus landscape uses one layer + habitat texture; SmartTerrain auto material not adopted'], alts=['landscape-patch']),
 rec('black-eye', 'Black Eye Cameras V2', 'plugin', ['Plugins/Marketplace/Black_Eye'], 'partial',
     ['camera manager with priority stack + tag blend lists', 'orbit camera + collider', 'composition / dead zone / dynamic zoom', 'property modifiers',
      'velocity look-ahead', 'Save in Play tool', 'Perlin handheld shakes'],
     ['camera state blending, cinematic/interaction shots'], vendor='Black Eye Technologies', version='2.0.7 (local 5.9 build)',
     owner_of=[], relations='AC_Sph_Camera owns the transform; Black Eye shake assets used by it',
     issues=['BlackEyeCameraManager skips ApplyCameraModifiers (engine shakes/modifiers stop)', 'writes control rotation every frame by default',
             'Follow/LookAt components only on BE camera actors', 'orbit look input not DeltaTime scaled'],
     method='see research/black_eye_v2_capabilities.md', ver_state='PARTIAL', ver_ev='source audit 2026-11-30; runtime use = shakes only (round 17)'),
 rec('envirosense', 'EnviroSense (Dankest Things)', 'anim-pack', ['/Game/DankestThings_EnviroSense'], 'partial',
     ['hand sensing controller', 'ABP_DT_HandIK_L/R', 'relaxed/grip hand poses'], ['hand-to-surface contact'],
     issues=['not integrated on the MetaHuman pawn', 'CoPilot anim-graph writes crash the editor'], ver_state='PARTIAL',
     ver_ev='demo map PIE 30 s no crash (2026-11-30 round 24)', relations='body ABP already uses its relaxed/grip poses'),
 rec('story-framework', 'Story Framework 5.2', 'framework', ['/Game/StoryFramework', '/Game/GraceRanger/SF'], 'integrated',
     ['interaction manager + prompts', 'dialogue', 'save game (SFSaveSlot)', 'menus'], ['story, interaction, save'],
     owner_of=['interaction targeting', 'save slot SFSaveSlot'], ver_state='PARTIAL', ver_ev='used by stations/doors since 2026-11-05'),
 rec('storyteller', 'Storyteller (name from user brief)', 'framework', [], 'unknown', [], [],
     issues=['NOT FOUND on disk (Content, plugins, engines, vault cache) 2026-11-30; may be Story Framework or an owned-but-not-downloaded Fab item'],
     ver_state='NOT_TESTED', ver_ev='research/inventory_scan_20261130.md'),
 rec('gravity-scatter', 'Gravity Scatter Tool', 'plugin', ['Plugins/Marketplace/GravityScatterTool'], 'integrated', ['physics-dropped scatter'],
     ['ground detail, debris'], vendor='Gatyh Interactive', version='1.1.0',
     issues=['physics steps only in its editor mode (Slate switch)', 'keep auto collision OFF'], ver_state='PASS', ver_ev='round 17 39 HISM/115 inst'),
 rec('pbl-database', 'PBL Database', 'plugin', ['Plugins/Marketplace/PBL_Database'], 'integrated', ['physical light units / presets'],
     ['physically based lighting'], vendor='Arthur Tasquin', version='1.1'),
 rec('true-lens', 'True Lens', 'tool', ['/Game/TrueLens'], 'partial', ['lens/camera post'], ['lens look'], vendor='Scott Jardine',
     issues=['BP_TrueLens tick writes t.MaxFPS 24 (disabled by BP_GR_DayBoot)']),
 rec('core-motion', 'Core Motion (MC_* packs) female V1/V2 + village life + fix build', 'anim-pack',
     ['/Game/MC_Core_Motion', '/Game/MC_FixBuild_Pack', '/Game/MC_Sample', '/Game/MC_VillageLife', '/Game/CoreMotion_Retargeted'], 'partial',
     ['female locomotion V1/V2 (starts, stops, pivots, turns)', 'idle breaks', 'village life actions'], ['per-family locomotion candidates, idles, actions'],
     issues=['whole-locomotion use REJECTED by user 2026-11-11 (stiff, less counter-rotation/bob)'],
     decisions=[('2026-11-11', 'CM as full locomotion rejected', 'user play review: stiff, plank-like, no reaction')]),
 rec('gasp', 'Game Animation Sample (GASP) + Relaxed set', 'framework', ['/Game/Blueprints', '/Game/Characters/UEFN_Mannequin', '/Game/Sphirus/Player/GASP'],
     'integrated', ['motion matching locomotion', 'traversal (mantle/vault)', 'choosers'], ['player locomotion base'],
     owner_of=['driver locomotion (MM)'], ver_state='PARTIAL'),
 rec('unarmed-locomotion-v02', 'Unarmed Locomotion Pack V02 (MandB)', 'anim-pack', ['/Game/LocomotionPackV02', '/Game/Sphirus/Player/Anim/Unarmed'], 'integrated',
     ['hang/shimmy/push-up climb', 'falls', 'crawl', 'ladder', 'swim', 'jog/sprint/walk', 'turn in place'], ['hang + climb in production'],
     issues=['added walk loop not selected by MM (round 26 revert)']),
 rec('aams', 'AAMS (Advanced Action Movement System)', 'framework', ['/Game/AAMS'], 'partial', ['pawn lineage, RTG_UE5_to_UEFN'], ['retarget assets']),
 rec('calysto', 'Calysto water/world', 'env-pack', ['/Game/Calysto'], 'integrated', ['lake spline, M_Lake'], ['pond water'], owner_of=['pond surface']),
 rec('ultra-dynamic-sky', 'Ultra Dynamic Sky', 'env-pack', ['/Game/UltraDynamicSky'], 'available', ['sky/weather'], ['sky, weather']),
 rec('oak-forest', 'Procedural oak forest (OakForestEnv)', 'env-pack', ['/Game/OakForestEnv'], 'available', ['oak trees, procedural foliage'], ['forest'],
     issues=['product name inferred from folder; verify on Fab']),
 rec('brushify', 'Brushify', 'env-pack', [], 'not-found', [], [], issues=['NOT FOUND on disk 2026-11-30']),
 rec('epic-unreal-mcp', 'Epic Unreal MCP (ModelContextProtocol + AllToolsets)', 'tool', ['http://127.0.0.1:8000/mcp'], 'integrated',
     ['toolsets: Python, Blueprint DSL, PCG, Sequencer, SceneCapture, Fab, Slate'], ['editor automation'], ver_state='PASS', ver_ev='session 2026-11-30'),
 rec('ue-copilot', 'Ultimate Engine CoPilot (BpGeneratorUltimate)', 'tool', ['http://127.0.0.1:30000/mcp'], 'integrated', ['55 tool categories'],
     ['editor reads'], issues=['writes (anim graph, spawn_actor) crash the 5.9 editor (MassEntity assert)']),
 rec('nwiro-kit', 'Nwiro Integration Kit', 'tool', ['http://127.0.0.1:5353/mcp'], 'integrated', ['209 tools'], ['editor reads'],
     issues=['create_widget_blueprint crashed (5.8)']),
]

cur_paths = set()
for r in CURATED:
    for p in r['project_paths']: cur_paths.add(p.split(' ')[0].rstrip('/'))
records = list(CURATED)
for f in inv['content_folders']:
    gp = '/Game/' + f['folder']
    if gp in cur_paths: continue
    records.append(rec('folder-' + f['folder'].lower(), f['folder'], 'folder', [gp], 'present',
                       [], [], relations=str(f.get('product_guess') or ''), perf='%.2f GB, %d files' % (f.get('size_gb') or 0, f.get('file_count') or 0),
                       ver_state='NOT_TESTED', ver_ev='inventory_scan_20261130 (disk); kinds %s' % json.dumps(f.get('kinds', {}))))
out = {'schema': 'sphirus-asset-registry/1', 'updated': TODAY, 'records': records}
json.dump(out, open(R + r'\registry.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('records', len(records), 'curated', len(CURATED))
