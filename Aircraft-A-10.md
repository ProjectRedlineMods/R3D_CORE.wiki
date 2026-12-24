# A-10

Single-seat ground attack jet for the US side in Arma Reforger. Mod: `R3D_A10` (its repository is open to project members only). It is the example for a **combat jet**: straight wings, two engines behind the wing, many store stations and a head-up display.

![A-10 on the ground](images/A10_ground_front.png)

**Contents:** [What it can do](#what-it-can-do) · [Versions](#versions) · [Stats](#stats) · [Flying it](#flying-it) · [How it is set up](#how-it-is-set-up) · [Pictures](#pictures)

## What it can do

- Attack ground targets by day and night, flown by a player or by the AI. Core's [[air support requests|Guide-Air-Operations]] send the AGM-65 version for the US side.
- One gun and 11 store stations. The stations take rocket pods and bomb racks at a helicopter support station. By hand there you can attach them, load and unload single rounds, and take an empty pod or rack off again. Taking one off gives no supplies back.
- Head-up display with speed, height, climb and the aiming symbols, plus a weapon panel.
- Radar warning: a round scope in the cockpit shows where a radar is and how far it has got (search, tracking, lock, incoming), with tones.

![The radar warning scope at two moments](images/A10_warning_scope.png)

*The radar warning scope at two moments*

- Ejection seat, rain on the windscreen and canopy, engine heat haze, position, formation and landing lights.
- Damage to the hull and to each engine counts separately.

## Versions

| Prefab | Loadout |
| --- | --- |
| `Prefabs/Vehicles/FixedWing/A10/A10.et` | Gun; empty stations |
| `Prefabs/Vehicles/FixedWing/A10/A10_Maverick.et` | Gun and one AGM-65 on each of the two rails (stations 3 and 9) |

A layout with Mk82 bombs on two stations and M260 rocket pods on the other nine is ready to use as `VehParts/WeapSystems/A10_Hardpoints_Loaded_Mk82.et`. No aircraft prefab uses it yet.

Store groups, as the pilot steps through them: gun, 2 and 10, 3 and 9, 4 to 8, then 1 and 11. The Maverick version has one more for its two missiles on 3 and 9.

## Stats

These are game values, read from the prefabs merged on 24 December 2026. They are not real-world figures. Speeds are what the autopilot (AI pilot) aims for, not the fastest the aircraft can go.

|  | A-10 |
| --- | --- |
| Crew | 1 pilot |
| Empty weight | 11,300 kg |
| Largest load (stores and people; fuel not counted) | 7,300 kg |
| Fuel | 6,000 l in one tank; spawns with 3,000 l |
| Engines | 2 jets, 40.3 kN each |
| Fuel use per engine | 150 l/h at idle, 750 l/h at full power |
| Engine start | 15 s to run up; the AI waits 20 s before it moves |
| Cruise | 560 km/h |
| Take-off: nose up at | 240 km/h, climb-out at 320 km/h |
| Approach | 260 km/h over the runway, 50 km/h more on the way in |
| Climb and descent (AI) | 25 m/s up, 15 m/s down |
| Steepest bank (AI) | 60° |
| g limit | 7.3 g, and −3 g |
| Take-off weight limit | Arland 15,000 kg · Everon 13,700 kg · NE Airfield runway 11 13,000 kg · Balota runway 12 17,000 kg · elsewhere 20,830 kg |

Above the g limit the airframe takes damage. The weight limits are shown on the [[weight panel|Guide-Aircraft-Equipment#weight-counter-panel]] while on the ground, and stores count toward the weight.

## Flying it

1. Get in, switch the power on, then start both engines.
2. Set half flaps, line up and check the weight panel.
3. Full throttle. Raise the nose at about 240 km/h. Gear up once clear of the ground, flaps up from about 120 m.
4. Land with full flaps at about 260 km/h. The speed brakes are on the outer wings.
5. To eject, hold **Backspace** for one second or use **Eject** at the seat. See [[ejection seats|Guide-Aircraft-Equipment#ejection-seats]].

## How it is set up

`A10.et` inherits `R3D_Airplane_Combat_Base.et`. With the mod loaded you can open it in Workbench next to [[Aircraft Setup|Aircraft-Setup]]. Look at:

| Topic | Where in the mod | What to learn from it |
| --- | --- | --- |
| Wings | `ADM_FixedWingSimulation` | Each side has four sections of the same 3 m chord: two with flaps, one with the aileron and the speed brakes, and the tip. The two fins are two `ADM_Wing` entries with their own rudders. |
| Engines | two `ADM_EngineComponent` | Thrust is placed high and behind the centre, tilted 10°. `m_sHitzone` ties each engine to its own damage zone. |
| Stores | `VehParts/WeapSystems/A10_Hardpoints_base.et` | 12 `WeaponSlotComponent` (gun and 11 stations) and the groups. Loaded versions inherit it and only name the store. |
| Loadout version | `A10_Maverick.et` | A child of `A10.et` that swaps one part. This is the cheapest way to add a loadout. |
| Head-up display | `scripts/Game/…/R3D_A10HUD_*.c`, `A10_HUD_Foreground.et` | An older display made only for this aircraft. For a new one use Core's `R3D_HUDComponent`, as the [[Su-25|Aircraft-Su-25]] does. |
| Radar warning | `R3D_RadarWarningReceiverComponent`, `R3D_RadarWarningDisplayComponent` | A round scope face (`R3D_RadarScopeFace`) on a mesh in the panel |
| Rain | `R3D_WindshieldRainComponent` | Drops and streaks on two meshes. The canopy one follows the `v_canopy` bone. |
| Sound | `R3D_A10EngineAudioComponent`, `R3D_SignalsComponentA10` | An aircraft's own sound component, built on Core's jet class |
| AI air support | `Configs/R3D/AirSupport/R3D_A10_AirSupport.conf` | Prefab, side, crew and mission template in one file |

An example, the right wing's first section with its flap:

```
ADM_ControlSurfaceFlap {
 m_Type Flap
 m_bAutoZero 0
 m_fChordPercent 0.2
 m_fMaxAngle 30
 m_fMaxActuationRate 20
 m_sSignal "FlapInput"
}
```

## Pictures

| | |
| --- | --- |
| ![From behind](images/A10_ground_rear.png) | ![In flight](images/A10_air_front.png) |
| ![Cockpit](images/A10_cockpit.png) | ![In flight from behind](images/A10_air_rear.png) |
