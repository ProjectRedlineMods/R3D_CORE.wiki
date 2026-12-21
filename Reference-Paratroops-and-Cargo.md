# Paratroops, parachutes and cargo

Paratroop doors and jump lights, the loadmaster, parachutes, cargo loading and airdrop, and the cargo ramp. See [[Tutorial: Paratroops and Airdrop|Tutorial-Paratroops-and-Airdrop]].

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [ZEL_PilotHelmet](#zel_pilothelmet), [R3D_ParachuteChoice](#r3d_parachutechoice), [R3D_ParachuteSet](#r3d_parachuteset), [R3D_ParachuteCatalog](#r3d_parachutecatalog), [R3D_ParachuteExit](#r3d_parachuteexit), [R3D_JumpLightFixture](#r3d_jumplightfixture), [R3D_ParatroopDropComponent](#r3d_paratroopdropcomponent), [R3D_ParachuteJumpAction](#r3d_parachutejumpaction), [R3D_JumpLightAction](#r3d_jumplightaction), [R3D_JumpModeAction](#r3d_jumpmodeaction), [R3D_AirdropCargoAction](#r3d_airdropcargoaction), [ZEL_ParachuteComponent](#zel_parachutecomponent), [R3D_CutAwayAction](#r3d_cutawayaction), [R3D_AircraftCargoComponent](#r3d_aircraftcargocomponent), [R3D_LoadableCargoSlot](#r3d_loadablecargoslot), [R3D_LoadableCargoComponent](#r3d_loadablecargocomponent), [R3D_LoadAircraftCargoAction](#r3d_loadaircraftcargoaction), [R3D_RampState](#r3d_rampstate), [R3D_ToggleAircraftRampAction](#r3d_toggleaircraftrampaction)

## ZEL_PilotHelmet

`class ZEL_PilotHelmet` : `GameEntity` · [scripts/Game/R3D_PilotHelmets.c:38](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/R3D_PilotHelmets.c#L38)

## R3D_ParachuteChoice

`class R3D_ParachuteChoice` · [scripts/Game/Parachutes/R3D_ParachuteCatalog.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParachuteCatalog.c#L5)

Which canopy a faction uses: one for its jumpers, one for its cargo. Listed in a .conf of R3D_ParachuteSet; a mod adds factions (or replaces Core's choice for one) by shipping its own .conf and naming it in a modded R3D_ParachuteCatalog (see there), so nothing shared is overridden and no aircraft names a canopy itself.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sFactionKey` | `string` |  | Faction key (US, USSR, FIA, ...); empty: every faction without an entry of its own |
| `m_sPersonnelCanopy` | `ResourceName` |  | Canopy for a jumper (a prefab with ZEL_ParachuteComponent and a seat) |
| `m_sCargoCanopy` | `ResourceName` |  | Canopy for airdropped cargo (a prefab with ZEL_ParachuteComponent) |

## R3D_ParachuteSet

`class R3D_ParachuteSet` · [scripts/Game/Parachutes/R3D_ParachuteCatalog.c:18](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParachuteCatalog.c#L18)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aChoices` | `array<ref R3D_ParachuteChoice>` |  | Canopies by faction |

## R3D_ParachuteCatalog

`class R3D_ParachuteCatalog` · [scripts/Game/Parachutes/R3D_ParachuteCatalog.c:34](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParachuteCatalog.c#L34)

The canopies in use, by faction. A mod adds its own set: modded class R3D_ParachuteCatalog { override void CollectConfigs(notnull array<ResourceName> configs) { super.CollectConfigs(configs); configs.Insert("{GUID}Configs/MyMod/MyParachutes.conf"); } } Later sets win over earlier ones for the same faction key.

<details><summary>Script functions</summary>

- `void CollectConfigs(notnull array<ResourceName> configs)`
- `R3D_ParachuteChoice Find(string factionKey)`: The faction's entry, else the one for every other faction (empty key), else null
- `ResourceName Personnel(string factionKey, ResourceName fallback = "")`: Canopy for a jumper of this faction; `fallback` when the catalog has none
- `ResourceName Cargo(string factionKey, ResourceName fallback = "")`: Canopy for this faction's cargo; `fallback` when the catalog has none
- `string FactionOf(IEntity entity)`: Faction key of a character, a vehicle or a prop with an affiliation ("" when it has none)

</details>

## R3D_ParachuteExit

`class R3D_ParachuteExit` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:3](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L3)

One way out of the aircraft for parachutists: a paratroop door or the cargo ramp

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` | Door | Name, for logs and hints |
| `m_vOffset` | `vector` | 0 0 0 | Where a jumper's canopy starts, in the aircraft's frame: just outside the door, clear of the hull |
| `m_fYaw` | `float` | 0 | Canopy heading relative to the aircraft, degrees (a door jumper faces outboard and turns into the wind) |
| `m_iDoorIndex` | `int` | -1 | Compartment door (index in the compartment manager's door list) that must be open; -1 for none |
| `m_sSignal` | `string` |  | Signal that must be in range for this exit to be open, e.g. RampMain for the ramp |
| `m_fSignalMin` | `float` | 0 | Lowest signal value with the exit open |
| `m_fSignalMax` | `float` | 20 | Highest signal value with the exit open (the C-130 ramp: 0 down, 15 level, 35 closed) |
| `m_bPersonnel` | `bool` | 1 | Jumpers can use it |
| `m_bCargo` | `bool` | 0 | Cargo is airdropped through it (the ramp) |
| `m_vCargoOffset` | `vector` | 0 0 -16 | Where airdropped cargo leaves, in the aircraft's frame: past the ramp's lip, below the tail |
| `m_vWindSound` | `vector` | 0 0 0 | Where the wind is heard while the exit is open in flight, in the aircraft's frame (0 0 0: no wind sound) |

## R3D_JumpLightFixture

`class R3D_JumpLightFixture` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:43](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L43)

A jump light: a green "Jump" lamp above a red "Caution" lamp, as on the frame just aft of each C-130 paratroop door

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vRed` | `vector` | 0 0 0 | Red lamp, in the aircraft's frame |
| `m_vGreen` | `vector` | 0 0 0 | Green lamp, in the aircraft's frame |

## R3D_ParatroopDropComponent

`class R3D_ParatroopDropComponent` : `ScriptComponent` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:72](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L72)

Paratroopers out of an aircraft: each jumper goes straight from their cargo seat into a packed canopy just outside an open exit, and their static line opens it after a delay (ZEL_ParachuteComponent). Only the server sends jumpers; actions ask it to: a passenger's Jump (R3D_ParachuteJumpAction) and the loadmaster's jump light (R3D_JumpLightAction: green sends the stick, red stops it).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aExits` | `array<ref R3D_ParachuteExit>` |  | Exits, in the order they are used |
| `m_PersonnelCanopy` | `ResourceName` | {9B197C3BB5E6B3D9}Prefabs/ZEL_Parachutes/ZEL_Parachute_Personnel.et | Personnel canopy for jumpers whose faction has no entry in R3D_ParachuteCatalog |
| `m_fStaticLineDelay` | `float` | 1.5 | Static line: seconds from leaving the aircraft to the canopy opening |
| `m_fMinHeight` | `float` | 120 | Lowest height above ground for a jump, m (a round canopy needs about 100 m to open and slow) |
| `m_fMaxSpeed` | `float` | 90 | Fastest airspeed for a jump, m/s (the C-130 drops at about 65) |
| `m_fJumpInterval` | `float` | 0.8 | Seconds between jumpers through one exit |
| `m_sCrewSeats` | `string` | JumpSeat JumpmasterL JumpmasterR | Passenger seats (CompartmentUniqueName) of crew who stay aboard: the loadmasters, the cockpit jump seat |
| `m_bNeedsGreenLight` | `bool` | 1 | Passengers may only jump on the green light |
| `m_aJumpLights` | `array<ref R3D_JumpLightFixture>` |  | Jump lights |
| `m_RedLamp` | `ResourceName` |  | Red jump lamp (a LightEntity prefab) |
| `m_GreenLamp` | `ResourceName` |  | Green jump lamp (a LightEntity prefab) |
| `m_CargoCanopy` | `ResourceName` | {F04BB478C4D3DE45}Prefabs/ZEL_Parachutes/ZEL_Parachute_Cargo.et | Cargo canopy when the faction (the cargo's, else the aircraft's) has no entry in R3D_ParachuteCatalog |
| `m_fCargoChuteDelay` | `float` | 1.5 | Seconds after leaving the ramp before the cargo canopy opens (clear of the tail) |
| `m_fMassPerCanopy` | `float` | 1000 | Cargo mass (kg) per canopy: a heavier load gets a cluster (a canopy with its own m_fMaxLoad uses that) |
| `m_fExtractSpeed` | `float` | 4 | Speed (m/s) the cargo leaves the ramp at, rearward of the aircraft (the extraction) |
| `m_sWindEvent` | `string` |  | Sound event (in the aircraft's sound component) looped at an open exit in flight: the wind |
| `m_fWindMinSpeed` | `float` | 25 | Airspeed (m/s) from which an open exit is heard |

<details><summary>Script functions</summary>

- `bool IsExitOpen(R3D_ParachuteExit exit)`
- `string WhyNoPassengerJump()`: Why a passenger cannot jump now ("" when they can): the jump light, then WhyNoJump
- `string WhyNoOwnJump()`: As WhyNoPassengerJump, for a passenger going by their own Jump: only in free jump mode
- `string WhyNoJump()`: Why nobody can jump now ("" when they can): no open exit, too low, too fast
- `bool IsPassenger(IEntity character)`: The character sits in one of this aircraft's passenger seats
- `bool IsCrewSeat(BaseCompartmentSlot seat)`
- `int CountPassengers()`: Passengers aboard who could jump
- `IEntity Jump(IEntity character, bool sent = false)`: Server: one passenger jumps through the next open exit: sent by the loadmaster's stick (sent), or by their own Jump (free jump mode only). Returns the canopy, or null (and why, in the log).
- `int JumpAll()`: Server: green light, every passenger jumps in turn (the exits share the stick). Returns how many will jump.
- `int OpenExitCount()`
- `int JumpedCount()`
- `bool IsDropping()`
- `bool IsAirborne()`: Flying: off the ground and moving (cargo is airdropped, not unloaded)
- `IEntity LoadedCargo()`: What the aircraft has loaded, the same on every machine (R3D_AircraftCargoComponent)
- `string WhyNoAirdrop()`: Why the cargo cannot be airdropped now ("" when it can)
- `float Airspeed()`: Airspeed, m/s: the ground velocity with the wind taken out, as the flight model and the canopies see it
- `IEntity DropCargo()`: Server: the loadmaster airdrops the cargo: out over the ramp's lip at the aircraft's speed, less the extraction, under a canopy (a cluster for a heavy load) that opens once it is clear of the tail. Returns the cargo, or null.
- `R3D_EJumpLight GetJumpLight()`
- `void SetJumpLight(R3D_EJumpLight state)`: Server: the loadmaster sets the jump light. Green sends every passenger out in turn; red stops the stick.
- `R3D_EJumpMode GetJumpMode()`
- `void SetJumpMode(R3D_EJumpMode mode)`: Server: the loadmaster picks who decides when each passenger goes. A stick under way stops; the light stays as it is (green again sends the stick in loadmaster mode)
- `int CountLitLamps(bool green)`: Lamps of one colour lit on this machine (tests)
- `int CountWindSounds()`: Exits whose wind is playing on this machine (tests)

</details>

## R3D_ParachuteJumpAction

`class R3D_ParachuteJumpAction` : `ScriptedUserAction` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:814](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L814)

A passenger's "Jump": out through the next open exit under a static-line canopy

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`: Only in free jump mode, to a passenger in this seat's context (in loadmaster mode the green light sends them)
- `bool CanBePerformedScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_JumpLightAction

`class R3D_JumpLightAction` : `ScriptedUserAction` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:858](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L858)

The loadmaster's jump light switch: one action per state (Red, Green, Off), shown when it would change the light

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eSetTo` | `R3D_EJumpLight` | 2 | Sets the jump light to |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_JumpModeAction

`class R3D_JumpModeAction` : `ScriptedUserAction` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:914](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L914)

The loadmaster's jump mode: one action per mode, shown when it would change it

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eSetTo` | `R3D_EJumpMode` | 1 | Sets the jump mode to |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_AirdropCargoAction

`class R3D_AirdropCargoAction` : `ScriptedUserAction` · [scripts/Game/Parachutes/R3D_ParatroopDropComponent.c:949](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_ParatroopDropComponent.c#L949)

The loadmaster airdrops the loaded cargo (a vehicle or a pallet) over the ramp, under a canopy

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## ZEL_ParachuteComponent

`class ZEL_ParachuteComponent` : `ScriptGameComponent` · [scripts/Game/Parachutes/ZEL_ParachuteComponent.c:33](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/ZEL_ParachuteComponent.c#L33)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fDragCoefficient` | `float` | 1.0 | *Canopy.* Drag coefficient of the open canopy |
| `m_fArea` | `float` | 75 | *Canopy.* Canopy area, m2 (a personnel round canopy about 75: about 5.5 m/s with 140 kg) |
| `m_vCanopyCentre` | `vector` | 0 8 0 | *Canopy.* Where the drag acts, local to the canopy entity (for a jumper the canopy origin is the seat; for cargo the top of the load) |
| `m_fOpenTime` | `float` | 2.5 | *Canopy.* Seconds from release to fully open (the area grows over this time) |
| `m_fStartArea` | `float` | 0.05 | *Canopy.* Share of the area at release (the pilot chute and the bag) |
| `m_fLandHeight` | `float` | 0.8 | *Landing.* Height above ground at which the load counts as landed, m (the jumper's seat, the bottom of cargo) |
| `m_fRemoveDelay` | `float` | 2 | *Landing.* Seconds the collapsed canopy stays on the ground before it is removed (counted from the end of the collapse) |
| `m_fCollapseTime` | `float` | 2.5 | *Landing.* Seconds the canopy takes to fall over and collapse after landing (0: it stays as it is) |
| `m_fCollapseTilt` | `float` | 80 | *Landing.* Degrees the canopy tips over downwind as it collapses |
| `m_fCollapseScale` | `float` | 0.6 | *Landing.* Size of the collapsed canopy against the open one (it crumples toward the load) |
| `m_fCollapseFlatten` | `float` | 0.3 | *Landing.* Height of the collapsed canopy against the tipped-over one (the air goes out: it lies flat on the ground) |
| `m_sCollapseBone` | `string` |  | *Landing.* Root bone of the canopy's rig, tipped over to collapse it; empty: the whole canopy entity is tipped (a canopy without a rig) |
| `m_vCollapsePivot` | `vector` | 0 0 0 | *Landing.* Point the canopy tips over about, local to the canopy entity (its height measured from the ground below the canopy's origin) |
| `m_fSpinDamping` | `float` | 2 | *Canopy.* Angular damping that keeps the load from spinning |
| `m_fAlignRate` | `float` | 1.2 | *Canopy.* How fast (1/s) the canopy with its jumper or cargo turns to hang against the airflow, overhead in still air (0: left to the drag's own torque, which swings it about the centre of mass) |
| `m_fMaxTilt` | `float` | 35 | *Canopy.* Most the canopy with its jumper or cargo leans from overhead, degrees (it trails back while the aircraft's speed bleeds off) |
| `m_fGustWind` | `float` | 8 | *Animation.* Animated canopy: wind speed (m/s) at which the billow is at its liveliest (the graph's Wind variable goes 0..1) |
| `m_fCollapseGround` | `float` | 0 | *Animation.* Animated canopy: height of the canopy's origin above the ground that the collapse animation was made for, m (the canopy is lowered by the difference as it collapses) |
| `m_fPackedArea` | `float` | 0.7 | *Canopy.* Drag area of the load falling with the canopy packed, m2 (a jumper in free fall about 0.7: about 50 m/s) |
| `m_fMaxLoad` | `float` | 0 | *Canopy.* Most one canopy carries, kg: heavier cargo gets a cluster (0: the aircraft's own mass per canopy) |
| `m_fJumperMass` | `float` | 85 | *Canopy.* Weight of a jumper without their equipment, kg. What they carry at the time is added, so a heavier load comes down faster |

<details><summary>Script functions</summary>

- `IEntity Deploy(notnull IEntity load, ResourceName canopyPrefab, float openAfter = 0)`: Server: attach a canopy to a load (a character, or cargo such as a pallet) as it leaves the aircraft. It opens openAfter seconds later (a static line: about 1.5; cargo: about 2), at once with 0, or with -1 only when Open() is called (the ripcord). A jumper is seated at once, before they start falling. Returns the canopy.
- `IEntity DeployAt(notnull IEntity load, ResourceName canopyPrefab, float openAfter, vector transform[4], vector velocity, R3D_CanopyLaunch launch = null)`: Server: as Deploy, with the canopy placed at an exit (a door, the ramp) and moving at the aircraft's velocity. A jumper still seated in the aircraft is moved straight from their seat into the canopy; until they are aboard the canopy holds its path (no gravity), and if they are not aboard within a few seconds it is removed. With a launch (an ejection seat) the jumper is pushed away from the aircraft first; openAfter counts from there.
- `float GetMaxLoad()`: kg one canopy carries (0: not set)
- `float GetAreaScale()`
- `void SetAreaScale(float scale)`: Server: a cluster of canopies, as for a heavy load (the area times this; at least 1)
- `bool JumperAboard()`: The jumper sits in this canopy (as every machine sees the replicated seat)
- `bool IsFlying()`: True while a load hangs below and it has not landed
- `void Open()`: The ripcord: open now. Call it on the jumper's machine (or the server, which passes it on to the owner).
- `bool IsOpen()`
- `bool IsJumper(IEntity user)`
- `bool CanCutAway()`: The jumper can cut away now: hanging under the open canopy, not landed
- `void CutAway()`: Cut away from the canopy: the jumper drops from where they hang, with the game's own fall damage. Call it on the jumper's machine.
- `bool IsCaught()`: On the machine that simulates it: the jumper hangs in a tree
- `bool IsAnimated()`: The canopy has a rig and an animation graph with the Open variable (the R3D canopies); the plain ones do not
- `float GetAnimOpen()`: Tests: what this machine's copy is showing (0..1 each; -1 when the canopy is not animated)
- `float GetAnimWind()`
- `float GetAnimCollapse()`
- `bool IsCollapsing()`: Tests: the collapse has started / finished on this machine
- `bool IsCollapsed()`

</details>

## R3D_CutAwayAction

`class R3D_CutAwayAction` : `ScriptedUserAction` · [scripts/Game/Parachutes/ZEL_ParachuteComponent.c:1804](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/ZEL_ParachuteComponent.c#L1804)

"Cut away" at a parachute's seat, for its jumper (gamepads, and the key's reminder on screen)

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_AircraftCargoComponent

`class R3D_AircraftCargoComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_AircraftCargoComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_AircraftCargoComponent.c#L9)

The aircraft's one load, held in the R3D_LoadableCargoSlot of its SlotManagerComponent, kept the same on every machine. Putting an entity in a slot only happens on the machine that does it, so the server alone loads and releases (SetCargo, ReleaseCargo) and the loaded cargo's replication id goes to every machine, players who join later included; each one then puts the same entity in its own copy of the slot. Read the load with GetCargo(). Used by R3D_LoadAircraftCargoAction and R3D_ParatroopDropComponent (airdrop). Needs an RplComponent on the aircraft.

<details><summary>Script functions</summary>

- `R3D_AircraftCargoComponent Find(IEntity aircraft)`: The cargo component of the aircraft (or of the aircraft a part belongs to), or null
- `R3D_LoadableCargoSlot GetSlot()`: The aircraft's cargo slot (the first R3D_LoadableCargoSlot), or null
- `IEntity GetCargo()`: What is loaded (on every machine), or null
- `string WhyNotLoadable(IEntity cargo)`: Why this cargo cannot be loaded ("" when it can). Replicated cargo only (others would not be seen loaded by the other machines), and nobody inside: a vehicle with someone in it, or still simulated by a player's machine, would be moved by that machine, not by the slot.
- `bool SetCargo(IEntity cargo)`: Server: puts cargo in the slot, on every machine. False if not the server, no slot, already loaded, or WhyNotLoadable says no.
- `IEntity ReleaseCargo()`: Server: takes the cargo out of the slot, on every machine, and returns it (null if nothing was loaded). Where it goes next is up to the caller; its own replication carries that to the other machines.

</details>

## R3D_LoadableCargoSlot

`class R3D_LoadableCargoSlot` : `EntitySlotInfo` · [scripts/Game/Vehicles/Miscellaneous/R3D_LoadAircraftCargoAction.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_LoadAircraftCargoAction.c#L1)

## R3D_LoadableCargoComponent

`class R3D_LoadableCargoComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_LoadAircraftCargoAction.c:6](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_LoadAircraftCargoAction.c#L6)

Marks something that is not a vehicle (a 463L pallet) as cargo an aircraft can load, and airdrop

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sDisplayName` | `string` | Pallet | Name shown in the load action |

<details><summary>Script functions</summary>

- `string GetDisplayName()`

</details>

## R3D_LoadAircraftCargoAction

`class R3D_LoadAircraftCargoAction` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_LoadAircraftCargoAction.c:22](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_LoadAircraftCargoAction.c#L22)

Loads the nearest vehicle (or R3D_LoadableCargoComponent cargo) behind the ramp into the aircraft's cargo slot (R3D_LoadableCargoSlot), and unloads it. The aircraft needs an R3D_AircraftCargoComponent, which keeps the load the same on every machine. The ramp is read from its bone, which follows the animation (the ramp signal jumps straight to its target): loading needs the ramp down on the ground, unloading needs it open. Set the two bone angles for your aircraft; with no ramp bone the action works whatever the ramp does.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `RampBoneName` | `string` |  | Ramp bone read to tell whether the ramp is down or open; empty: no ramp check |
| `RampOpenAngle` | `float` | 0 | Ramp bone angle (degrees, as Math3D.MatrixToAngles gives its second value) from which the ramp counts as open, for unloading: the lowest open position in flight |
| `RampDownAngle` | `float` | 0 | Ramp bone angle (degrees) from which the ramp counts as down on the ground, for loading; further from the closed position than RampOpenAngle |
| `LoadingPos` | `vector` |  | Point behind the ramp, model space, where cargo is looked for and unloaded to |
| `MaxLoadDist` | `float` | 5.0 | Cargo within this distance of LoadingPos can be loaded, metres |

<details><summary>Script functions</summary>

- `void UpdateRampBoneAngle()`
- `bool IsRampOpen()`: Open far enough to unload
- `bool IsRampGrounded()`: Down on the ground: cargo can be loaded, and unloaded cargo is set down behind the ramp
- `bool QueryCallback(IEntity e)`
- `IEntity GetBestTarget()`
- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `R3D_LoadableCargoSlot GetCargoSlot()`: The cargo slot, or null
- `IEntity GetCurrentCargo()`: What is loaded now, the same on every machine (R3D_AircraftCargoComponent)
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`: Runs on the server. The vehicle to load is chosen here, from where things are on the server: the target the player's menu showed only exists on the player's machine.
- `bool GetActionNameScript(out string outName)`: Menu text only (the player's machine); the vehicle shown here is chosen again on the server
- `bool CanBePerformedScript(IEntity user)`

</details>

## R3D_RampState

`class R3D_RampState` · [scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftRamp.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftRamp.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `Name` | `string` |  | Name shown in the action ("Set Ramp: Down") |
| `RampAngle` | `float` |  | Value the ramp signal is set to in this state (the anim graph turns it into the ramp angle) |
| `CanSetInFlight` | `bool` |  | This state can be chosen while the aircraft moves faster than 1 m/s (in flight, and while taxiing) |
| `LinkedSignal` | `string` |  | Optional second signal set along with this state, e.g. the upper cargo door opening when the ramp goes down |
| `LinkedValue` | `float` | 0 | Value LinkedSignal is set to |

## R3D_ToggleAircraftRampAction

`class R3D_ToggleAircraftRampAction` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftRamp.c:20](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftRamp.c#L20)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSignal` | `string` |  | Vehicle signal that drives the ramp in the anim graph |
| `m_RampName` | `string` |  | Name of the ramp in the action text ("Set %1: Down") |
| `m_RampStates` | `array<ref R3D_RampState>` |  | The ramp positions the action cycles through, in order |
| `m_DefaultState` | `int` |  | Index of the state the ramp starts in |

<details><summary>Script functions</summary>

- `int CurrentState()`: The state whose angle is nearest the ramp signal: the signal is replicated, so every machine and every context this action is listed in (inside the cargo bay, outside at the tail) agrees on the ramp's state
- `int NextState(int from, bool inflight)`
- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `float SetStateByName(string name)`: Server: move the ramp to the named state (e.g. "Down", "Closed"); its target value, or -1 if no such state
- `float GetValue()`: The ramp signal's value now
- `string GetSignalName()`
- `bool CanBePerformedScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBeShownScript(IEntity user)`

</details>
