# C-130J and C-130J-30

Four-engine transport for the US side in Arma Reforger, in two lengths. Mod: `R3D_C130` (its repository is open to project members only). It is the example for a **transport aircraft**, and for **a second version made from the first**.

![C-130J-30 on the ground](images/C130_ground_front.png)

**Contents:** [The two versions](#the-two-versions) · [What it can do](#what-it-can-do) · [Paint schemes](#paint-schemes) · [Stats](#stats) · [Flying it](#flying-it) · [How it is set up](#how-it-is-set-up) · [Pictures](#pictures)

## The two versions

| | C-130J-30 | C-130J |
| --- | --- | --- |
| Prefab (`Prefabs/Vehicles/FixedWing/R3D_C130/`) | `R3D_C130.et` | `R3D_C130J.et` |
| Cargo bay | long | standard |
| Troop seats | 38 | 24 |
| Pallet places on the rails | 6 | 5 |
| Empty weight | 39,700 kg | 38,000 kg |
| Climb the AI asks for | 6 m/s | 9 m/s |

![C-130J, the standard length](images/C130J_ground_side.png)

## What it can do

- **Carry** troops, supplies, vehicles and pallets. The rear ramp has three positions: closed, level (for drops in the air) and down (for loading).
- **Paradrops** from the left door, the right door and the ramp, with red and green jump lights. AI groups jump too.
- **Air drops** of supplies and vehicles, flown by a player or by the AI. It is the default aircraft for [[supply flights and VF-17 air drops|Guide-Air-Operations]].
- **Crew places:** pilot, copilot, a jump seat, and two jumpmaster seats that turn.
- **Loadmaster computer** on the two monitors behind the jump doors, for mouse or gamepad:

  | Page | What it does |
  | --- | --- |
  | Status | doors, height, airspeed, ramp; sets the ramp closed, level or down |
  | Load | empty weight, fuel, supplies, cargo, people, total weight, take-off limit, balance |
  | Locks | cargo rail locks, locked or unlocked one after another |
  | Airdrop | drop conditions, a 10, 6 or 1 minute countdown, release with two presses |
  | Jump | red, green or no light, who decides, jump count |
  | Manifest | who sits where |

- **Cockpit:** working screens, a head-up display for each pilot that folds away, terrain warning, moving levers and yokes.
- **Weather and light:** rain on the glass with working wipers; daylight comes in when doors and ramp open.
- **Getting in:** pilots climb the steps at the left crew door. Passengers can use it too, or walk up the ramp.

## Paint schemes

All in `Variants/`, on the C-130J-30: `UN`, `USAF_AMC`, `USAF_AMC_LowVis`, `USAF_AMC_Minnesota`, `USAF_AMC_Yokota`, and four South East Asia schemes, `USAF_SEA_DH`, `DL`, `LK` and `QB`.

## Stats

These are game values, read from the prefabs merged on 24 December 2026. They are not real-world figures. Speeds are what the autopilot (AI pilot) aims for, not the fastest the aircraft can go.

|  | C-130J-30 | C-130J |
| --- | --- | --- |
| Crew and seats | 5 crew places, 38 troops | 5 crew places, 24 troops |
| Empty weight | 39,700 kg | 38,000 kg |
| Largest load (fuel not counted) | 19,051 kg | 19,051 kg |
| Fuel | 28,500 l in six tanks; spawns with 21,375 l | same |
| Engines | 4 propeller engines, 3,420 kW, up to 54 kN each; 4.11 m propellers | same |
| Fuel use per engine | 300 l/h at idle, 1,200 l/h at full power | same |
| Engine start | 36 s to run up; the AI waits 41 s before it moves | same |
| Reverse thrust | half of full thrust | same |
| Cruise | 520 km/h | same |
| Take-off: nose up at | 165 km/h, climb-out at 280 km/h | same |
| Approach | 180 km/h over the runway, 50 km/h more on the way in | same |
| Climb and descent (AI) | 6 m/s up, 7 m/s down | 9 m/s up, 7 m/s down |
| Steepest bank (AI) | 30° | 30° |
| g limit | 2.5 g | 2.5 g |
| Take-off weight limit | Arland 70,000 kg · Everon 74,000 kg · Balota runway 12 52,000 kg · elsewhere 74,000 kg | Arland 70,000 kg · Balota runway 12 52,000 kg · elsewhere 70,305 kg |

The AI's speeds are for 45 t and rise with the weight. Above the g limit the airframe takes damage.

## Flying it

1. Get in at the crew door, switch the power on, then start the four engines.
2. Close the ramp and doors. Look at the weight panel or the loadmaster computer's **Load** page.
3. Set half flaps, line up, full throttle. Raise the nose at about 165 km/h when light, later when heavy.
4. Gear up, then keep the climb shallow and leave the flaps out until about 240 km/h. A heavy aircraft sinks if they come up early.
5. Land with full flaps at about 180 km/h. On the ground, throttle to idle and hold **Thrust Decrease** for reverse.

## How it is set up

`R3D_C130.et` inherits `R3D_Airplane_Transport_Base.et`. The numbers in [[Aircraft Setup|Aircraft-Setup]] come from this aircraft. Look at:

| Topic | Where in the mod | What to learn from it |
| --- | --- | --- |
| Wings and propellers | `ADM_FixedWingSimulation` | Three sections per side. The two inner ones name the engine whose propeller blows over them (`m_iSlipstreamEngine`, `m_fSlipstreamShare`). |
| Cargo | `R3D_CargoOffloadComponent` | Pallet places, top and foot of the ramp, the space that counts as inside, and where unloaded pallets go |
| Paradrops | `R3D_ParatroopDropComponent` | Three exits, each with its place, direction and the door or ramp that must be open; two jump lamps |
| Ramp | two `R3D_ToggleAircraftRampAction` | Named positions with the angle of the ramp and of the upper door, and which are allowed in flight |
| Screens | `R3D_MFDComponent` | See [[the cockpit display tutorial|Tutorial-Cockpit-Displays]] |
| Turning seats | `R3D_SwivelSeatComponent` | Seats that turn with a person in them |
| Loadmaster computer | `Scripts/Game/…/R3D_C130Loadmaster*.c`, `R3D_C130LMC*.c` | A larger system that belongs to one aircraft, so it lives in the aircraft mod |
| Rain and wipers | `R3D_WindshieldRainComponent` | Wipers that clear the drops |
| Door sounds | `R3D_MovingPartSoundComponent` | Start, moving and stop sounds from the bones of ramp and doors |
| Supply flights | `Configs/R3D/AirResupply/R3D_C130_AirResupply.conf` | Prefab, crew seats, start speed, height and the names of the ramp positions |

**A second version of the same aircraft.** `R3D_C130J.et` is a child of `R3D_C130.et`. It holds only what differs: hull, seats, doors, lamps, balance, weight and the cargo positions, which move with the shorter bay. Everything else follows the long version by itself:

```
Vehicle : "{9BF2099EE33D7D15}Prefabs/Vehicles/FixedWing/R3D_C130/R3D_C130.et" {
 …
 RigidBody        Mass 38000
 R3D_AutopilotComponent        m_fMaxClimb 9
 R3D_AircraftMassComponent        m_vInertia 1180000 2320000 1300000
```

It is written by `tools/make_c130j_prefab.py` in the art repository, so change it there and run it again. A paint scheme is a still smaller child that only names other materials.

## Pictures

| C-130J-30 | C-130J |
| --- | --- |
| ![C-130J-30 from the side](images/C130_ground_side.png) | ![C-130J from the front](images/C130J_ground_front.png) |
| ![C-130J-30 in flight](images/C130_air_front.png) | ![C-130J in flight](images/C130J_air_front.png) |
| ![C-130J-30 ramp down](images/C130_ramp.png) | ![C-130J ramp down](images/C130J_ramp.png) |
| ![C-130J-30 cargo bay](images/C130_bay_fwd.png) | ![C-130J cargo bay](images/C130J_bay_fwd.png) |
| ![C-130J-30 cockpit](images/C130_cockpit.png) | ![C-130J cockpit](images/C130J_cockpit.png) |
