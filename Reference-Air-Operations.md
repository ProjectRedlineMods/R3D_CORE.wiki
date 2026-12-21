# Air operations

AI-flown air missions built in the World Editor (waypoints and actions such as take-off, orbit, paradrop, attack and landing), airfield and runway data for AI taxi, the VF-17 panel air drop requests and the resupply flights. See [[Air Missions, Air Drops and Resupply|Guide-Air-Operations]].

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_AirAction_Attack](#r3d_airaction_attack), [R3D_AirDropSettings](#r3d_airdropsettings), [R3D_AirDropSystem](#r3d_airdropsystem), [R3D_AirDropFlight](#r3d_airdropflight), [R3D_AirAction](#r3d_airaction), [R3D_AirAction_SetSpeed](#r3d_airaction_setspeed), [R3D_AirAction_SetFlaps](#r3d_airaction_setflaps), [R3D_AirAction_SetRamp](#r3d_airaction_setramp), [R3D_AirAction_Orbit](#r3d_airaction_orbit), [R3D_AirAction_Wait](#r3d_airaction_wait), [R3D_AirAction_JumpLight](#r3d_airaction_jumplight), [R3D_AirAction_DropCargo](#r3d_airaction_dropcargo), [R3D_AirAction_Paradrop](#r3d_airaction_paradrop), [R3D_AirAction_Land](#r3d_airaction_land), [R3D_AirAction_Taxi](#r3d_airaction_taxi), [R3D_AirAction_Takeoff](#r3d_airaction_takeoff), [R3D_AirAction_Notify](#r3d_airaction_notify), [R3D_AirAction_Despawn](#r3d_airaction_despawn), [R3D_AirWaypoint](#r3d_airwaypoint), [R3D_AirMissionEntity](#r3d_airmissionentity), [R3D_AirMissionRun](#r3d_airmissionrun), [R3D_AirResupplyBuildables](#r3d_airresupplybuildables), [R3D_NoBoarding](#r3d_noboarding), [R3D_AirResupplyAircraft](#r3d_airresupplyaircraft), [R3D_AirResupplyCatalog](#r3d_airresupplycatalog), [R3D_AirResupplySettings](#r3d_airresupplysettings), [R3D_AirResupplyStationComponent](#r3d_airresupplystationcomponent), [R3D_AirResupplySystem](#r3d_airresupplysystem), [R3D_AirResupplyFlight](#r3d_airresupplyflight), [R3D_AirResupplyOpenAction](#r3d_airresupplyopenaction), [R3D_AirResupplyDialog](#r3d_airresupplydialog), [R3D_AircraftLandingProfile](#r3d_aircraftlandingprofile), [R3D_AirfieldBuilder](#r3d_airfieldbuilder), [R3D_AirfieldRunway](#r3d_airfieldrunway), [R3D_AirfieldTaxiNode](#r3d_airfieldtaxinode), [R3D_AirfieldSpot](#r3d_airfieldspot), [R3D_AirfieldPavedArea](#r3d_airfieldpavedarea), [R3D_AirfieldPavedLane](#r3d_airfieldpavedlane), [R3D_AirfieldData](#r3d_airfielddata), [R3D_AirfieldList](#r3d_airfieldlist), [R3D_Airfields](#r3d_airfields), [R3D_AirfieldExport](#r3d_airfieldexport), [R3D_AirfieldMarkerEntity](#r3d_airfieldmarkerentity), [R3D_CargoOffloadComponent](#r3d_cargooffloadcomponent), [R3D_CargoOffloadLeftovers](#r3d_cargooffloadleftovers), [R3D_GunSolution](#r3d_gunsolution), [R3D_GunImpactTracker](#r3d_gunimpacttracker), [R3D_ScenarioFrameworkActionStartAirMission](#r3d_scenarioframeworkactionstartairmission), [R3D_VF17PanelComponent](#r3d_vf17panelcomponent), [R3D_RequestAirDropAction](#r3d_requestairdropaction), [R3D_LayOutVF17PanelAction](#r3d_layoutvf17panelaction)

## R3D_AirAction_Attack

`class R3D_AirAction_Attack` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirAttack.c:27](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirAttack.c#L27)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eTarget` | `R3D_EAirAttackTarget` | 0 | What is attacked |
| `m_iTargetPoint` | `int` | -1 | Target point: -1 this waypoint, -2 the mission entity's position, n: waypoint n |
| `m_fSearchRadius` | `float` | 400 | Search radius around the target point for a target, metres |
| `m_iWeaponGroup` | `int` | 0 | Weapon group index on the aircraft's weapons rack (as listed on the rack) |
| `m_eWeapon` | `R3D_EAirAttackWeapon` | 0 | How the weapon group is fired |
| `m_iPasses` | `int` | 1 | Passes |
| `m_fHeading` | `float` | -1 | Attack heading, degrees (-1: from the previous waypoint) |
| `m_fRollInDistance` | `float` | 4000 | Roll-in: distance from the target the dive starts, metres |
| `m_fRollInHeight` | `float` | 1600 | Roll-in: height above the target, metres (keep the line under the autopilot's 30 deg dive) |
| `m_fFloor` | `float` | 200 | Pull-out floor above the ground, metres |
| `m_fSpeedKmh` | `float` | 0 | Speed in the dive, km/h (0: the mission's speed) |
| `m_fAimTolerance` | `float` | 4 | Aimed when the flight path is within this many degrees of the target |
| `m_fFireRadius` | `float` | 100 | Trigger held: fire while the nose line meets the ground within this many metres of the aim point |
| `m_fFireMax` | `float` | 2400 | Firing window: farthest slant range, metres (single press: the release range) |
| `m_fFireMin` | `float` | 600 | Firing window: nearest slant range, metres (trigger held) |
| `m_fMinBurst` | `float` | 2.5 | Trigger held: once firing starts, keep the burst going at least this many seconds (suppression) |
| `m_fSpread` | `float` | 25 | Spread: each pass aims at a random spot this far from the target, metres (an assist, not a guaranteed hit) |
| `m_fFriendlyGuard` | `float` | 150 | Hold fire when a friendly is this close to the target, metres (0: no check) |
| `m_fTimeout` | `float` | 420 | Give up after this many seconds per pass |
| `m_sMissileGroup` | `string` | AGM-65 | Vehicles: weapon group (name contains this) fired once a pass with the aircraft's TV seeker locked on the vehicle; empty: the gun only |
| `m_iMissiles` | `int` | 2 | Most missiles fired in this attack |
| `m_fMissileMax` | `float` | 5000 | Missiles: lock and fire from this slant range in, metres |
| `m_fMissileMin` | `float` | 1500 | Missiles: not closer than this, metres |
| `m_fGunSpeed` | `float` | 1013 | Trigger held: the gun's muzzle speed, m/s (its shell's InitSpeed), for where the rounds come down |
| `m_fGunDrag` | `float` | 0.000033 | Trigger held: the gun shell's AirDrag (deceleration per speed squared) |
| `m_fGunFireRadius` | `float` | 40 | Trigger held: fire while the rounds' predicted impact is within this many metres of the aim point (at most the fire radius) |

<details><summary>Script functions</summary>

- `int GetFiredPasses()`
- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `int RoundsLeft(R3D_AirMissionRun run)`: Rounds left in the selected group's first weapon (log)
- `void Check(R3D_AirMissionEntity mission, int index, notnull array<string> problems)`
- `string Describe()`

</details>

## R3D_AirDropSettings

`class R3D_AirDropSettings` · [scripts/Game/AirOps/R3D_AirDrop.c:17](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirDrop.c#L17)

Server settings. Defaults here; a server owner overrides any of them in $profile:R3D/AirDrop.json, e.g. { "cooldownSeconds": 1200, "supplies": 800 }

<details><summary>Script functions</summary>

- `void Load()`
- `ResourceName SquadFor(string factionKey)`: The faction's rifle squad for paradrops (mission makers may mod this class for other factions)

</details>

## R3D_AirDropSystem

`class R3D_AirDropSystem` : `GameSystem` · [scripts/Game/AirOps/R3D_AirDrop.c:73](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirDrop.c#L73)

<details><summary>Script functions</summary>

- `void InitInfo(WorldSystemInfo outInfo)`
- `R3D_AirDropSystem Get()`
- `void OnInit()`
- `R3D_AirDropSettings GetSettings()`
- `void SetSettings(notnull R3D_AirDropSettings settings)`: Mission makers: replace the settings (server)
- `void RegisterPanel(R3D_VF17PanelComponent p)`
- `void UnregisterPanel(R3D_VF17PanelComponent p)`
- `void OnUpdatePoint(WorldUpdatePointArgs args)`
- `string Key(string factionKey, R3D_EAirDropKind kind)`
- `string KindName(R3D_EAirDropKind kind)`
- `WorldTimestamp GetReadyAt(string factionKey, R3D_EAirDropKind kind)`
- `bool HasFlightTo(R3D_VF17PanelComponent panel)`: A flight on its way to (or over) this panel
- `R3D_AirDropFlight FindFlight(string factionKey, R3D_EAirDropKind kind)`
- `R3D_AirResupplyAircraft PickAircraft(string factionKey)`: The best drop aircraft for a faction: a resupply catalog aircraft that can drop (R3D_ParatroopDropComponent)
- `bool CanDrop(ResourceName prefab)`: The prefab has the drop component (looked up in its prefab data once)
- `string FactionBlocked(string factionKey, R3D_EAirDropKind kind)`: Server: why a faction cannot have a drop of this kind now, apart from the caller ("" if it can). Cooldowns are left to the panel, which shows the time left (GetReadyAt).
- `string Request(int playerId, R3D_VF17PanelComponent panel, R3D_EAirDropKind kind)`: Server: a player asks for a drop at a panel. "" when ordered, else why not.
- `bool NotifyFaction(Faction faction, string text, int requesterId = 0)`: Returns whether the requester was among the recipients.
- `string Grid(vector p)`

</details>

## R3D_AirDropFlight

`class R3D_AirDropFlight` · [scripts/Game/AirOps/R3D_AirDrop.c:346](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirDrop.c#L346)

One drop flight (server)

<details><summary>Script functions</summary>

- `R3D_VF17PanelComponent GetPanel()`
- `IEntity GetAircraft()`
- `bool IsInbound()`: Still on the way to the panel (nothing dropped yet)
- `string Start(R3D_AirDropSystem sys, int playerId, string factionKey, R3D_EAirDropKind kind, R3D_VF17PanelComponent panel, R3D_AirResupplyAircraft def)`
- `bool Tick(R3D_AirDropSystem sys, float now)`: Twice a second; false when the flight is over (the system then calls Cleanup)
- `Faction GetFaction()`
- `bool IsOver()`
- `void Cleanup()`: The flight is over: the aircraft and its crew go; a pallet still in its hold goes with it

</details>

## R3D_AirAction

`class R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:24](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L24)

One step a mission does at a waypoint. Begin runs once; Update is called every tick until it returns true. Subclasses are picked from a dropdown in the waypoint's action list (BaseContainerProps).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sNote` | `string` |  | Note shown in the editor |

<details><summary>Script functions</summary>

- `bool Update(R3D_AirMissionRun run)`
- `string Describe()`: Short text for the waypoint label in the World Editor
- `float WantsStraightRun()`: The drop run, attack run and the like: the leg into this waypoint should be straight and long enough

</details>

## R3D_AirAction_SetSpeed

`class R3D_AirAction_SetSpeed` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:54](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L54)

Fly the following legs at this speed (until another speed is set or a waypoint sets its own)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fKmh` | `float` | 300 | Speed, km/h |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_SetFlaps

`class R3D_AirAction_SetFlaps` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:74](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L74)

Flap lever (0 up, 1 full)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fLever` | `float` | 0.5 | Flap lever: 0 up, 1 full |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_SetRamp

`class R3D_AirAction_SetRamp` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:94](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L94)

Cargo ramp to a state of its R3D_ToggleAircraftRampAction (open or closed state of the aircraft's catalog entry when the name is empty); waits while it moves

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_bOpen` | `bool` | 1 | Open (else closed) |
| `m_sState` | `string` |  | Ramp state name (R3D_RampState Name); empty: the aircraft's open / closed state |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_Orbit

`class R3D_AirAction_Orbit` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:135](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L135)

Circle the waypoint for a time

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fSeconds` | `float` | 120 | Seconds |
| `m_fRadius` | `float` | 0 | Radius, metres (0: twice the turning radius at the speed) |
| `m_bRight` | `bool` | 0 | Turn right (clockwise seen from above) |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_Wait

`class R3D_AirAction_Wait` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:174](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L174)

Hold the present heading and altitude for a time

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fSeconds` | `float` | 30 | Seconds |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_JumpLight

`class R3D_AirAction_JumpLight` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:203](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L203)

Jump light (R3D_ParatroopDropComponent): GREEN starts the stick of whoever is aboard as passengers

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eLight` | `R3D_EJumpLight` | 1 | Light |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_DropCargo

`class R3D_AirAction_DropCargo` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:222](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L222)

Release the cargo in the hold (R3D_AircraftCargoComponent) on its parachutes

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `float WantsStraightRun()`
- `string Describe()`

</details>

## R3D_AirAction_Paradrop

`class R3D_AirAction_Paradrop` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:252](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L252)

Every passenger jumps (the stick goes on the green light); done when the last is out (or after 30 s)

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `float WantsStraightRun()`
- `string Describe()`

</details>

## R3D_AirAction_Land

`class R3D_AirAction_Land` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:287](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L287)

Land on an airfield's runway (R3D_Airfields) and stop on it

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sAirfield` | `string` | Arland | Airfield name |
| `m_sRunway` | `string` |  | Runway name (empty: the first) |
| `m_fTimeout` | `float` | 900 | Give up (and go on with the mission) after this many seconds |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `void Check(R3D_AirMissionEntity mission, int index, notnull array<string> problems)`
- `string Describe()`

</details>

## R3D_AirAction_Taxi

`class R3D_AirAction_Taxi` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:371](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L371)

On the ground: taxi to an airfield taxi node (R3D_AirfieldTaxiNode name, e.g. the dump or parking)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sAirfield` | `string` | Arland | Airfield name |
| `m_sNode` | `string` |  | Taxi node or airfield spot name (e.g. Supply dump) |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_Takeoff

`class R3D_AirAction_Takeoff` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:421](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L421)

Take off from an airfield's runway (from the ground; climbs out and holds the runway heading)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sAirfield` | `string` | Arland | Airfield name |
| `m_sRunway` | `string` |  | Runway name (empty: the first) |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `bool Update(R3D_AirMissionRun run)`
- `void Check(R3D_AirMissionEntity mission, int index, notnull array<string> problems)`
- `string Describe()`

</details>

## R3D_AirAction_Notify

`class R3D_AirAction_Notify` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:494](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L494)

A message to every player of a faction

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sFaction` | `string` |  | Faction key (empty: the mission's faction) |
| `m_sText` | `string` |  | Text |

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirAction_Despawn

`class R3D_AirAction_Despawn` : `R3D_AirAction` · [scripts/Game/AirOps/R3D_AirMission.c:526](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L526)

The aircraft and its crew are removed; the mission ends

<details><summary>Script functions</summary>

- `void Begin(R3D_AirMissionRun run)`
- `string Describe()`

</details>

## R3D_AirWaypoint

`class R3D_AirWaypoint` · [scripts/Game/AirOps/R3D_AirMission.c:543](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L543)

A point on the route. The position is relative to the mission entity (moved with it; a gizmo per point in the World Editor); its y is not used: the altitude is m_fAltitude above the ground (AGL) or above sea level (ASL).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` |  | Name (labels and the log) |
| `m_vPosition` | `vector` | 0 0 0 | Position relative to the mission entity (y not used) |
| `m_fAltitude` | `float` | 300 | Altitude, metres |
| `m_eAltRef` | `R3D_EAirAltRef` | 0 | Altitude measured from |
| `m_fSpeedKmh` | `float` | 0 | Speed on the leg to this point, km/h (0: the mission's speed now) |
| `m_aActions` | `array<ref R3D_AirAction>` |  | Done in order on arrival |

## R3D_AirMissionEntity

`class R3D_AirMissionEntity` : `GenericEntity` · [scripts/Game/AirOps/R3D_AirMission.c:571](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L571)

An air mission: aircraft, crew, cargo and a route. Starts by itself at the game start or when StartMission is called (server); spawns the aircraft at the first waypoint and flies the route, doing each waypoint's actions.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sAircraft` | `ResourceName` |  | *Aircraft.* Aircraft prefab (needs R3D_AutopilotComponent), e.g. the C-130 or A-10 |
| `m_sFaction` | `string` | US | *Aircraft.* Faction key (crew, messages) |
| `m_sCrewPrefab` | `ResourceName` |  | *Aircraft.* Crew character (empty: the aircraft's air resupply catalog entry) |
| `m_sCargoPrefab` | `ResourceName` |  | *Aircraft.* Cargo loaded in the hold at the start (e.g. an airdrop pallet; empty: none) |
| `m_sTroopGroup` | `ResourceName` |  | *Aircraft.* Paratroopers: a group prefab whose members sit in the cargo seats at the start (empty: none) |
| `m_iTroops` | `int` | 8 | *Aircraft.* Paratroopers: at most this many |
| `m_fSpeedKmh` | `float` | 300 | *Flight.* Speed, km/h, until a waypoint or action sets another |
| `m_bStartOnGround` | `bool` | 0 | *Flight.* Start on the ground at the first waypoint, engines off (for a Takeoff action there); else in the air at its altitude and speed |
| `m_bDespawnAtEnd` | `bool` | 1 | *Flight.* Remove the aircraft after the last waypoint |
| `m_eStart` | `R3D_EAirMissionStart` | 0 | *Start.* Starts |
| `m_fStartDelay` | `float` | 5 | *Start.* Seconds after the world starts (GAME_START) |
| `m_fMaxSeconds` | `float` | 3600 | *Start.* Hard limit: the aircraft is removed this many seconds after the start |
| `m_fMinClearance` | `float` | 60 | *Validation.* Validation: least height above the ground on a leg, metres |
| `m_fBankDeg` | `float` | 30 | *Validation.* Validation: bank angle the turns are flown at, degrees |
| `m_fMaxClimbPct` | `float` | 10 | *Validation.* Validation: steepest climb, percent |
| `m_aWaypoints` | `array<ref R3D_AirWaypoint>` |  | *Route.* The route |

<details><summary>Script functions</summary>

- `void R3D_AirMissionEntity(IEntitySource src, IEntity parent)`
- `string StartMission()`: Server: start the mission (once at a time). "" when started, else why not.
- `R3D_AirMissionRun GetRun()`
- `int CountWaypoints()`
- `R3D_AirWaypoint GetWaypoint(int i)`
- `vector GetWaypointWorld(int i)`: A waypoint's world position, y = its altitude above sea level
- `float LegSpeed(int i, float current)`: Speed on the leg to waypoint i if the mission is at `current` before it (km/h)
- `R3D_AirfieldData FindAirfield(string name)`
- `R3D_AirfieldRunway FindRunway(string airfield, string runway)`
- `float TurnRadiusAt(float speedKmh, float bankDeg)`: Turning radius at a speed and bank (metres)
- `void Validate(notnull array<string> problems, array<bool> badLegs = null)`: The route checked the way the editor shows it: terrain clearance along the legs, turns the aircraft can make at its speed and bank, climbs, and each action's own checks. One line per problem; badLegs[i] true when the leg into waypoint i has a problem.
- `bool IsGroundPoint(int i)`: A point at or near the ground (takeoff, landing or taxi)
- `void ComputeEtas(notnull array<float> etas)`: Seconds from the start to each waypoint, flying the legs straight at their speeds (the editor's ETA)
- `string Grid(vector p)`
- `void Recheck(bool print = false)`: Re-run the checks (after an edit; the tool calls it too)
- `float LastEta()`
- `string FormatEta(float s)`
- `void StartPreview()`

</details>

## R3D_AirMissionRun

`class R3D_AirMissionRun` · [scripts/Game/AirOps/R3D_AirMission.c:1081](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirMission.c#L1081)

One flight of a mission (server): the aircraft and crew, where it is on the route and which action is running

<details><summary>Script functions</summary>

- `R3D_AirMissionEntity GetMission()`
- `IEntity GetAircraft()`
- `R3D_AutopilotComponent GetAutopilot()`
- `ADM_AirplaneInput GetInput()`
- `R3D_ParatroopDropComponent GetDrop()`
- `R3D_ToggleAircraftRampAction GetRamp()`
- `R3D_AirResupplyAircraft GetDef()`
- `int GetIndex()`
- `bool IsOver()`
- `float Now()`
- `bool OnGround()`
- `vector GetWaypointPos(int i)`
- `void Fail(string s)`: An action could not do its job: logged, and listed in m_aFailed
- `void Log(string s)`
- `string Start(R3D_AirMissionEntity mission)`
- `void Finish(string why, bool remove)`: The mission is over: the aircraft and crew are removed when `remove`

</details>

## R3D_AirResupplyBuildables

`class R3D_AirResupplyBuildables` · [scripts/Game/AirOps/R3D_AirResupplyBuilding.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyBuilding.c#L2)

The resupply radio station compositions players build in Conflict (free-roam building, one per faction)

<details><summary>Script functions</summary>

- `bool IsStation(ResourceName prefab)`
- `bool NeedsDepot()`: The server's setting (replicated through Conflict's building manager, so clients' previews agree)
- `string WhyNotAt(SCR_MilitaryBaseComponent base)`: Why the station cannot be built at this base ("" if it can): only at a base with a runway (and a supply depot)

</details>

## R3D_NoBoarding

`class R3D_NoBoarding` · [scripts/Game/AirOps/R3D_AirResupplyBuilding.c:129](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyBuilding.c#L129)

An AI-only aircraft (R3D_AutopilotComponent.SetNoBoarding, e.g. a supply flight): players cannot get in, open or close its doors, work its ramp or load cargo into it. Its own crew is seated by script and needs none of these.

<details><summary>Script functions</summary>

- `bool Blocks(IEntity actionOwner)`

</details>

## R3D_AirResupplyAircraft

`class R3D_AirResupplyAircraft` · [scripts/Game/AirOps/R3D_AirResupplyConfig.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyConfig.c#L5)

An aircraft an aircraft mod offers for airfield resupply flights. Each aircraft mod ships its own .conf of this class and adds it with a modded R3D_AirResupplyCatalog (see there), so several aircraft mods load side by side without overriding anything shared.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sPrefab` | `ResourceName` |  | Aircraft prefab (needs R3D_AutopilotComponent; R3D_AircraftMassComponent for its weight) |
| `m_sDisplayName` | `string` |  | Name players see, e.g. C-130J |
| `m_aFactions` | `array<string>` |  | Faction keys that use it (US, USSR, FIA ...); empty: every faction |
| `m_iPriority` | `int` | 0 | Higher wins when several aircraft suit one faction |
| `m_fStartSpeed` | `float` | 290 | Speed at the hot start, km/h |
| `m_fCruiseHeight` | `float` | 600 | Height above the ground on the way in and out, metres |
| `m_sCrewPrefab` | `ResourceName` |  | Character seated as its crew (empty: flown without a crew) |
| `m_iCrew` | `int` | 2 | How many crew when m_aCrewSeats is empty: pilot seats first, then the other non-cargo seats |
| `m_aCrewSeats` | `array<string>` |  | Seats the crew sit in, by compartment unique name (e.g. Pilot, Copilot, a loadmaster seat); empty: m_iCrew in the pilot seats first |
| `m_sRampSignal` | `string` |  | Signal of the cargo ramp (its R3D_ToggleAircraftRampAction), opened at the supply dump; empty: no ramp |
| `m_sRampOpenState` | `string` | Down | Ramp state (R3D_RampState Name) for offloading |
| `m_sRampClosedState` | `string` | Closed | Ramp state (R3D_RampState Name) for taxiing and flight |
| `m_fRampSeconds` | `float` | 8 | Seconds the ramp takes to move fully (its animation; the signal itself changes at once) |
| `m_fGroundTurnRadius` | `float` | 22 | Radius of its turn on the ground, metres: arriving at the supply dump from the far side, it turns 90 degrees off the taxilane so the ramp faces the dump, and back onto it after the offload |

<details><summary>Script functions</summary>

- `bool UsableBy(string factionKey)`

</details>

## R3D_AirResupplyCatalog

`class R3D_AirResupplyCatalog` · [scripts/Game/AirOps/R3D_AirResupplyConfig.c:66](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyConfig.c#L66)

The aircraft available for resupply flights. An aircraft mod adds its own: modded class R3D_AirResupplyCatalog { override void CollectConfigs(notnull array<ResourceName> configs) { super.CollectConfigs(configs); configs.Insert("{GUID}Configs/R3D/AirResupply/MyAircraft.conf"); } }

<details><summary>Script functions</summary>

- `array<ref R3D_AirResupplyAircraft> GetAll()`
- `R3D_AirResupplyAircraft FindFor(string factionKey)`: Best aircraft for a faction (highest priority), or null

</details>

## R3D_AirResupplySettings

`class R3D_AirResupplySettings` · [scripts/Game/AirOps/R3D_AirResupplyConfig.c:117](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyConfig.c#L117)

Server settings for the resupply flights. Defaults here; a server owner overrides any of them in $profile:R3D/AirResupply.json, e.g. { "cooldownSeconds": 900, "maxSupplies": 1000 }

<details><summary>Script functions</summary>

- `void Load()`

</details>

## R3D_AirResupplyStationComponent

`class R3D_AirResupplyStationComponent` : `SCR_MilitaryBaseLogicComponent` · [scripts/Game/AirOps/R3D_AirResupplyStationComponent.c:10](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyStationComponent.c#L10)

On the resupply radio station composition. Links to the Conflict base it is built in (SCR_MilitaryBaseLogicComponent) and shows players, through replicated state, whether a supply flight can be ordered, how many supplies it would bring, the time until the next one and the flight under way. Ordering goes through the player's controller (SCR_PlayerController.R3D_RequestAirResupply) to R3D_AirResupplySystem on the server, which checks everything again.

<details><summary>Script functions</summary>

- `bool IsBuilt()`: Built (not just the outline placed): vanilla compositions report it; anything else counts as built
- `void ServerRefresh(R3D_AirResupplySystem sys)`: Server: work out the state players see (every 2 s and after an order)
- `int GetSupplies()`: What players see (any machine)
- `string GetBlockedReason()`
- `string GetFlightStatus()`
- `string GetAircraftName()`
- `string GetAirfieldName()`
- `int GetMinRank()`
- `float GetCooldownLeft()`: Seconds until the next flight may be ordered (0: now)
- `string WhyNot(IEntity user)`: Why a player cannot order now ("" if they can)

</details>

## R3D_AirResupplySystem

`class R3D_AirResupplySystem` : `GameSystem` · [scripts/Game/AirOps/R3D_AirResupplySystem.c:8](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplySystem.c#L8)

Airfield resupply in Conflict: a player at an R3D_AirResupplyStationComponent (the resupply radio station built at a base with a runway) orders a supply flight; an AI-flown aircraft from R3D_AirResupplyCatalog starts in the air off the map, lands on the base's airfield, taxis to its supply dump, offloads into the base's supplies, taxis out, takes off and leaves the map, where it is removed. The player who ordered it gets the XP for supplies delivered. Server only: the flights, the cooldowns and every check live here; stations replicate what players need to see. Clients only use Get() to find their stations.

<details><summary>Script functions</summary>

- `void InitInfo(WorldSystemInfo outInfo)`
- `R3D_AirResupplySystem Get()`
- `void OnInit()`
- `void SetSettings(notnull R3D_AirResupplySettings settings)`: Mission makers: replace the settings (server)
- `R3D_AirResupplySettings GetSettings()`
- `void RegisterStation(R3D_AirResupplyStationComponent s)`
- `void UnregisterStation(R3D_AirResupplyStationComponent s)`
- `void OnUpdatePoint(WorldUpdatePointArgs args)`
- `SCR_CampaignMilitaryBaseComponent FindBase(R3D_AirResupplyStationComponent station)`: Bases and airfields The Conflict base a station belongs to, or null
- `R3D_AirfieldData FindAirfieldForBase(SCR_MilitaryBaseComponent base)`: The airfield with a landing runway within a base's area (its radius plus a margin), or null
- `R3D_AirfieldRunway PickLandingRunway(R3D_AirfieldData af, R3D_AircraftLandingProfile profile, out int maxSupplies, int want = 0)`: The runway a flight to this airfield lands on and how many supplies it can land with there: the one that takes the most, up to want (0: no limit); of those that take as many, the one whose far end is nearest the supply dump, so the landing rolls towards the dump instead of away from it
- `R3D_AirfieldSpot PickLineup(R3D_AirfieldData af)`: The line-up spot a flight takes off from: the one nearest the supply dump (shortest taxi), on a runway that allows takeoffs
- `string CheckStation(R3D_AirResupplyStationComponent station, out int supplies, out R3D_AirfieldData af, out SCR_CampaignMilitaryBaseComponent base, out R3D_AirResupplyAircraft aircraft)`: Server: why this station cannot order now ("" if it can, apart from rank and cooldown), and what a flight would bring
- `WorldTimestamp GetReadyAt(SCR_MilitaryBaseComponent base)`: Server: when the base may order again
- `R3D_AirResupplyFlight FindFlightForBase(SCR_MilitaryBaseComponent base)`
- `string RequestFlight(int playerId, R3D_AirResupplyStationComponent station)`: Server: a player asks for a supply flight at a station. Returns "" when ordered, else why not.
- `void NotifyFaction(Faction faction, string text)`: Messages Server: a popup message for every player of a faction
- `void NotifyPlayer(int playerId, string text)`: Server: a popup message for one player
- `string FormatTime(float seconds)`
- `string RankName(int rank)`

</details>

## R3D_AirResupplyFlight

`class R3D_AirResupplyFlight` · [scripts/Game/AirOps/R3D_AirResupplySystem.c:448](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplySystem.c#L448)

One supply flight (server)

<details><summary>Script functions</summary>

- `string Start(R3D_AirResupplySystem sys, int playerId, SCR_CampaignMilitaryBaseComponent base, R3D_AirfieldData af, R3D_AirResupplyAircraft def, int supplies)`: Spawn the aircraft in the air off the map on the landing runway's approach and send it in. "" or why not.
- `bool Tick(R3D_AirResupplySystem sys, float now)`: Once a second; false when the flight is over (the system then calls Cleanup)
- `void Cleanup()`: Remove the aircraft
- `IEntity GetAircraft()`
- `string Describe()`: What players see about this flight

</details>

## R3D_AirResupplyOpenAction

`class R3D_AirResupplyOpenAction` : `ScriptedUserAction` · [scripts/Game/AirOps/R3D_AirResupplyUI.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyUI.c#L2)

"Use the resupply radio" on the station: opens R3D_AirResupplyDialog for the player who uses it (local only)

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`
- `bool HasLocalEffectOnlyScript()`
- `bool CanBroadcastScript()`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`

</details>

## R3D_AirResupplyDialog

`class R3D_AirResupplyDialog` : `SCR_ConfigurableDialogUi` · [scripts/Game/AirOps/R3D_AirResupplyUI.c:57](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirResupplyUI.c#L57)

The resupply radio's menu: what a flight would bring, the time until the next one can be called in, the flight under way, and "Request supply delivery" once ready

<details><summary>Script functions</summary>

- `void R3D_AirResupplyDialog(R3D_AirResupplyStationComponent station)`
- `void OnMenuOpen(SCR_ConfigurableDialogUiPreset preset)`
- `void OnMenuUpdate(float tDelta)`
- `void OnConfirm()`

</details>

## R3D_AircraftLandingProfile

`class R3D_AircraftLandingProfile` · [scripts/Game/AirOps/R3D_AircraftLandingProfile.c:7](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AircraftLandingProfile.c#L7)

What an aircraft prefab can land with on a runway, worked out from the prefab alone (no aircraft spawned): its empty mass (RigidBody Mass), the fuel it starts with (its fuel tanks' initial state), its weight settings (R3D_AircraftMassComponent) and the landing settings of its R3D_AutopilotComponent. The heaviest landing weight is the one whose predicted stop (the autopilot's own go-around rule: touchdown after the flare float, then brakes and reverse thrust) still leaves its stop margin of runway, less a safety share, so a flight loaded to it is not sent around by its own autopilot.

<details><summary>Script functions</summary>

- `R3D_AircraftLandingProfile Get(ResourceName prefab)`: The profile of an aircraft prefab (read once, then cached); null if it is not a prefab with an autopilot
- `float PredictStop(float massKg, float runwayLength, float touchdown)`: Predicted stop, metres past the threshold, landing at a mass on a runway (the autopilot's PredictStop on short final at the approach speed for that mass)
- `float MaxLandingMass(float runwayLength, float touchdown)`: Heaviest landing weight on a runway, kg (with the safety share); 0 if not even empty
- `int MaxSupplies(float runwayLength, float touchdown)`: Most supplies a flight may bring to a runway: what the landing weight leaves after the aircraft, its fuel and crew, within its maximum payload
- `int MaxSuppliesAt(R3D_AirfieldData airfield)`: Most supplies on the best landing runway of an airfield

</details>

## R3D_AirfieldBuilder

`class R3D_AirfieldBuilder` · [scripts/Game/AirOps/R3D_AirfieldBuilder.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldBuilder.c#L9)

Builds R3D_AirfieldData from the airfield markers placed in the world (R3D_AirfieldMarkerEntity): - RUNWAY outline: the runway both ways (thresholds at the ends of its long axis, named by heading: 07 / 25), its centreline as taxi nodes (each end, and where turnoffs join), a line-up spot near each end; - TOUCHDOWN_ZONE: the touchdown aim point of the runway end it lies toward; - TAXILANE and TURNOFF lines: taxi nodes on their points, linked along them; lines meet where their points are close, or where one ends on another; a turnoff's end on the runway joins the runway centreline; - APRON outline: a spot (parking or supply dump) on the taxi node inside it nearest its middle. Runways, aprons and the lanes' widths make the airfield's paved area (R3D_AirfieldData.IsPaved).

<details><summary>Script functions</summary>

- `array<ref R3D_AirfieldData> BuildAll(array<R3D_AirfieldMarkerEntity> markers)`: One airfield per marker airfield name
- `R3D_AirfieldData Build(string name, notnull array<R3D_AirfieldMarkerEntity> markers)`
- `vector Centroid(array<vector> pts)`

</details>

## R3D_AirfieldRunway

`class R3D_AirfieldRunway` · [scripts/Game/AirOps/R3D_AirfieldData.c:3](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L3)

A runway in one landing / takeoff direction (a strip used both ways is two of these, one per end)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` | 07 | Runway name (its heading in tens of degrees: 07, 25) |
| `m_vThreshold` | `vector` | 0 0 0 | Threshold: where the usable runway starts in this direction, on the centreline (height is ignored: the ground there is used) |
| `m_fHeading` | `float` | 0 | Direction of travel from the threshold, degrees (landing and takeoff) |
| `m_fLength` | `float` | 1000 | Usable length from the threshold, metres |
| `m_fWidth` | `float` | 40 | Paved width, metres |
| `m_bLanding` | `bool` | 1 | Aircraft land in this direction |
| `m_bTakeoff` | `bool` | 1 | Aircraft take off in this direction |
| `m_fTouchdownAlong` | `float` | 0 | Touchdown aim point, metres past the threshold (0: the aircraft's own) |
| `m_sPrimaryTurnoff` | `string` |  | Primary turnoff after landing in this direction: the taxi node on the centreline where it leaves the runway. Empty: the taxi network decides |
| `m_sSecondaryTurnoff` | `string` |  | Secondary turnoff: taken when the aircraft rolls past the primary one, or is too fast to make it. Past both it turns round at the runway's end |

<details><summary>Script functions</summary>

- `vector GetDir()`: Unit vector along the runway (direction of travel), horizontal
- `vector GetThreshold(BaseWorld world)`: Threshold with its height set to the ground there
- `vector GetPoint(float along, float left = 0)`: Point on the runway: along metres past the threshold, left metres left of the centreline (height 0)
- `void ToRunway(vector pos, out float along, out float right)`: Metres past the threshold along the centreline, and to the right of it, of a world position
- `bool Contains(vector pos)`: A position is on the paved runway

</details>

## R3D_AirfieldTaxiNode

`class R3D_AirfieldTaxiNode` · [scripts/Game/AirOps/R3D_AirfieldData.c:82](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L82)

A point of the airfield's taxi network, linked by name to the points an aircraft can taxi to straight from it

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` |  | Unique name |
| `m_vPosition` | `vector` | 0 0 0 | Position on the taxiway or runway centreline (height is ignored) |
| `m_aLinks` | `array<string>` |  | Points reachable in a straight line from here (links work both ways, so naming one end is enough) |

## R3D_AirfieldSpot

`class R3D_AirfieldSpot` · [scripts/Game/AirOps/R3D_AirfieldData.c:103](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L103)

A named place on the airfield, at a taxi node

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` |  | Name |
| `m_eType` | `R3D_EAirfieldSpot` | 0 | What it is for |
| `m_sNode` | `string` |  | Taxi node the aircraft stops on |
| `m_sRunway` | `string` |  | RUNWAY_HOLD: the runway (name) it lines up on |

## R3D_AirfieldPavedArea

`class R3D_AirfieldPavedArea` · [scripts/Game/AirOps/R3D_AirfieldData.c:120](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L120)

One airfield: its runways, taxi network and named spots. One .conf per airfield, listed in R3D_Airfields.conf.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aOutline` | `array<vector>` |  | Outline points, world (height ignored) |

## R3D_AirfieldPavedLane

`class R3D_AirfieldPavedLane` · [scripts/Game/AirOps/R3D_AirfieldData.c:127](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L127)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vA` | `vector` | 0 0 0 | One end of the centreline, world |
| `m_vB` | `vector` | 0 0 0 | Other end, world |
| `m_fWidth` | `float` | 20 | Paved width, metres |

## R3D_AirfieldData

`class R3D_AirfieldData` · [scripts/Game/AirOps/R3D_AirfieldData.c:139](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L139)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` |  | Airfield name |
| `m_aWorlds` | `array<string>` |  | The airfield is used in worlds whose file path contains one of these (case ignored), e.g. Arland |
| `m_aRunways` | `array<ref R3D_AirfieldRunway>` |  |  |
| `m_aTaxiNodes` | `array<ref R3D_AirfieldTaxiNode>` |  |  |
| `m_aSpots` | `array<ref R3D_AirfieldSpot>` |  |  |
| `m_fPatternHeight` | `float` | 300 | Circuit height above the runway, metres |
| `m_aPaved` | `array<ref R3D_AirfieldPavedArea>` |  | Paved outlines (runways, aprons), world XZ |
| `m_aLanes` | `array<ref R3D_AirfieldPavedLane>` |  | Paved lanes (taxilanes, turnoffs): centreline segments with their width |

<details><summary>Script functions</summary>

- `void AddPavedArea(notnull array<vector> outline)`
- `void AddPavedLane(vector a, vector b, float width)`
- `bool HasPavedAreas()`: The airfield knows where its paved ground is (built from markers, or saved with them)
- `bool IsPaved(vector pos, float margin = 0)`: A position is on the runway, an apron, or within a taxilane's or turnoff's width (with margin metres to spare)
- `bool IsPavedLine(vector a, vector b, float margin = 0)`: Every point of the straight line a-b (every 2 m) is paved
- `bool InsideXZ(vector p, notnull array<vector> poly)`
- `float DistanceToSegmentXZ(vector p, vector a, vector b)`
- `R3D_AirfieldRunway FindRunway(string name)`
- `R3D_AirfieldRunway FindRunwayAt(vector threshold, float heading)`: The runway an aircraft is landing on, by its threshold and heading
- `bool FindTurnoffPath(notnull R3D_AirfieldRunway runway, string turnoff, vector pos, float minAhead, string targetNode, notnull array<vector> path, out bool tooClose)`: Taxi path off the runway after a landing, by one of its turnoffs: along the centreline to the turnoff, then through the network to the target node. False when the turnoff is not set, lies behind or closer than minAhead metres, or the way on from it leads back along the runway. tooClose: it is closer than that, or just passed.
- `R3D_AirfieldSpot FindSpot(string name)`
- `R3D_AirfieldSpot FindSpotOfType(R3D_EAirfieldSpot type, string runway = "")`: First spot of a type (for a RUNWAY_HOLD, optionally on that runway)
- `int FindNode(string name)`
- `vector GetNodePosition(string name)`
- `bool FindTaxiPathFacing(vector from, vector forward, string targetNode, notnull array<vector> path)`: Taxi path that joins the network at a node ahead of the nose, reached straight over paved ground, and does not double back there: the shortest such way (an aircraft that has just turned back on the runway, with the nearest nodes behind it). False: there is none.
- `bool FindTaxiPathAhead(vector from, vector forward, string targetNode, notnull array<vector> path)`: Taxi path to a node that starts ahead of the nose and does not come back past where the aircraft stands: the long way round, for an aircraft on the network (within 15 m of a node) that has no room to turn. False: no such way.
- `bool FindTaxiPath(vector from, vector forward, string targetNode, notnull array<vector> path)`: Taxi path from a position to a node: the nearby node to join at (one ahead of the nose costs less than one behind it, which would need a turn on the spot), then the shortest way through the network. The path is a list of points (height 0) ending on the target node; the aircraft's own position is not in it.
- `bool IsPavedClear(vector a, vector b, float clearance)`: The line a-b and the lines clearance metres either side of it are paved

</details>

## R3D_AirfieldList

`class R3D_AirfieldList` · [scripts/Game/AirOps/R3D_AirfieldData.c:664](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L664)

The list of airfield files (Configs/Airfields/R3D_Airfields.conf). A map mod adds its airfields by overriding this list with its own entries added, or from script with R3D_Airfields.Register.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aAirfields` | `array<ResourceName>` |  | Airfield configs (R3D_AirfieldData) |

## R3D_Airfields

`class R3D_Airfields` · [scripts/Game/AirOps/R3D_AirfieldData.c:671](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L671)

Airfields of the world being played, loaded once

<details><summary>Script functions</summary>

- `array<ref R3D_AirfieldData> GetAll()`: Airfields of the current world: the configs listed in R3D_Airfields.conf, those registered from script, and those built from airfield markers placed in the world (R3D_AirfieldMarkerEntity), which replace a config or registered airfield of the same name
- `void Register(R3D_AirfieldData airfield)`: Add an airfield from script (a mission or map mod), for this world
- `void MarkersChanged()`: Airfield markers came or went: rebuild on the next query
- `R3D_AirfieldData Find(string name)`
- `R3D_AirfieldData FindNearest(vector pos)`: Airfield with a runway threshold closest to a position

</details>

## R3D_AirfieldExport

`class R3D_AirfieldExport` · [scripts/Game/AirOps/R3D_AirfieldData.c:817](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldData.c#L817)

Writes an airfield (e.g. one built from markers placed in a world) as R3D_AirfieldData config text, paved ground included, so a map's airfield can ship as a config for worlds that do not have the markers (R3D_Airfields.conf).

<details><summary>Script functions</summary>

- `string N(float v)`
- `string Q(string s)`: A name for inside quotes (a quote would end the string)
- `string V(vector v)`
- `string ToConfigText(notnull R3D_AirfieldData a)`
- `bool Write(notnull R3D_AirfieldData a, string path)`: Write it to a file, e.g. "$profile:R3D/Arland.conf"; false if the file cannot be written

</details>

## R3D_AirfieldMarkerEntity

`class R3D_AirfieldMarkerEntity` : `GenericEntity` · [scripts/Game/AirOps/R3D_AirfieldMarkerEntity.c:19](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_AirfieldMarkerEntity.c#L19)

Airfield layout marker. It is placed as the child of a polyline shape (the shape's points are the outline or the centreline), the way vanilla generators sit on their shapes; the World Editor tool "R3D Airfield Markers" creates both. At game start R3D_Airfields builds the airfield's runways, taxi network, spots and paved areas from the markers carrying the same airfield name (they replace a config of that name).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eType` | `R3D_EAirfieldMarker` | 0 | *Airfield.* What the shape outlines |
| `m_sAirfield` | `string` |  | *Airfield.* Airfield name: every marker of one airfield carries the same name |
| `m_sName` | `string` |  | *Airfield.* Name of this piece (optional; used in logs and node names) |
| `m_fWidth` | `float` | 20 | *Airfield.* TAXILANE, TURNOFF: paved width, metres |
| `m_eSpot` | `R3D_EAirfieldSpot` | 0 | *Airfield.* APRON: what aircraft stop there for |

<details><summary>Script functions</summary>

- `void R3D_AirfieldMarkerEntity(IEntitySource src, IEntity parent)`
- `array<R3D_AirfieldMarkerEntity> GetMarkers()`: Markers in the world
- `bool GetWorldPoints(notnull array<vector> points)`: The parent shape's points, in world space (empty without a parent shape)
- `string GetLabel()`: A label for logs

</details>

## R3D_CargoOffloadComponent

`class R3D_CargoOffloadComponent` : `ScriptGameComponent` · [scripts/Game/AirOps/R3D_CargoOffloadComponent.c:11](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_CargoOffloadComponent.c#L11)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sPalletPrefab` | `ResourceName` |  | Prop shown as one pallet of cargo (visual only: spawned locally, physics removed) |
| `m_aSlots` | `array<vector>` |  | Pallet slots on the bay floor, aircraft model space (first is offloaded first: put the aftmost first) |
| `m_vRampTop` | `vector` | 0 0.9 -12.5 | Top of the ramp (hinge), on the floor, aircraft model space |
| `m_vRampFoot` | `vector` | 0 0 -16.5 | Foot of the lowered ramp, aircraft model space (height is taken from the ground) |
| `m_aDropSpots` | `array<vector>` |  | Where pallets are set down, aircraft model space (height from the ground); used in turn |
| `m_fPalletSeconds` | `float` | 6 | Seconds one pallet takes from its slot to where it is set down |
| `m_fLingerSeconds` | `float` | 180 | Seconds the set-down pallets stay before they are removed |
| `m_iSuppliesPerPallet` | `int` | 250 | Supplies one pallet stands for |
| `m_vInsideMin` | `vector` | -2 0 -17 | Inside of the aircraft for finding players on board: low corner, aircraft model space (ramp included) |
| `m_vInsideMax` | `vector` | 2 4 12 | Inside of the aircraft: high corner, aircraft model space |
| `m_vClearSpot` | `vector` | 0 0 -24 | Clear spot on the ground where players found on board are put before the ramp closes, aircraft model space |

<details><summary>Script functions</summary>

- `void StartOffload(int pallets, float interval)`: Server: start offloading `pallets` pallets, one every `interval` seconds, from now
- `int GetSuppliesPerPallet()`
- `bool IsInside(vector world)`: A world point is inside (or on the ramp of) the aircraft
- `vector GetClearSpot()`: The clear spot behind the aircraft, on the ground
- `void StopOffload()`: Server: stop the offload now (e.g. the base was lost): pallets already set down stay, the rest vanish
- `int SlotCount()`: Most pallets this aircraft can show
- `float PalletDownAt(int i)`: Seconds after the start at which pallet i is set down
- `float Duration(int pallets, float interval)`: Seconds from the start until the last pallet is set down
- `int GetShownCount()`: Pallets in the current (or last) offload Pallets this machine is moving right now (local props; once all are set down they are handed to the leftovers and no longer counted here)
- `int GetPalletCount()`
- `float GetPalletSeconds()`

</details>

## R3D_CargoOffloadLeftovers

`class R3D_CargoOffloadLeftovers` · [scripts/Game/AirOps/R3D_CargoOffloadComponent.c:305](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_CargoOffloadComponent.c#L305)

Pallets set down by R3D_CargoOffloadComponent: kept for a while after the aircraft has left, then removed

<details><summary>Script functions</summary>

- `void Keep(array<IEntity> props, float seconds)`
- `void Sweep()`
- `void NoPhysics(IEntity e)`: A visual-only prop: no collisions (the aircraft taxis past it, players walk through it)

</details>

## R3D_GunSolution

`class R3D_GunSolution` · [scripts/Game/AirOps/R3D_GunSolution.c:4](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_GunSolution.c#L4)

Arma Reforger (Enfusion) - R3D air missions: where a fixed gun's round fired now comes down, and where the rounds actually came down (R3D_AirAction_Attack, trigger held). Server only.

<details><summary>Script functions</summary>

- `bool Muzzle(IEntity aircraft, out vector pos, out vector dir)`: The selected weapon group's first weapon on the aircraft's rack: its muzzle position and barrel axis, world space
- `IEntity Weapon(IEntity aircraft)`
- `vector PredictImpact(vector p, vector v, float drag, float groundY, out float tof)`: Where a round from p with velocity v comes down to the height groundY: gravity and air drag (deceleration drag * speed^2, as the shell's AirDrag), 20 ms steps, at most 8 s. tof: its time of flight (-1: not down)

</details>

## R3D_GunImpactTracker

`class R3D_GunImpactTracker` · [scripts/Game/AirOps/R3D_GunSolution.c:59](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_GunSolution.c#L59)

Follows some of the rounds the aircraft fires (every m_iEvery-th new round seen near it) to where they stop, and compares that with the aim point and with the impact predicted at the shot (per pass: how far off the rounds came down). The autopilot fires the rack directly, with no character shot event, so new rounds are found by a sphere query around the aircraft each frame while the trigger is held.

<details><summary>Script functions</summary>

- `void Start(IEntity aircraft)`
- `void NewPass()`: A new pass: rounds still followed from the last one (spent, ricocheting far) are dropped
- `void Stop()`
- `void Frame()`
- `string Report(vector aim, vector dir)`

</details>

## R3D_ScenarioFrameworkActionStartAirMission

`class R3D_ScenarioFrameworkActionStartAirMission` : `SCR_ScenarioFrameworkActionBase` · [scripts/Game/AirOps/R3D_ScenarioFrameworkActionStartAirMission.c:3](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_ScenarioFrameworkActionStartAirMission.c#L3)

Arma Reforger (Enfusion) - Scenario Framework action: start an R3D air mission (R3D_AirMissionEntity) placed in the world

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Getter` | `SCR_ScenarioFrameworkGet` |  | The air mission entity (optional when the action is on a slot that spawns it) |
| `m_sMissionName` | `string` |  | Or: the mission entity's name in the world |

<details><summary>Script functions</summary>

- `void OnActivate(IEntity object)`

</details>

## R3D_VF17PanelComponent

`class R3D_VF17PanelComponent` : `ScriptComponent` · [scripts/Game/AirOps/R3D_VF17Panel.c:12](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_VF17Panel.c#L12)

<details><summary>Script functions</summary>

- `void SetFaction(string factionKey)`: Server: who it belongs to (set when it is laid out)
- `string GetFactionKey()`
- `bool IsLaidOut()`
- `void ServerRefresh(R3D_AirDropSystem sys)`: Server: what the players of its faction need to see
- `void SetFlight(R3D_EAirDropKind kind, bool active)`: Server: a flight for this panel started or ended
- `void DropDone()`: Server: the drop is down: the panel goes a little later
- `float GetCooldownLeft(R3D_EAirDropKind kind)`
- `string WhyNot(IEntity user, R3D_EAirDropKind kind)`: Why this character cannot call in a drop of this kind here now ("" if they can). Server and clients: from the replicated state; the server refreshes it before it checks a request.
- `bool RankAllows(IEntity user, int minRank)`
- `bool HasLongRangeRadio(IEntity user)`: A backpack radio carried (the handheld squad radio, EGadgetType.RADIO, does not count)

</details>

## R3D_RequestAirDropAction

`class R3D_RequestAirDropAction` : `ScriptedUserAction` · [scripts/Game/AirOps/R3D_VF17Panel.c:234](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_VF17Panel.c#L234)

On the laid-out panel: "Request supply drop" / "Request paradrop". Runs on the server (the request) and on the caller's machine; the server checks everything again and answers the caller.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eKind` | `R3D_EAirDropKind` | 0 | What is called in |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`
- `bool CanBroadcastScript()`: The server does the work and answers the caller; nothing to show on other machines
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_LayOutVF17PanelAction

`class R3D_LayOutVF17PanelAction` : `ScriptedUserAction` · [scripts/Game/AirOps/R3D_VF17Panel.c:317](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/AirOps/R3D_VF17Panel.c#L317)

On the folded panel item: "Lay out VF-17 panel" where it lies on the ground. The server replaces it with the laid-out panel of the user's faction, facing the way the user faces.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sPanelPrefab` | `ResourceName` | {4C054274FD87AEF5}Prefabs/Props/R3D/AirDrop/R3D_VF17Panel.et | The laid-out panel |

<details><summary>Script functions</summary>

- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`
- `bool CanBroadcastScript()`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>
