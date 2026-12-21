"""Builds the wiki's Reference-*.md pages from R3D Core's scripts.

Run from anywhere:  python make_reference.py <path to R3D_CORE> <path to this wiki> [branch, default main]
It reads every class in scripts/Game, its //! comments and its [Attribute(...)] settings, and writes one page per
area (see PAGES). Hand-written guides are not touched. Re-run it after changing Core's components so the reference
keeps matching the code.
"""
import os
import re
import sys

core, wiki = sys.argv[1], sys.argv[2]
BRANCH = sys.argv[3] if len(sys.argv) > 3 else 'main'  # branch the code links point at
REPO = f'https://github.com/ProjectRedlineMods/R3D_CORE/blob/{BRANCH}/'

# page -> (title, intro, list of (class-name regex)), first match wins
PAGES = [
    ('Reference-Flight-Model', 'Flight model (ADM)',
     'The aerodynamics: wings, control surfaces, engines, landing gear, the controller and pilot input, and the '
     'multiplayer movement sync. Every R3D aircraft has these. See [[Aircraft Setup|Aircraft-Setup]] for how they fit together.',
     [r'^ADM_(?!Missile)', r'^NwkPlaneMovement', r'^R3D_NwkPlaneMovement', r'^R3D_AircraftFrame', r'^R3D_AircraftOverstress',
      r'^R3D_Physics', r'^R3D_Math']),
    ('Reference-Aircraft-Systems', 'Aircraft systems',
     'Optional components that add to the flight model: autopilot, weight, ditching, touchdown effects, '
     'propeller blur, cockpit control animation, engine effects and exhaust heat haze, light interlocks, the weight '
     'counter panel and store weights, ejection seats, windshield rain and wipers, and preloading.',
     [r'^R3D_Autopilot', r'^R3D_AircraftMass', r'^R3D_AircraftDitching', r'^R3D_Touchdown', r'^R3D_PropBlur',
      r'^R3D_CockpitControl', r'^R3D_EffectParticleAircraftEngine', r'^R3D_LightInterlock',
      r'^R3D_ExhaustHeat', r'^R3D_HeatHaze', r'^R3D_WeightCounter', r'^R3D_TakeoffWeightLimit', r'^R3D_StoreWeight',
      r'^R3D_Eject', r'^R3D_CanopyLaunch', r'^R3D_Rain', r'^R3D_Windshield', r'^R3D_WiperMode', r'^R3D_Preload',
      r'^R3D_SrvOptions', r'^R3D_AircraftPresentation']),
    ('Reference-Air-Operations', 'Air operations',
     'AI-flown air missions built in the World Editor (waypoints and actions such as take-off, orbit, paradrop, '
     'attack and landing), airfield and runway data for AI taxi, the VF-17 panel air drop requests and the '
     'resupply flights. See [[Air Missions, Air Drops and Resupply|Guide-Air-Operations]].',
     [r'^R3D_AirAction', r'^R3D_AirWaypoint', r'^R3D_AirMission', r'^R3D_ScenarioFrameworkActionStartAirMission',
      r'^R3D_AirDrop', r'^R3D_RequestAirDrop', r'^R3D_VF17', r'^R3D_LayOutVF17', r'^R3D_AirResupply',
      r'^R3D_Airfield', r'^R3D_AircraftLandingProfile', r'^R3D_CargoOffload', r'^R3D_GunSolution',
      r'^R3D_GunImpactTracker', r'^R3D_NoBoarding']),
    ('Reference-Cockpit-Displays', 'Cockpit displays',
     'Multi-function displays (MFD), head-up displays (HUD), the terrain warning system and the flight data they '
     'show. See [[Tutorial: Cockpit Displays|Tutorial-Cockpit-Displays]].',
     [r'^R3D_MFD', r'^R3D_HUD', r'^R3D_AircraftFlightData', r'^R3D_FlightText', r'^R3D_TerrainAwareness',
      r'^R3D_SignalToggleAction']),
    ('Reference-Paratroops-and-Cargo', 'Paratroops, parachutes and cargo',
     'Paratroop doors and jump lights, the loadmaster, parachutes, cargo loading and airdrop, and the cargo ramp. '
     'See [[Tutorial: Paratroops and Airdrop|Tutorial-Paratroops-and-Airdrop]].',
     [r'^R3D_Paratroop', r'^R3D_Parachute', r'^R3D_JumpLight', r'^R3D_JumpMode', r'^R3D_AirdropCargo', r'^ZEL_', r'^R3D_CutAway',
      r'^R3D_LoadableCargo', r'^R3D_LoadAircraftCargo', r'^R3D_AircraftCargo', r'^R3D_RampState', r'^R3D_ToggleAircraftRamp']),
    ('Reference-Vehicle-Parts-and-Actions', 'Vehicle parts and actions',
     'Seats, portals, colliders and the cockpit actions (engines, APU, power, gear, autostart).',
     [r'^R3D_FoldingSeat', r'^R3D_FoldSeat', r'^R3D_StandUp', r'^R3D_SignalPortal', r'^R3D_PortalSignal',
      r'^R3D_PoseCollider', r'^R3D_Toggle', r'^R3D_AircraftAutostart', r'^R3D_VehiclePartBase', r'^R3D_Wheel',
      r'^R3D_Buoyancy', r'^R3D_DynamicMass', r'^R3D_VehicleSimulation']),
    ('Reference-Weapons-and-Sensors', 'Weapons and sensors',
     '**Work in progress.** Rocket and missile flight, guidance, stores release, radar and thermal sensors. Some of '
     'these are prototypes (see the notes per class); check them before building on them.',
     [r'^R3D_Missile', r'^R3D_NEWMissile', r'^ADM_MissileAerodynamic', r'^R3D_RocketMove', r'^R3D_StoresFire',
      r'^R3D_Radar', r'^R3D_Thermal', r'^R3D_WeaponRecoil', r'^R3D_LoopedGunSound', r'^R3D_SetExplosionLive',
      r'^R3D_RackSlotSync', r'^R3D_MagazineWell', r'^R3D_EjectorInterface', r'^R3D_Guidance', r'^R3D_GuidedMissile',
      r'^R3D_LaserDesignator', r'^R3D_TVSeeker', r'^R3D_SeekerScreen']),
]

# Descriptions for settings whose [Attribute] in Core has none yet. Better: add the desc to the code, then drop the
# line here (a desc in the code wins over this table).
FALLBACK = {
    'ADM_EngineComponent.m_EngIndex': 'Engine number, unique on the aircraft. Starts at 1: the signals are named after it (IntakeRotation1, PropPitch1)',
    'ADM_EngineComponent.m_vThrustInfo': 'Where the thrust acts and which way (point and direction in model space): the propeller hub or the nozzle',
    'ADM_EngineComponent.m_fMaxThrust': 'Thrust at full throttle, newtons',
    'ADM_EngineComponent.m_fMinThrottle': 'Lowest throttle setting the engine runs at (0..1 of full thrust)',
    'ADM_EngineComponent.m_fMaxThrottle': 'Highest throttle setting (1..2; above 1 is extra power such as afterburner or emergency)',
    'ADM_EngineComponent.m_sHitzone': 'Hit zone of this engine (e.g. Engine_01): once its damage reaches Fail Damage the engine stops, and will not restart until repaired below that damage',
    'ADM_EngineComponent.m_fMinRPM': 'Engine RPM at idle (sound and animation)',
    'ADM_EngineComponent.m_fMaxRPM': 'Engine RPM at full power (sound and animation)',
    'ADM_EngineComponent.m_fSpinUpTime': 'Seconds from stopped to idle on start-up (0: instant)',
    'ADM_EngineComponent.m_fSpinDownTime': 'Seconds from idle to stopped on shut-down (0: instant)',
    'ADM_EngineComponent.m_fThrottleResponseTime': 'Seconds for power to follow a full throttle movement (0: instant). Thrust, RPM and prop pitch all follow this one spooled power',
    'ADM_EngineComponent.m_fMaxRotationPerFrame': 'Largest visual rotation of the fan or propeller per frame, degrees (stops a spinning prop looking like it turns backwards; 0: no limit)',
    'ADM_EngineComponent.m_fFeatherPitch': 'Propeller blade angle when the engine is stopped (feathered), degrees',
    'ADM_EngineComponent.m_fIdlePitch': 'Blade angle at flight idle, degrees',
    'ADM_EngineComponent.m_fMaxPitch': 'Blade angle at full power, degrees',
    'ADM_EngineComponent.m_fPitchRate': 'How fast the blades change angle, degrees per second',
    'ADM_EngineComponent.m_fReverseThrust': 'Reverse thrust at full reverse, as a share of maximum thrust (0: no reverse)',
    'ADM_EngineComponent.m_fGroundIdleInput': 'Throttle position of ground idle, between 0 (flight idle) and -1 (full reverse)',
    'ADM_EngineComponent.m_fReversePitch': 'Blade angle at full reverse, degrees (negative)',
    'ADM_EngineComponent.m_fFailDamage': 'Hit zone damage (0..1) at which the engine fails',
    'ADM_EngineComponent.m_fFailSpinDownTime': 'Seconds a failed engine takes to stop',
    'ADM_FixedWingSimulation.m_Wings': 'The lifting surfaces: main wing, tailplane and fin, each an ADM_Wing made of sections',
    'ADM_FixedWingSimulation.m_fFrontalDragArea': 'Fuselage area seen from the front, m² (drag acts against the aircraft''s nose direction)',
    'ADM_FixedWingSimulation.m_fFrontalDragCoefficient': 'Drag coefficient of the fuselage from the front',
    'ADM_FixedWingSimulation.m_fSideDragArea': 'Fuselage area seen from the side, m² (drag in a sideslip)',
    'ADM_FixedWingSimulation.m_fSideDragCoefficient': 'Drag coefficient of the fuselage from the side',
    'ADM_FixedWingSimulation.m_fWindStrength': 'How much the wind moves the aircraft, 0..1 (1: fully)',
    'ADM_FixedWingSimulation.m_Gear': 'Retractable landing gear: drag and the signal that animates each leg',
    'ADM_FixedWingSimulation.m_sHullHitzone': 'Not used by the code at present',
    'ADM_ControlSurface.m_Type': 'Which pilot input moves it: Aileron, Elevator, Rudder, Flap or Speedbrake',
    'ADM_ControlSurface.m_bInvertInput': 'Move the surface the other way (e.g. the left aileron)',
    'ADM_ControlSurface.m_sSignal': 'Vehicle signal set to the surface angle in degrees, for the animation',
    'ADM_ControlSurfaceDragDevice.m_vDragCurve': 'Extra drag coefficient against the surface deflection, degrees',
    'ADM_ControlSurfaceFlap.m_vLiftCurve': 'Extra lift coefficient against the surface deflection, degrees',
    'ADM_WingSection.m_vLiftCurve': 'Lift coefficient against angle of attack (-90..90°). Twist does not change the angle of attack: build incidence into this curve',
    'ADM_WingSection.m_vDragCurve': 'Drag coefficient against angle of attack (-90..90°)',
    'ADM_Wing.m_vRootPosition': 'Where the wing starts, model space, metres; sections run out along +X from here',
    'ADM_Wing.m_Sections': 'The wing\'s sections, root to tip',
    'ADM_WingSection.m_ControlSurfaces': 'Control surfaces on this section (ailerons, flaps, elevator, rudder)',
    'ADM_LandingGear.m_fDragArea': 'Area of the extended gear seen from the front, m²',
    'ADM_LandingGear.m_fDragCoefficient': 'Drag coefficient of the extended gear',
    'ADM_LandingGear.m_sSignal': 'Vehicle signal for the gear animation (0 down, rising to the Rotation Angle when up)',
    'ADM_LandingGear.m_vPosition': 'Where the gear leg is, model space',
    'ADM_LandingGear.m_fRotationAngle': 'Signal value when the gear is fully up',
    'ADM_LandingGear.m_fRotationRate': 'How fast the gear moves, signal units per second',
    'ADM_AirplaneControllerComponent.m_fThrustVelocity': 'How much the throttle moves per input update while its key is held (not scaled by frame time)',
    'NwkPlaneMovementComponent.m_bInterpolate': 'Smooth the aircraft\'s position between network updates on other machines',
    'R3D_RampState.Name': 'Name shown in the action ("Set Ramp: Down")',
    'R3D_RampState.RampAngle': 'Value the ramp signal is set to in this state (the anim graph turns it into the ramp angle)',
    'R3D_RampState.CanSetInFlight': 'This state can be chosen while the aircraft moves faster than 1 m/s (in flight, and while taxiing)',
    'R3D_ToggleAircraftRampAction.m_sSignal': 'Vehicle signal that drives the ramp in the anim graph',
    'R3D_ToggleAircraftRampAction.m_RampName': 'Name of the ramp in the action text ("Set %1: Down")',
    'R3D_ToggleAircraftRampAction.m_RampStates': 'The ramp positions the action cycles through, in order',
    'R3D_ToggleAircraftRampAction.m_DefaultState': 'Index of the state the ramp starts in',
    'R3D_ToggleAircraftEngineAction.idx': 'Engine number this action starts or stops (ADM_EngineComponent Eng Index); -1 for all engines',
}
MISSING = []

# Corrections that win over a misleading comment in Core (fix the comment in Core, then drop the line here)
CORRECTIONS = {
    'ADM_EngineComponent.m_fMinThrottle': 'Lowest throttle the engine runs at, 0..1: a lower input is clamped up to it (the engine keeps running)',
    'ADM_EngineComponent.m_fMaxThrottle': 'Highest throttle, 1..2: a higher input is clamped down to it. The pilot''s throttle (ADM_AirplaneInput) only goes to 1, so values above 1 need your own input',
}

SKIP = re.compile(r'^R3D_Debug|^R3D_BaseDebug|^MagazineWell|^EjectorInterface')
cls_re = re.compile(r'^\s*(modded\s+)?class\s+(\w+)(?:\s*(?::|extends)\s*(\w+))?')
field_re = re.compile(r'(?:(?:protected|private|static|ref|const|autoptr)\s+)*([\w<>, ]+?)\s+(\w+)\s*(?:=|;)')
meth_re = re.compile(r'^\t((?:static\s+|override\s+)*)([\w<>, ]+?)\s+([A-Z]\w*)\s*\(([^)]*)\)\s*(?:\{.*)?$')


def split_args(s):
    out, cur, depth, q = [], '', 0, False
    for ch in s:
        if ch == '"':
            q = not q
        if not q and ch in '({[':
            depth += 1
        if not q and ch in ')}]':
            depth -= 1
        if ch == ',' and not q and depth == 0:
            out.append(cur.strip())
            cur = ''
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


def parse_attr(args):
    d = {'default': '', 'desc': '', 'category': ''}
    pos = []
    for a in split_args(args):
        m = re.match(r'(\w+)\s*:\s*(.*)', a, re.S)
        if m and not a.startswith('"'):
            d[m.group(1)] = m.group(2)
        else:
            pos.append(a)
    texts = [p for p in pos if not p.startswith('UIWidgets.')]
    if 'defvalue' in d:
        d['default'] = d['defvalue']
        if texts and not d.get('desc'):
            d['desc'] = texts[0]
    elif pos and pos[0].startswith('UIWidgets.'):
        if texts and not d.get('desc'):
            d['desc'] = texts[0]
    elif pos:
        d['default'] = pos[0]
        if len(texts) > 1 and not d.get('desc'):
            d['desc'] = texts[1]
    for k in ('default', 'desc', 'category'):
        v = d.get(k, '').strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1]
        d[k] = ' '.join(v.replace('\\"', '"').split())
    return d


def read_classes():
    classes = []
    for dp, _, fs in os.walk(os.path.join(core, 'scripts', 'Game')):
        for f in sorted(fs):
            if not f.endswith('.c'):
                continue
            path = os.path.join(dp, f)
            rel = os.path.relpath(path, core).replace('\\', '/')
            lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
            cur, doc, i = None, [], 0
            while i < len(lines):
                ln = lines[i]
                s = ln.strip()
                m = cls_re.match(ln)
                if s.startswith('//'):
                    txt = s.lstrip('/!').strip()
                    code = not s.startswith('//!') and re.search(r'[;{}]\s*$', txt) and re.search(r'[=(]', txt)
                    if txt and not code and not re.fullmatch(r'[-=*/\\_ ]+', txt):  # skip commented-out code, rules
                        doc.append(txt)
                elif m and not s.startswith('//'):
                    cur = {'file': rel, 'line': i + 1, 'name': m.group(2), 'parent': m.group(3) or '',
                           'modded': bool(m.group(1)), 'doc': ' '.join(doc), 'attrs': [], 'methods': []}
                    classes.append(cur)
                    doc = []
                elif s.startswith('[Attribute('):
                    block, j = ln, i
                    while ')]' not in block and j + 1 < len(lines):
                        j += 1
                        block += ' ' + lines[j].strip()
                    rest, k = block.split(')]', 1)[1], j
                    while not field_re.search(rest) and k + 1 < len(lines):
                        k += 1
                        rest += ' ' + lines[k]
                    fm = field_re.search(rest)
                    if cur and fm:
                        a = parse_attr(block.split('[Attribute(', 1)[1].rsplit(')]', 1)[0])
                        tail = re.search(r';\s*//!?\s*(.+)$', lines[k])
                        a.update(type=fm.group(1).strip(), name=fm.group(2),
                                 doc=' '.join(doc) or (tail.group(1).strip() if tail else ''))
                        fix = CORRECTIONS.get(f"{cur['name']}.{a['name']}")
                        if fix:
                            a['desc'], a['doc'] = fix, ''
                        if not (a['desc'] or a['doc']):
                            a['doc'] = FALLBACK.get(f"{cur['name']}.{a['name']}", '')
                            if not a['doc']:
                                MISSING.append(f"{cur['name']}.{a['name']}")
                        cur['attrs'].append(a)
                    doc = []
                    i = k
                elif cur and meth_re.match(ln) and not re.search(r'\b(protected|private)\b', ln):
                    mm = meth_re.match(ln)
                    if mm.group(3) not in ('OnPostInit', 'EOnInit', 'EOnFrame', 'OnDelete', 'EOnSimulate',
                                           'EOnPostSimulate', 'EOnPostFrame', 'EOnPhysicsMove', 'OnTicksOnRemoteProxy'):
                        cur['methods'].append({'sig': f"{mm.group(2).strip()} {mm.group(3)}({mm.group(4).strip()})",
                                               'doc': ' '.join(doc)})
                    doc = []
                elif s and not s.startswith('//') and not s.startswith('['):
                    doc = []
                i += 1
    return classes


def cell(t):
    return t.replace('|', '\\|').replace('\n', ' ')


def write_page(fname, title, intro, classes):
    out = [f'# {title}', '', intro, '',
           '_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions '
           'in Core, then re-run it, rather than editing this page._', '']
    out.append('**On this page:** ' + ', '.join(f"[{c['name']}](#{c['name'].lower()})" for c in classes))
    out.append('')
    for c in classes:
        out.append(f"## {c['name']}")
        out.append('')
        kind = 'modded ' if c['modded'] else ''
        par = f" : `{c['parent']}`" if c['parent'] else ''
        out.append(f"`{kind}class {c['name']}`{par} · [{c['file']}:{c['line']}]({REPO}{c['file']}#L{c['line']})")
        out.append('')
        if c['doc']:
            out.append(c['doc'])
            out.append('')
        if c['attrs']:
            out.append('| Setting | Type | Default | Description |')
            out.append('| --- | --- | --- | --- |')
            for a in c['attrs']:
                desc = a['desc'] or a['doc']
                if a['category']:
                    desc = f"*{a['category']}.* {desc}"
                out.append(f"| `{a['name']}` | `{cell(a['type'])}` | {cell(a['default']) or ''} | {cell(desc)} |")
            out.append('')
        meths = c['methods']
        if meths:
            out.append('<details><summary>Script functions</summary>')
            out.append('')
            for m in meths:
                out.append(f"- `{cell(m['sig'])}`" + (f": {m['doc']}" if m['doc'] else ''))
            out.append('')
            out.append('</details>')
            out.append('')
    open(os.path.join(wiki, fname + '.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out))


classes = [c for c in read_classes() if not SKIP.search(c['name'])
           and not (c['name'].endswith('Class') and not c['attrs'] and not c['methods'])]
used = set()
for fname, title, intro, pats in PAGES:
    mine = [c for c in classes if c['name'] not in used and any(re.search(p, c['name']) for p in pats)]
    used.update(c['name'] for c in mine)
    write_page(fname, title, intro, mine)
    print(f'{fname}: {len(mine)} classes, {sum(len(c["attrs"]) for c in mine)} settings')
left = [c['name'] for c in classes if c['name'] not in used]
print('not on a page:', ', '.join(left))
print(f'{len(MISSING)} settings with no description:', ', '.join(MISSING))
