# Aircraft Setup

How to build a fixed-wing aircraft on R3D Core: what goes in the model, which components the prefab needs, and how to check it flies. The worked example throughout is the R3D C-130; the A-10 is built the same way.

Core gives you code and generic base data. Everything that belongs to one aircraft (its wings, engines, curves, lights, seats) lives in that aircraft's own mod. Several R3D aircraft mods must load at the same time, so an aircraft mod never overrides a vanilla or Core resource (see [Loading several aircraft mods](#loading-several-aircraft-mods)).

**Contents:** [Before you start](#before-you-start) · [1. Model](#1-model) · [2. Prefab](#2-prefab) · [3. Flight model](#3-flight-model) · [4. Engines](#4-engines) · [5. Controls and animation](#5-controls-and-animation) · [6. Optional systems](#6-optional-systems) · [7. Check it](#7-check-it) · [Loading several aircraft mods](#loading-several-aircraft-mods) · [Common problems](#common-problems)

## Before you start

- Make your mod depend on **R3D Core** (Workbench: project settings, Dependencies).
- Read [[Signals and Inputs|Signals-and-Inputs]]: the flight model talks to your animation through vehicle signals.
- If you have the C-130 or A-10 source, keep its prefab open next to yours. Copying a working block and changing its numbers is faster than starting empty.

## 1. Model

Build the aircraft like any Reforger vehicle (FBX → `.xob`), with these R3D points:

**Colliders**, one set per job, like vanilla's Mi-8:

| Set | Layer preset | What for |
| --- | --- | --- |
| `UCX_VS_*` | VehicleSimple | A few coarse closed hulls for terrain and vehicle hits. Without them the aircraft falls through the ground. |
| `UCX_VC_*` | VehicleComplex | The shell characters walk in and bump into |
| `UTM_*` | FireGeo / FireView | Bullets and view |
| `UCX_IT_*` | Interaction | Interaction only |

Give every collider a layer preset: one without a preset ends up on **all** layers. A convex collider (`UCX_`) must really be convex; vertices a few millimetres apart get welded on import and can make it non-convex, which fails the import. Very thin convex colliders (about 1 cm) are missed by bullet traces: make glass and skin panels about 8 cm thick and put the real thickness in the game material.

**Walking inside.** If people stand in a cargo bay or on a ramp, name those colliders with the names in [Walking inside the aircraft](#walking-inside-the-aircraft) below.

**Moving parts with colliders** (ramp, doors, gear): parent the collider to its **bone** in Blender (parent type Bone, no vertex groups, no Armature modifier). A skinned collider does not follow. Every anim-graph node that moves that bone needs `Tags { "TagItemUpdateColliders" }`. Don't bone-parent `UCL_` primitives to a rotating bone.

**Bones.** Control surfaces, propellers, gear legs and doors each need a bone your anim graph can turn. New bones must also be listed in the graph's `.agr` bone list, or the procedural nodes leave them still.

## 2. Prefab

Inherit vanilla **`{62F416029692CE40}Prefabs/Vehicles/Core/Wheeled_Base.et`**. Both R3D aircraft do. The wheeled simulation gives you wheels, brakes and ground handling; R3D adds the flight. Walking inside a moving aircraft only works for vehicles built on `Wheeled_Base`.

> Core also has `Prefabs/Vehicles/Core/R3D_Airplane_Base.et`, a checklist of the components below. Neither shipped aircraft inherits it; treat it as a reference, not a base.

Components to add or change (the C-130 has all of them):

| Component | Where | Notes |
| --- | --- | --- |
| `VehicleWheeledSimulation` | top level (inherited) | Wheels, suspension, brakes. Set `InertiaOverrideEnabled 1` and `InertiaOverride <pitch> <yaw> <roll>` in kg·m²: the automatic inertia of a large aircraft is hundreds of times too big, so the tyres can't steer it and the nose won't pitch. (C-130: `1180000 2320000 1300000`.) |
| `ADM_AirplaneControllerComponent` | inside `BaseVehicleNodeComponent`'s `components`, next to the car controller | Replaces the car controller: add it there and set the inherited `SCR_CarControllerComponent` to `Enabled 0`. Holds steering curves and trim rates. |
| `ADM_AirplaneInput` | top level | Reads the pilot's controls (the `R3D_AirplaneContext` input context Core adds). |
| `ADM_FixedWingSimulation` | top level | Wings, control surfaces, drag, landing gear. See [3](#3-flight-model). |
| `ADM_EngineComponent` | top level, one per engine | Thrust, RPM, propeller pitch, reverse, fuel, damage. See [4](#4-engines). |
| `R3D_NwkPlaneMovementComponent` | top level | Multiplayer movement sync for the aircraft, `Enabled 1`. Set the inherited `NwkCarMovementComponent` to `Enabled 0`. |
| `RigidBody` | top level | `Mass` is the **empty** weight. Put `CenterOfMass` at about a quarter of the wing chord: too far forward and it can't rotate on take-off. |
| `SCR_FuelManagerComponent` | top level | Fuel tanks; engines burn from them if you set fuel burn. |
| `SignalsManagerComponent` | inherited | Carries every signal R3D sets. |

Then the usual vehicle parts: compartments (pilot, co-pilot, passengers), hit zones (name engine hit zones so engines can fail, e.g. `Engine_01`), lights, sounds, the editor and faction components.

**Actions** (in `ActionsManagerComponent`, on cockpit contexts):

| Action | Does |
| --- | --- |
| `R3D_ToggleAircraftPower` | Electrical power (signal `AircraftIsPowerOn`): displays need it |
| `R3D_ToggleAircraftAPU` | APU (signal `AircraftIsAPUOn`) |
| `R3D_ToggleAircraftEngineAction` | Start or stop one engine (`idx` = engine number) or all (`-1`) |
| `R3D_AircraftAutostart` | "Perform Autostart". At present it only switches electrical power, like `R3D_ToggleAircraftPower` |
| `R3D_ToggleAircraftGearAction` | Gear up and down |
| `R3D_ToggleAircraftRampAction` | Steps a ramp or door through named states (see [[Tutorial: Cargo Bay, Ramp and Seats|Tutorial-Cargo-Bay-Ramp-and-Seats]]) |
| `R3D_SignalToggleAction` | Any 0/1 signal, e.g. stowing a HUD |

The state changes on the server and replicates to everyone.

## 3. Flight model

`ADM_FixedWingSimulation` holds the aircraft's lifting surfaces. Each `ADM_Wing` starts at a root position and is built from `ADM_WingSection`s running out along +X, each with span, chord, sweep, dihedral, a **lift curve** and a **drag curve** against angle of attack, and its control surfaces.

A typical aircraft has three wings: the main wing (one per side, or one through the middle), the tailplane, and the fin (dihedral 90°). Fuselage drag comes from the frontal and side areas, and the gear's drag from `ADM_LandingGear`.

Things that catch everyone out:

- **Twist does not change lift.** The angle of attack is measured in the body frame, so a section's twist angle never enters it. Build wing incidence into the **lift curve** instead: shift the curve along its angle axis.
- **Splitting a wing halves its aspect ratio.** Lift is scaled by AR/(AR+2) per `ADM_Wing`. A tailplane made of separate left and right wings makes much less lift than one tailplane spanning both sides. The A-10 and C-130 both use one stab wing.
- **No downwash and no pitching moment curve.** A symmetric tail curve makes upward lift at cruise, so the elevator has to hold the nose up. Give the tailplane a little negative incidence (C-130: −1°).
- A control surface adds an angle of attack of `atan(chord% · tan δ)` to its section; flaps can also add lift and drag curves (`ADM_ControlSurfaceFlap`).

Step-by-step tuning, with the C-130's numbers: [[Tutorial: Flight Model|Tutorial-Flight-Model]]. Every setting: [[Reference: Flight Model|Reference-Flight-Model]].

## 4. Engines

One `ADM_EngineComponent` per engine:

- `m_EngIndex`: **1, 2, 3…**, unique. Signals are named after it (`IntakeRotation1`, `PropPitch1`) and the flight data counts engines from 1.
- `m_vThrustInfo`: where and which way the thrust acts (prop hub or nozzle). Thrust high above the wheels pitches the nose down on take-off; account for it in the centre of mass.
- `m_fMaxThrust` in newtons. RPM range for sound and animation.
- Spool times: start-up, shut-down and throttle response. Thrust, RPM and propeller pitch all follow one spooled power, so sound and thrust stay in step.
- Propellers: feather, idle and maximum blade angles, pitch rate; reverse thrust and ground idle for a reversing propeller. Blade pitch (and the `PropPitch<n>` signal) only exists when `m_fFeatherPitch` is above 0.
- `m_sHitzone`: the engine fails at `m_fFailDamage` and won't restart until it is repaired below that damage.
- Fuel burn at idle and at full power, in **litres per hour**.

Propeller blur: `R3D_PropBlurComponent` fades a blur disc in and the blades out with RPM. Engine exhaust and smoke: `R3D_EffectParticleAircraftEngineAction` modules in `SCR_BaseEffectManagerComponent`.

## 5. Controls and animation

R3D sets vehicle signals; your anim graph reads them. The full list is in [[Signals and Inputs|Signals-and-Inputs]]:

- each control surface sets its own `m_sSignal` to its angle in degrees,
- each gear leg its `m_sSignal`,
- each engine `IntakeRotation<n>` (degrees, for fans and props) and, with blade pitch set up, `PropPitch<n>`,
- `RPM`/`ThrustLever` for the throttle levers, `AircraftIsEngineOn`, `AircraftIsPowerOn`, `AircraftIsAPUOn`, `StallWarning`.

How you animate is up to you: the C-130 uses a vehicle anim graph (`.agf`/`.agr`) driven from `VehicleWheeledSimulation`'s `Animation VehicleAnimation { VehicleParts { … } }`; the A-10 uses `CarProcAnimComponent` procedural animation (`.pap` + `.siga`). On Reforger 1.9 and later, vehicle part animation only runs through the simulation's `VehicleAnimation` block.

Pilot hands and feet on the yoke and pedals: `R3D_CockpitControlsAnimComponent`.

## 6. Optional systems

| Want | Add | Guide |
| --- | --- | --- |
| Head-up display, cockpit screens, terrain warnings | `R3D_HUDComponent`, `R3D_MFDComponent`, `R3D_TerrainAwarenessComponent` | [[Tutorial: Cockpit Displays|Tutorial-Cockpit-Displays]] |
| Paratroopers, jump lights, airdrop | `R3D_ParatroopDropComponent` | [[Tutorial: Paratroops and Airdrop|Tutorial-Paratroops-and-Airdrop]] |
| Cargo bay, ramp, folding seats, loading vehicles and pallets | ramp and cargo actions, `R3D_FoldingSeatComponent`, `R3D_StandUpAction`, `R3D_SignalPortalComponent` | [[Tutorial: Cargo Bay, Ramp and Seats|Tutorial-Cargo-Bay-Ramp-and-Seats]] |
| Weight that follows the load | `R3D_AircraftMassComponent` (set `m_fMaxPayload`: its default is the C-130's 19,051 kg; don't combine it with `R3D_DynamicMassComponent`) | [[Reference: Aircraft Systems|Reference-Aircraft-Systems]] |
| AI or mission flying | `R3D_AutopilotComponent` | [[Tutorial: Scripting the Autopilot|Tutorial-Scripting-the-Autopilot]] |
| Ditching in the sea | `R3D_AircraftDitchingComponent` | [[Reference: Aircraft Systems|Reference-Aircraft-Systems]] |
| Tyre smoke and screech on touchdown | `R3D_TouchdownEffectsComponent` | [[Reference: Aircraft Systems|Reference-Aircraft-Systems]] |
| Ejection seats, parachute cut-away | `R3D_EjectionSeatComponent`, `R3D_EjectAction` | [[Aircraft Equipment|Guide-Aircraft-Equipment#ejection-seats]] |
| Rain on the windscreen, wipers | `R3D_WindshieldRainComponent`, `R3D_WiperModeAction` | [[Aircraft Equipment|Guide-Aircraft-Equipment#windshield-rain-and-wipers]] |
| Exhaust heat haze | `R3D_ExhaustHeatComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#exhaust-heat-haze]] |
| Pilot's weight panel with takeoff limits per airfield | `R3D_WeightCounterComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#weight-counter-panel]] |
| g limit with warning and damage | `R3D_AircraftOverstressComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#g-limit-overstress]] |
| Weapon racks with more than 8 slots in multiplayer | `R3D_RackSlotSyncComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#weapon-rack-slots-in-multiplayer]] |
| Supply flights, air drops, World Editor air missions | an `R3D_AirResupplyAircraft` catalog entry | [[Air Operations|Guide-Air-Operations]] |
| More detailed flight model (thrust lapse, propellers, ground effect, inertia, load balance) | opt-in settings on existing components | [[Flight Model Options|Guide-Flight-Model-Options]] |
| No hitch when the aircraft first appears | a `modded class R3D_Preload` in your mod (a script, not a component) | [Preloading](#preloading-no-hitch-when-the-aircraft-first-appears) below |

### Walking inside the aircraft

Soldiers can stand and walk in a moving aircraft's cargo bay. Core switches this on for every vehicle built on `Wheeled_Base`, by collider name. Name the colliders soldiers stand on:

| Collider | Use |
| --- | --- |
| `UBX_Vehicle_Hull_Floor` | the cargo floor |
| `UBX_Ramp_Main`, `UCX_Ramp_Main`, `UCX_Ramp_Rear`, `UCX_RampPart`, `UCX_IT_Ramp` | ramp parts |
| `UCX_Ramp_Level`, `UCX_Ramp_Closed`, `UCX_RampRear_Closed` | the ramp in its level and closed positions |

You need only the names your model has. The limits (how hard the aircraft can accelerate or tilt before someone is thrown off) are in Core's `Configs/CharacterLinking/R3D_AircraftCargo.conf`.

### Preloading (no hitch when the aircraft first appears)

The first time a game creates your aircraft, the engine loads all its meshes, textures and materials in one frame. For the C-130 that froze a player's game for about 100 ms the moment the first one streamed in. Every later one costs a few milliseconds, because the engine keeps them loaded.

Core's `R3D_Preload` moves that cost to the loading screen. When the game starts, on clients and servers alike, it creates each registered prefab once and deletes it the next frame. The copy is high above the map, hidden, with physics off, and is never sent to other players. Register your aircraft in a script of your own mod:

```c
modded class R3D_Preload
{
	override void CollectPrefabs(notnull array<ResourceName> prefabs)
	{
		super.CollectPrefabs(prefabs);
		prefabs.Insert("{9BF2099EE33D7D15}Prefabs/Vehicles/FixedWing/R3D_C130/R3D_C130.et");	// your aircraft's prefab
	}
}
```

- **Always call `super`.** Every mod adds to the same list, so several aircraft mods preload together.
- **Register the base prefab only**, not each paint variant: the variants share its meshes. Each prefab you add stays in memory for the whole session.
- Core already registers its parachutes and the 463L pallet.

With the C-130 registered, the worst frame when it streams in to a player dropped from 94–103 ms to 22 ms. The empty game's worst frame is 35 ms.

## 7. Check it

1. **Workbench compiles** the scripts and the prefab loads without errors in the log.
2. **On the ground:** power, APU, engines start; the props or fans turn; it taxis and steers; the brakes hold.
3. **Take-off:** full throttle on a long runway. It should rotate with the stick back and lift off near its real rotation speed. If it can't rotate, the centre of mass is too far forward or the tail makes too little lift; see [[Tutorial: Flight Model|Tutorial-Flight-Model]].
4. **In the air:** it trims to level flight with the elevator near neutral, turns and lands.
5. **Multiplayer:** a dedicated server plus a client. Fly as the client, then ride along as a passenger while someone else flies. See [[Multiplayer|Multiplayer]].

## Loading several aircraft mods

Several R3D aircraft mods can be loaded together, as long as each one keeps to its own files:

- **Don't override `Character_Base` or any other vanilla or Core prefab or config** to add your aircraft. Overrides from different mods can undo each other. Bay walking already works through the collider names above.
- **Adding to a shared list** (e.g. the game master's placeable prefabs in `EditorModeEdit.et`): add your own entry with its own new ID, and leave the other entries alone. The engine merges entries from every mod by ID.
- Keep your aircraft's tuning (wings, curves, engines, offsets, weapons) in your aircraft's prefab, not in Core.

## Common problems

| Symptom | Likely cause |
| --- | --- |
| Falls through the ground | No `UCX_VS_*` (VehicleSimple) colliders, or a collider import failed and lost its layer |
| Can't rotate on take-off | Centre of mass too far forward; thrust line high above the wheels; tail too weak (split tailplane, no incidence) |
| Elevator held right back to fly level | No tail incidence; wing incidence put in twist instead of the lift curve |
| Won't steer on the ground, nose wheel floats | Automatic inertia too large: set `InertiaOverride` |
| `PropPitch<n>` never appears | `m_fFeatherPitch` is 0: blade pitch is off |
| Doors, ramp or props don't move | Part animation not in the simulation's `VehicleAnimation` block; new bone missing from the `.agr` |
| A collider stays put while its part moves | Collider skinned instead of bone-parented, or the anim node lacks `TagItemUpdateColliders` |
| Fans or props spin from engine 1 only | Signal names are per engine: `IntakeRotation1`, `IntakeRotation2`… |
| Soldiers slide out of the bay | Floor collider not named as in [Walking inside the aircraft](#walking-inside-the-aircraft), or the prefab isn't built on `Wheeled_Base` |
