# Aircraft Setup

How to build a fixed-wing aircraft on R3D Core: what goes in the model, which components the prefab needs, and how to check it flies. The worked example throughout is the R3D C-130.

![The C-130J-30, the worked example on this page](images/C130_ground_front.png)

*The C-130J-30, the worked example on this page*

Four finished aircraft show the same steps with their own numbers: **[[A-10|Aircraft-A-10]]** (stores, loadout versions, AI air support), **[[Su-25|Aircraft-Su-25]]** (head-up display, instruments, several tanks), **[[C-130J and C-130J-30|Aircraft-C-130]]** (cargo, paradrops, screens, a second version made from the first) and **[[An-12B|Aircraft-An-12B]]** (needle instruments, turret, a prefab written by a script).

Core gives you code, base prefabs and generic base data. Everything that belongs to one aircraft (its wings, engines, curves, lights, seats) lives in that aircraft's own mod. Several R3D aircraft mods must load at the same time, so an aircraft mod never overrides a vanilla or Core resource (see [Loading several aircraft mods](#loading-several-aircraft-mods)).

**Contents:** [Before you start](#before-you-start) · [1. Model](#1-model) · [2. Prefab](#2-prefab) · [3. Flight model](#3-flight-model) · [4. Engines](#4-engines) · [5. Controls and animation](#5-controls-and-animation) · [6. Optional systems](#6-optional-systems) · [7. Shared systems, server and texts](#7-shared-systems-server-and-texts) · [8. Check it](#8-check-it) · [Loading several aircraft mods](#loading-several-aircraft-mods) · [Common problems](#common-problems)

## Before you start

- Make your mod depend on **R3D Core** (Workbench: project settings, Dependencies).
- Read [[Signals and Inputs|Signals-and-Inputs]]: the flight model talks to your animation through vehicle signals.
- The smallest airplane that loads is written out in Core's [docs/AIRCRAFT_SETUP.md](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/docs/AIRCRAFT_SETUP.md). Start from it, or keep the prefab of one of the R3D aircraft open next to yours.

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

Inherit one of Core's base airplanes in `Prefabs/Vehicles/Core/`. All R3D aircraft do.

| Base | For | Brings |
| --- | --- | --- |
| `{87ED4395C8467417}…/R3D_Airplane_Base.et` | any airplane | flight model, pilot inputs, controller, multiplayer movement, autopilot, weight, g limit, exhaust heat |
| `{5C1D2E90A4B73F11}…/R3D_Airplane_Combat_Base.et` | airplanes with weapons | weapon manager, rack sync, ejection seats, gun recoil, jet engine sound |
| `{5C1D2E90B6E84C27}…/R3D_Airplane_Transport_Base.et` | cargo airplanes | cargo hold, unloading, drops, terrain warning, touchdown effects, ditching, propeller blur and sound |

The bases stand on vanilla's `Wheeled_Base.et`, so wheels, brakes and walking inside a moving aircraft work. The car controller and the car's movement sync are already switched off.

- **To change a component of the base, repeat it with the same id.** A new id adds a second one.
- Lists in the bases (wings, needles, propellers, exits) are empty. Your entries are added to the base's list, and an entry in a base could not be taken out again.
- Use ids of your own for everything you add.

What every airplane sets itself:

| Component | Set |
| --- | --- |
| `RigidBody` | `Mass` is the **empty** weight. Put `CenterOfMass` at about a quarter of the wing chord: too far forward and it can't rotate on take-off. |
| `VehicleWheeledSimulation` | Wheels, suspension, brakes. For a large aircraft set `InertiaOverrideEnabled 1` and `InertiaOverride <pitch> <yaw> <roll>` in kg·m²: the automatic inertia is hundreds of times too big, so the tyres can't steer it and the nose won't pitch. (C-130: `1180000 2320000 1300000`.) |
| `ADM_FixedWingSimulation` | Wings, control surfaces, drag, landing gear. See [3](#3-flight-model). |
| `ADM_EngineComponent` | One per engine, added by you. See [4](#4-engines). |
| `ADM_AirplaneControllerComponent` | Steering curves and trim rates, inside `BaseVehicleNodeComponent` |
| `R3D_AutopilotComponent` | Its speeds, bank and descent limits, landing profile. The defaults are only a starting point. |
| `R3D_AircraftMassComponent` | `m_fMaxPayload` in kg. The default 0 means no limit. |
| `R3D_NwkPlaneMovementComponent` | `m_fMaxOwnerSpeed`: the fastest the aircraft can really go plus a margin, in m/s (default 500). The server refuses faster movement from a player's machine. |
| `SCR_FuelManagerComponent` | Fuel tanks; engines burn from them if you set fuel burn |

Then the usual vehicle parts: compartments (pilot, co-pilot, passengers), hit zones (name engine hit zones so engines can fail, e.g. `Engine_01`), lights, sounds, the editor and faction components.

**Actions** (in `ActionsManagerComponent`, on cockpit contexts):

| Action | Does |
| --- | --- |
| `R3D_ToggleAircraftPower` | Electrical power (signal `AircraftIsPowerOn`): displays need it |
| `R3D_ToggleAircraftAPU` | APU (signal `AircraftIsAPUOn`) |
| `R3D_ToggleAircraftEngineAction` | Start or stop one engine (`idx` = engine number) or all (`-1`) |
| `R3D_ToggleAircraftGearAction` | Gear up and down |
| `R3D_ToggleAircraftRampAction` | Steps a ramp or door through named states (see [[Tutorial: Cargo Bay, Ramp and Seats|Tutorial-Cargo-Bay-Ramp-and-Seats]]) |
| `R3D_SignalToggleAction` | Any 0/1 signal, e.g. stowing a HUD |

The state changes on the server and replicates to everyone. The server also checks who asks: engines, APU, battery and gear answer to the pilots only. Engines and the APU can always be stopped.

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
- `m_vThrustInfo`: where and which way the thrust acts (prop hub or nozzle). It points where the exhaust goes, so `Angles 0 180 0` pushes the aircraft forward. Thrust high above the wheels pitches the nose down on take-off; account for it in the centre of mass.
- `m_fMaxThrust` in newtons. `m_fMinRPM` and `m_fMaxRPM` for sound and animation, both above 0.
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

The controls (keyboard, mouse, gamepad and [[joystick|Guide-Joystick]]) come from Core, so there is nothing to bind.

How you animate is up to you: the C-130 uses a vehicle anim graph (`.agf`/`.agr`) driven from `VehicleWheeledSimulation`'s `Animation VehicleAnimation { VehicleParts { … } }`; the A-10 uses `CarProcAnimComponent` procedural animation (`.pap` + `.siga`). On Reforger 1.9 and later, vehicle part animation only runs through the simulation's `VehicleAnimation` block.

Pilot hands and feet on the yoke and pedals: `R3D_CockpitControlsAnimComponent`.

## 6. Optional systems

| Want | Add | Guide |
| --- | --- | --- |
| Head-up display, cockpit screens, terrain warnings | `R3D_HUDComponent`, `R3D_MFDComponent`, `R3D_TerrainAwarenessComponent` | [[Tutorial: Cockpit Displays|Tutorial-Cockpit-Displays]] |
| Paratroopers, jump lights, airdrop | `R3D_ParatroopDropComponent` | [[Tutorial: Paratroops and Airdrop|Tutorial-Paratroops-and-Airdrop]] |
| Cargo bay, ramp, folding seats, loading vehicles and pallets | ramp and cargo actions, `R3D_FoldingSeatComponent`, `R3D_StandUpAction`, `R3D_SignalPortalComponent` | [[Tutorial: Cargo Bay, Ramp and Seats|Tutorial-Cargo-Bay-Ramp-and-Seats]] |
| Weight that follows the load | `R3D_AircraftMassComponent` (set `m_fMaxPayload`; don't combine it with `R3D_DynamicMassComponent`) | [[Reference: Aircraft Systems|Reference-Aircraft-Systems]] |
| AI or mission flying | `R3D_AutopilotComponent` | [[Tutorial: Scripting the Autopilot|Tutorial-Scripting-the-Autopilot]] |
| Ditching in the sea | `R3D_AircraftDitchingComponent` | [[Reference: Aircraft Systems|Reference-Aircraft-Systems]] |
| Tyre smoke and screech on touchdown | `R3D_TouchdownEffectsComponent` | [[Reference: Aircraft Systems|Reference-Aircraft-Systems]] |
| Ejection seats, parachute cut-away | `R3D_EjectionSeatComponent`, `R3D_EjectAction` | [[Aircraft Equipment|Guide-Aircraft-Equipment#ejection-seats]] |
| Rain on the windscreen, wipers | `R3D_WindshieldRainComponent`, `R3D_WiperModeAction` | [[Aircraft Equipment|Guide-Aircraft-Equipment#windshield-rain-and-wipers]] |
| Exhaust heat haze | `R3D_ExhaustHeatComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#exhaust-heat-haze]] |
| Pilot's weight panel with takeoff limits per airfield | `R3D_WeightCounterComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#weight-counter-panel]] |
| g limit with warning and damage | `R3D_AircraftOverstressComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#g-limit-overstress]] |
| Weapon racks with more than 8 slots in multiplayer | `R3D_RackSlotSyncComponent` | [[Aircraft Equipment|Guide-Aircraft-Equipment#weapon-rack-slots-in-multiplayer]] |
| Jet or propeller sound | `R3D_JetEngineAudioComponent`, `R3D_PropellerAudioComponent`: they set the signals your `.acp` reads and hold no sounds. Give the jet one its `m_sPrefix`, and the propeller one an entry in `m_aProps` for each propeller | [docs/AIRCRAFT_SETUP.md](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/docs/AIRCRAFT_SETUP.md) |
| Moving needles | `R3D_InstrumentSignalsComponent`: entries in `m_aNeedles` take a value of the flight data (`IAS`, `ALT`, `RPM1` …) or `signal:<name>` | same |
| Panel lamps that glow | `R3D_PanelLampsComponent`: lamp groups that follow power, gear, engines, damage or a signal | same |
| Separate visual parts hidden on the wreck and far away | `R3D_PartsVisibilityComponent` | same |
| Supply flights, air drops, World Editor air missions | an `R3D_AirResupplyAircraft` catalog entry ([7](#7-shared-systems-server-and-texts)) | [[Air Operations|Guide-Air-Operations]] |
| More detailed flight model (thrust lapse, propellers, ground effect, inertia, load balance) | opt-in settings on existing components | [[Flight Model Options|Guide-Flight-Model-Options]] |
| No hitch when the aircraft first appears | a `modded class R3D_Preload` in your mod (a script, not a component) | [Preloading](#preloading-no-hitch-when-the-aircraft-first-appears) below |

### Walking inside the aircraft

Soldiers can stand and walk in a moving aircraft's cargo bay. Core switches this on for every vehicle built on `Wheeled_Base`, as Core's base airplanes are, by collider name. Name the colliders soldiers stand on:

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

## 7. Shared systems, server and texts

**Join in without replacing Core's files.** Each of these is a `modded class` in your mod that calls `super`, so the lists of several mods add up:

| To | Mod | Add |
| --- | --- | --- |
| fly supplies and drops | `R3D_AirResupplyCatalog.CollectConfigs` | a config of class `R3D_AirResupplyAircraft` |
| take air support requests | `R3D_AirSupportCatalog.CollectConfigs` | a config of class `R3D_AirSupportAircraft` |
| give a faction of your own air drops | `R3D_AirDropCatalog.Collect` | `new R3D_AirDropFaction("KEY", squad prefab, pallet prefab)` |
| avoid the hitch when it first appears | `R3D_Preload.CollectPrefabs` | the aircraft's prefab, not each paint |

In the `R3D_AirResupplyAircraft` config, switch off what the aircraft does not do: `m_bLandsSupplies`, `m_bDropsSupplies`, `m_bDropsTroops`. All are on by default.

**Actions of your own.** Ask `R3D_CrewAccess.WhyNot(aircraft, user, role)` where the action is shown, and again on the server before it happens. Never trust a value sent by a player's machine. Send a reliable call when something changes, not every tick.

**Things players only see or hear** need no network messages. Derive the component from `R3D_AircraftFrameComponent`: a plain `ScriptComponent` gets no frames where the aircraft belongs to someone else.

**Parked aircraft sleep** after 5 seconds, and an aircraft with no player within 1.5 km sends 5 updates a second. You don't need to set anything for this.

**Texts.** Core's action texts are keys (`#R3D-UI_…`) in `Language/R3DCORE_localization.st`. Give your mod a table of its own. A ramp state's `Name` is what scripts call it and must stay as it is; `DisplayName` is what players read.

## 8. Check it

1. **Workbench compiles** the scripts and the prefab loads without errors in the log.
2. **On the ground:** power, APU, engines start; the props or fans turn; it taxis and steers; the brakes hold.
3. **Take-off:** full throttle on a long runway. It should rotate with the stick back and lift off near its real rotation speed. If it can't rotate, the centre of mass is too far forward or the tail makes too little lift; see [[Tutorial: Flight Model|Tutorial-Flight-Model]].
4. **In the air:** it trims to level flight with the elevator near neutral, turns and lands.
5. **Multiplayer:** a dedicated server plus a client. Fly as the client, then ride along as a passenger while someone else flies, then swap. Look at gear, flaps, sounds and needles from both seats. See [[Multiplayer|Multiplayer]].

## Loading several aircraft mods

Several R3D aircraft mods can be loaded together, as long as each one keeps to its own files:

- **Don't override `Character_Base` or any other vanilla or Core prefab or config** to add your aircraft. Overrides from different mods can undo each other. Bay walking already works through the collider names above.
- **Adding to a shared list** (e.g. the game master's placeable prefabs in `EditorModeEdit.et`): add your own entry with its own new ID, and leave the other entries alone. The engine merges entries from every mod by ID.
- Keep your aircraft's tuning (wings, curves, engines, offsets, weapons) in your aircraft's prefab, not in Core.

## Common problems

| Symptom | Likely cause |
| --- | --- |
| Jumps back in fast flight when a player flies it | `m_fMaxOwnerSpeed` is lower than the aircraft's real top speed |
| Two of the same component, or your setting has no effect | The base's component was repeated with a new id instead of the same one |
| No propeller sound | `m_fMinRPM` or `m_fMaxRPM` is 0 |
| Falls through the ground | No `UCX_VS_*` (VehicleSimple) colliders, or a collider import failed and lost its layer |
| Can't rotate on take-off | Centre of mass too far forward; thrust line high above the wheels; tail too weak (split tailplane, no incidence) |
| Elevator held right back to fly level | No tail incidence; wing incidence put in twist instead of the lift curve |
| Won't steer on the ground, nose wheel floats | Automatic inertia too large: set `InertiaOverride` |
| `PropPitch<n>` never appears | `m_fFeatherPitch` is 0: blade pitch is off |
| Doors, ramp or props don't move | Part animation not in the simulation's `VehicleAnimation` block; new bone missing from the `.agr` |
| A collider stays put while its part moves | Collider skinned instead of bone-parented, or the anim node lacks `TagItemUpdateColliders` |
| Fans or props spin from engine 1 only | Signal names are per engine: `IntakeRotation1`, `IntakeRotation2`… |
| Soldiers slide out of the bay | Floor collider not named as in [Walking inside the aircraft](#walking-inside-the-aircraft), or the prefab isn't built on one of Core's base airplanes |
