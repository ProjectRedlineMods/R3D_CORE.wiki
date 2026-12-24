# Tutorial: Flight Model

Setting up `ADM_FixedWingSimulation` so an aircraft takes off, trims and lands like the real one. The C-130's numbers are used as the example. Every setting is listed in [[Reference: Flight Model|Reference-Flight-Model]]; how the prefab fits together is in [[Aircraft Setup|Aircraft-Setup]].

![The C-130J-30 in flight](images/C130_air_front.png)

*The C-130J-30 in flight*

## Axes and units

- Model space: **+Z forward, +Y up, +X right**. Positions are metres from the model origin.
- Wings are built from their root outward along their own +X. A right wing has a positive span, a left wing a negative span (or a negative-X root and negative spans, as the C-130 does).
- Angles in degrees, forces in newtons, masses in kilograms.

## How a wing section makes lift

Each frame, for each section:

1. The airflow over it gives an angle of attack (AoA) in the **body frame**.
2. Each control surface on it adds `atan(chord% · tan δ)` to that AoA, and a flap or speed brake adds its own CL and CD (read against its deflection).
3. The section's curves are read at the resulting AoA: CL from the lift curve times AR/(AR+2), plus CD from the drag curve. The flap's added CL is **not** scaled by AR/(AR+2).
4. Lift = ½ρv² · section area · CL.

AR (aspect ratio) belongs to the whole `ADM_Wing`: the sum of its sections' spans divided by their mean chord.

Three consequences:

1. **Twist is ignored for lift.** `m_TwistAngle` turns the section but never enters the AoA. Put incidence into the lift curve.
2. **AR is per `ADM_Wing`.** Split one wing into a left and a right `ADM_Wing` and each half has half the AR, so less lift. Either use one `ADM_Wing` spanning both sides (the C-130's tailplane, the A-10's) or scale the curve up to make up for it (the C-130's main wing, split in two, has its lift curve scaled by 1.17).
3. **No downwash and no pitching moment.** The tail sees the same AoA as the wing. A symmetric tail curve lifts upward at cruise, so the elevator must hold the nose up all the time. Give the tail a little negative incidence.

### Reading and editing the curves

The section curves are normalised 0..1 on both axes (the Workbench curve dialog shows them scaled):

| Curve | x = 0..1 means | y = 0..1 means |
| --- | --- | --- |
| Lift `m_vLiftCurve` | AoA −90° .. +90° | CL −5 .. +5 (0.5 is zero lift) |
| Drag `m_vDragCurve` | AoA −90° .. +90° | CD −2 .. +2 (0.5 is zero drag) |

So AoA = −90 + 180·x and CL = 10·y − 5.

- **Adding incidence:** move every point of the lift curve left by i/180 to add *i* degrees (the wing lifts at zero body AoA). The C-130 has +2° on the main wing and −1° on the tailplane.
- **Scaling lift:** scale (y − 0.5) of every point.
- A flap's or speed brake's own curves (`ADM_ControlSurfaceFlap`, `ADM_ControlSurfaceDragDevice`) are read against the **surface deflection**, not AoA.

A typical wing: lift slope about 0.1 CL per degree, CL max 1.3–1.6 at about 14–16°, then falling away. Core finds each section's stall angle at the peak of its lift curve; the `StallWarning` and `StallMargin` signals use it.

## Step by step

### 1. Gather the real numbers

Wingspan, wing area and chords, tail span and chord, empty and maximum weights, engine thrust or power, and the speeds you want to match: rotation, stall (clean and with flaps), cruise.

### 2. Main wing

One `ADM_Wing` per side (or one through the middle). Root at the wing root, sections from root to tip, each with span, chord, sweep and dihedral, and `m_ACPosition` (aerodynamic centre, about 0.25 of the chord).

C-130 per side: root at x ±1.355, y 4.281, z 1. Three sections, spans 5 / 7 / 7 m, chords 5 / 4 / 3.25 m, dihedral 0 / 2.5 / 3° (written −2.5 / −3 on the right wing, whose span is positive, and +2.5 / +3 on the left, whose span is negative). Flaps (`ADM_ControlSurfaceFlap`, Type Flap, 30 % chord, up to 35°, signal `FlapDeflection`) on the inner section; ailerons (Type Aileron, 40 % chord, ±20°, signal `AileronDeflect`) on the outer.

Mirror the left side by flipping the sign of the span and the dihedral, and set `m_bInvertInput` on the left aileron if it moves the wrong way.

### 3. Tailplane

**One** `ADM_Wing` across both sides: C-130 root x −8, y 4.482, z −13.356, span 16, chord 2.65. Elevator (Type Elevator) 45 % chord, ±25°, signal `ElevatorDeflect`. Lift curve shifted for −1° incidence.

### 4. Fin

A wing with dihedral ±90°. The C-130 defines it twice from the same root (0, 4.629, −13.064), chord 4, each with a rudder (Type Rudder, 40 % chord, ±20°, signal `RudderDeflect`):

- span 6.5, dihedral −90;
- span −6.5, dihedral +90, rudder `m_bInvertInput` set.

Each half has its own aspect ratio, as with a split wing.

### 5. Fuselage and gear drag

`m_fFrontalDragArea` / `Coefficient` (C-130: 6 m², 0.8; this drag acts against the aircraft's nose direction, not the flight path) and `m_fSideDragArea` / `Coefficient` (32 m², 0.4). Each `ADM_LandingGear` adds drag while down, and its signal animates the leg (`GearNose`, `GearMainL`, `GearMainR` on the C-130). `m_fWheelPickRadius` ties wheels of the wheeled simulation to a gear leg, so a retracted gear no longer carries the aircraft.

### 6. Mass, centre of mass and inertia

- `RigidBody` `Mass` = empty weight. With `R3D_AircraftMassComponent`, fuel, cargo and people are added on top.
- **Centre of mass** at about 15–25 % of the mean wing chord. The C-130 could not rotate until its `CenterOfMass` z went from 1.2 to 0.3: the forward CG plus the high thrust line cancelled the tail's moment about the main wheels.
- **Inertia:** set `InertiaOverride` in the wheeled simulation (C-130: `1180000 2320000 1300000` kg·m², pitch, yaw, roll). It also changes how fast it pitches and rolls in the air.

### 7. Engines

See [Aircraft Setup](Aircraft-Setup#4-engines). Thrust acts at `m_vThrustInfo`: on a high-wing aircraft that is well above the wheels and pitches the nose down under power.

## Testing and tuning

Fly each check, change one thing at a time.

| Check | Good | If not |
| --- | --- | --- |
| Take-off run | Lifts off near the real rotation speed with the stick back | Can't rotate: move the CG aft, strengthen the tail (one wing, incidence), check the thrust line |
| Level flight at cruise | Elevator near neutral with a little trim | Elevator held far back: more negative tail incidence or more wing incidence; nose drops with power: thrust line |
| Stall | Stalls near the real speed; `StallWarning` comes on first (`m_fStallWarnMargin` degrees before) | Lift curve peak too high or low; flaps adding too much AoA |
| Roll and yaw | Rolls at a sensible rate; recovers when the stick is released | Aileron size and angle; fin area; inertia |
| Landing | Flares and touches down at the real speed | Flap curves; drag |

The C-130's fixes, for scale: one stab wing (root −8, span 16, chord 2.65), stab curve −1°, main wing curves scaled 1.17 for the split wing plus 2° incidence, CG z 1.2 → 0.3. After them it lifted off at 227 km/h in 530 m and climbed with the elevator at about −0.1 to −0.2.
