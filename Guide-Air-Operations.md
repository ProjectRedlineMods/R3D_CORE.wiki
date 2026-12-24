# Air operations

AI-flown aircraft that do jobs in an Arma Reforger (Enfusion) scenario: supply flights to Conflict bases, air drops called in from a marker panel, and air missions placed in the World Editor. They all fly on `R3D_AutopilotComponent` and run on the server. Classes and settings: [[Reference: Air Operations|Reference-Air-Operations]].

![A C-130J-30 in flight; it can fly supply runs and air drops](images/C130_air_rear.png)

*A C-130J-30 in flight; it can fly supply runs and air drops*

**On this page:** [Which aircraft fly them](#which-aircraft-fly-them) · [Airfields](#airfields) · [Airfield resupply](#airfield-resupply) · [Air drops from the VF-17 panel](#air-drops-from-the-vf-17-panel) · [Air missions in the World Editor](#air-missions-in-the-world-editor) · [Attack action](#attack-action-work-in-progress)

## Which aircraft fly them

Core names no aircraft. Each aircraft mod offers its aircraft through an `R3D_AirResupplyAircraft` entry in its own `.conf`, added with a `modded class R3D_AirResupplyCatalog`, so several aircraft mods load side by side. The entry gives the prefab, the name players see, the crew character, the ramp signal and states, its ground turn radius (`m_fGroundTurnRadius`) and how much it can carry. The C-130 and An-12B ship entries.

## Airfields

AI take-off, landing and taxi need an airfield config: runways (thresholds, width, primary and secondary turnoff), taxi nodes, spots such as **Supply dump**, and paved areas. Core has configs for **Arland** (runways 07 and 25) and **Everon** (worlds whose file name contains "Eden": runways 18 and 36, 1015 × 40 m; 36 is landing only).

- If an aircraft misses its primary turnoff it takes the secondary, and after that turns round at the runway end, with a radius that fits the runway width.
- Taxi keeps every wheel on the paving.
- New airfields: `R3D_AirfieldBuilder` and `R3D_AirfieldData` (it can write a config to `$profile:R3D/<name>.conf`).

## Airfield resupply

In Conflict, players build the **resupply radio station** composition at a base with a runway. A player of high enough rank uses **Use the resupply radio** to order a supply flight. The aircraft starts in the air off the map, lands, taxis to the base's supply dump, opens the ramp and offloads into the base's supplies, then taxis out, takes off and leaves. The player who ordered it gets the XP for the supplies delivered.

![The resupply radio station: the radio on its table under the net](images/Resupply_radio.png)

*The resupply radio station: the radio on its table under the net*

Server settings, in `$profile:R3D/AirResupply.json` (defaults shown):

| Key | Default | Meaning |
| --- | --- | --- |
| `cooldownSeconds` | 600 | per base, from the order |
| `maxSupplies` | 1500 | most supplies per flight (also capped by what the aircraft can land with) |
| `maxFlightsPerFaction` | 1 | flights under way at once |
| `minRank` | Captain | rank needed to order |
| `needSupplyDepot` | true | the base needs a supply depot |
| `flightTimeoutSeconds` | 1800 | a flight that hasn't delivered by then is called off |
| `offloadSeconds` | 60 | ramp open at the dump |

Example: `{ "cooldownSeconds": 900, "maxSupplies": 1000 }`

## Air drops from the VF-17 panel

1. A **Lieutenant or higher** takes the folded **VF-17 panel** from the faction arsenal (US, USSR and FIA, next to the binoculars and radios), drops it and uses **Lay out VF-17 panel**.
2. With a **backpack long-range radio** (the handheld squad radio doesn't count), within 10 m of the panel, they use **Request supply drop** or **Request paradrop**.
3. The drop aircraft flies in from 12 km, slows to about 240 km/h at 200 m with half flaps, opens the ramp and drops either a pallet that lands as a **1000-supply container**, or a **rifle squad** of the faction (up to 8) that forms up on the panel with a defend waypoint. Then it flies out and is removed.

![The VF-17 marker panel on the grass](images/VF17_panel.png)

*The VF-17 marker panel on the grass*

Each faction gets **one supply drop and one paradrop per 30 minutes**. The panel removes itself after 20 minutes, or 2 minutes after its drop is down. Ranks exist only in Conflict, so elsewhere nobody can lay out the panel.

Server settings, in `$profile:R3D/AirDrop.json`: `cooldownSeconds` 1800, `minRank` 4 (Lieutenant), `supplies` 1000, `dropHeight` 200, `cruiseHeight` 600, `dropSpeed` 240, `startDistance` 12000, `runInDistance` 6000, `panelLifetimeSeconds` 1200, `requestRange` 10, `flightTimeoutSeconds` 1200, `paratroopers` 8. More in `docs/AIR_DROP_REQUESTS.md`.

## Air missions in the World Editor

An air mission (`R3D_AirMissionEntity`) is an AI aircraft route with actions at each waypoint. Place one with the **R3D Air Mission** tool (plane icon) and **New mission here**, or drop a template from `Prefabs/AirOps/Missions/` (`R3D_AirMission_DropRun.et`, `R3D_AirMission_CAS.et`).

1. Set the **Aircraft** (a prefab with `R3D_AutopilotComponent`), **Faction**, optional **Cargo** and **Paratroopers**, and the start mode.
2. Click the terrain to add waypoints. **Ctrl+click** inserts into the nearest leg, **Delete** removes, **Shift+wheel** changes height. All edits undo with Ctrl+Z.
3. Each waypoint has a name, a position relative to the mission entity (move or rotate the entity to move the whole route), an altitude AGL or ASL, the speed on the leg into it, and its actions.

The viewport shows each waypoint with altitude, speed, time from the start and its actions. Legs turn **red** when a check fails: terrain clearance (60 m), climb and descent, turns that don't fit the leg speed, a 2 km straight run-in before a drop, unknown runways, and a final leg more than 60° off the runway. Right-click the mission for **check route**, **preview flight** (a ghost aircraft at 4×) and **print waypoint ETAs**.

![A drop run in the World Editor: waypoints with altitude, speed, time and actions](images/Air_mission_editor.png)

*A drop run in the World Editor: waypoints with altitude, speed, time and actions*

| Action | Does |
| --- | --- |
| SetSpeed, SetFlaps, SetRamp | speed for the next legs, flap lever, ramp state |
| Orbit, Wait | circle the waypoint, or hold heading and altitude, for a time |
| JumpLight, DropCargo, Paradrop | jump light, release the cargo, everyone in the back jumps |
| Land, Taxi, Takeoff | runway landing, taxi to a node or spot, take off |
| Notify | message to a faction's players |
| Attack | AI attack runs on a target point (below) |
| Despawn | remove aircraft and crew |

Start: `GAME_START` (after a delay) or `MANUAL`, with `R3D_AirMissionEntity.StartMission()` on the server or the Scenario Framework action `R3D_ScenarioFrameworkActionStartAirMission`. More in `docs/AIR_MISSIONS.md`.

## Attack action (work in progress)

`R3D_AirAction_Attack` flies repeated AI attack runs on a target point, or on the nearest opposing unit near it: a line-up point, a roll-in, a dive in the autopilot's AIM mode, a firing window and a go-around. Each run picks its target again (a vehicle first while guided stores are left). Between runs the aircraft flies a racetrack and lines up 5 km before the roll-in. Gun runs aim with a gun solution (`R3D_GunSolution`) that predicts where the projectiles land, and each run corrects by most of the previous run's median miss. Fire is held when a friendly unit is close to the aim point. The CAS template uses the A-10.
