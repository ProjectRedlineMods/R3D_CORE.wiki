# An-12B

Four-engine transport for the Soviet side in Arma Reforger. Mod: `R3D_AN12B` (its repository is open to project members only). It is the example for a transport with **needle instruments**, a **tail turret**, and a **prefab written by a script**.

![An-12B on the ground](images/AN12B_ground_front.png)

**Contents:** [What it can do](#what-it-can-do) · [Versions](#versions) · [Stats](#stats) · [Flying it](#flying-it) · [How it is set up](#how-it-is-set-up) · [Pictures](#pictures)

## What it can do

- **Carry** troops, supplies, vehicles and pallets. The cargo doors have three positions: closed, open for air drops, and loading ramps down.
- **Paradrops** through the cargo doors, with a red and a green lamp. AI groups jump too.
- **Air drops and [[supply flights|Guide-Air-Operations]]**, flown by a player or by the AI. It is the supply aircraft for the Soviet side.
- **Crew places:** pilot, copilot, navigator, radio operator, a jump seat, two jumpmasters, and a gunner in the tail turret.
- **Cockpit:** working needles and panel lamps, moving yokes and levers.
- Propeller blur, dust and smoke at touchdown, ditching on water, engine heat haze, terrain warning.

## Versions

| Prefab (`Prefabs/Vehicles/FixedWing/R3D_AN12B/`) | What differs |
| --- | --- |
| `R3D_AN12B.et` | Standard |
| `Red27/R3D_AN12B_Red27.et` | Its own detailed hull, cockpit, cargo bay and glass, in "Red 27" markings |
| `Variants/R3D_AN12B_UN.et` | White with United Nations markings |

![An-12B Red 27](images/RED27_ground_front.png)

## Stats

These are game values, read from the prefabs merged on 24 December 2026. They are not real-world figures. Speeds are what the autopilot (AI pilot) aims for, not the fastest the aircraft can go.

|  | An-12B |
| --- | --- |
| Crew and seats | 7 crew places and the tail gunner, 45 troops |
| Empty weight | 28,000 kg |
| Largest load (fuel not counted) | 20,000 kg |
| Pallet places | 6 |
| Fuel | 27,900 l in six tanks; spawns with 20,925 l |
| Engines | 4 propeller engines, 3,170 kW, up to 40 kN each; 4.5 m propellers |
| Fuel use per engine | 320 l/h at idle, 1,250 l/h at full power |
| Engine start | 120 s to run up; the AI waits 125 s before it moves |
| Reverse thrust | 40 % of full thrust |
| Cruise | 550 km/h |
| Take-off: nose up at | 168 km/h, climb-out at 280 km/h |
| Approach | 200 km/h over the runway, 50 km/h more on the way in |
| Climb and descent (AI) | 9 m/s up, 7 m/s down |
| Steepest bank (AI) | 30° |
| g limit | 2.5 g |
| Tail turret | turns 70° to each side, 40° up and down |
| Take-off weight limit | no weight panel yet |

The AI's speeds are for 50 t and rise with the weight. Above the g limit the airframe takes damage.

## Flying it

1. Get in, switch the power on, then start the four engines. They take two minutes to run up, so start early.
2. Close the cargo doors, set most of the flaps (the AI uses 86 %), line up, full throttle.
3. Raise the nose at about 168 km/h when light, later when heavy. Gear up once clear of the ground, flaps up from about 120 m.
4. Land with full flaps at about 200 km/h. On the ground, throttle to idle and hold **Thrust Decrease** for reverse.

## How it is set up

`R3D_AN12B.et` inherits `R3D_Airplane_Transport_Base.et`. With the mod loaded you can open it in Workbench next to [[Aircraft Setup|Aircraft-Setup]]. Look at:

| Topic | Where in the mod | What to learn from it |
| --- | --- | --- |
| Wings | `ADM_FixedWingSimulation` | Three sections per side, 4.6, 3.9 and 2.9 m chord |
| Engines | four `ADM_EngineComponent` | Power in kW and propeller size give the pull, which falls with speed |
| Instruments | `R3D_AN12B_InstrumentSignalsComponent` | One signal per needle, read by the animation graph |
| Panel lamps | `R3D_PanelLampsComponent` | Groups of lamps by colour, as separate small parts |
| Levers and yokes | `R3D_CockpitControlsAnimComponent` | Core's component moves them; the prefab only names the bones |
| Cargo doors | `R3D_ToggleAircraftRampAction` | One switch that moves two parts: each position sets the doors and, through `LinkedSignal`, the rear panel |
| Paradrops | `R3D_ParatroopDropComponent` | One exit, usable when the doors are between 85 and 101 |
| Turret | `VehParts/Turret/R3D_AN12B_Turret_AM23.et` | A turret with its own seat, hung on the aircraft as a part |
| Sound | `R3D_AN12B_PropSoundComponent` | Built on Core's propeller sound class |
| Supply flights | `Configs/R3D/AirResupply/R3D_AN12B_AirResupply.conf` | Same file as the C-130's, with other door names and side `USSR` |

**The prefab is written by a script.** `tools/make_prefab.py` in the art repository writes `R3D_AN12B.et`. Change values there as well, or the next run takes your change out. Its ramp and side in the supply flight file:

```
m_aFactions {
 "USSR"
}
m_sRampSignal "RampMain"
m_sRampOpenState "Loading Ramps Down"
m_sRampDropState "Open (air drop)"
m_sRampClosedState "Closed"
```

**Two ways to make a version.** The UN aircraft is a small child that only swaps materials. Red 27 has its own hull and parts but keeps the flight model, seats and systems of the standard one.

## Pictures

| | |
| --- | --- |
| ![From the side](images/AN12B_ground_side.png) | ![In flight](images/AN12B_air_front.png) |
| ![Loading ramps down](images/AN12B_ramp.png) | ![Cargo bay](images/AN12B_bay_fwd.png) |
| ![Cockpit](images/AN12B_cockpit.png) | ![Red 27](images/RED27_ground_side.png) |
