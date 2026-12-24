# Su-25

Single-seat ground attack jet for the Soviet side in Arma Reforger. Mod: `R3D_SU25` (its repository is open to project members only). It is the example for a **combat jet with modern Core parts**: swept wings, several fuel tanks, needle instruments, and the head-up display built from Core's symbols.

![Su-25 on the ground](images/SU25_ground_front.png)

**Contents:** [What it can do](#what-it-can-do) · [Versions](#versions) · [Stats](#stats) · [Flying it](#flying-it) · [How it is set up](#how-it-is-set-up) · [Pictures](#pictures)

## What it can do

- Attack ground targets with a twin-barrel 30 mm gun, rockets and bombs. The AI has aiming tables for the gun rounds.
- Ten stations. Eight of them take rocket pods and bomb racks at a helicopter support station; the two outermost stay empty for now. By hand there you can attach them, load and unload single rounds, and take an empty pod or rack off again. Taking one off gives no supplies back.
- Head-up display with gun aiming mark, heading, speed in km/h, height in metres, climb and range.
- Working needle instruments in the cockpit.
- Radar warning on a panel of lamps: direction, kind of radar and strength, with tones.

![The radar warning lamps at two moments](images/SU25_warning_lamps.png)

*The radar warning lamps at two moments*

- Ejection seat with its own seat model, opening canopy, engine heat haze, dust and smoke at touchdown, and it can ditch on water.
- Hull, both engines and all three fuel tanks take damage separately.

## Versions

| Prefab | Loadout (besides the gun) |
| --- | --- |
| `Prefabs/Vehicles/FixedWing/Su25/Su25.et` | Empty stations |
| `…/Su25_CAS.et` | 4 × FAB-250 bombs, 4 × B-8M1 rocket pods |
| `…/Su25_Bomber.et` | 4 × FAB-500 and 2 × FAB-250 bombs |
| `…/Su25_Rockets.et` | 6 × B-8M1 and 2 × UB-16 rocket pods |

Store groups, as the pilot steps through them: gun, 2 and 9, 3 and 8, 4 and 7, 5 and 6. FAB-500 does not fit on 2 and 9.

## Stats

These are game values, read from the prefabs merged on 24 December 2026. They are not real-world figures. Speeds are what the autopilot (AI pilot) aims for, not the fastest the aircraft can go.

|  | Su-25 |
| --- | --- |
| Crew | 1 pilot |
| Empty weight | 9,750 kg |
| Largest load (stores and people; fuel not counted) | 4,400 kg |
| Fuel | 3,750 l in three tanks (2,150 + 800 + 800); spawns with 2,812 l |
| Engines | 2 jets, 40.2 kN each |
| Fuel use per engine | 350 l/h at idle, 2,600 l/h at full power |
| Engine start | 15 s to run up; the AI waits 17 s before it moves |
| Cruise | 650 km/h |
| Take-off: nose up at | 230 km/h, climb-out at 380 km/h |
| Approach | 220 km/h over the runway, 20 km/h more on the way in |
| Climb and descent (AI) | 20 m/s up, 15 m/s down |
| Steepest bank (AI) | 60° |
| g limit | 6.5 g |
| Take-off weight limit | no weight panel yet |

Above the g limit the airframe takes damage. Drag rises quickly from about Mach 0.65 (`m_fCriticalMach`).

## Flying it

1. Get in, close the canopy, switch the power on, then start both engines.
2. Set half flaps and line up.
3. Full throttle. Raise the nose at about 230 km/h. Gear up once clear of the ground, flaps up from about 150 m.
4. Land with full flaps at about 220 km/h. The speed brakes open at the wing tips.
5. To eject, hold **Backspace** for one second or use **Eject** at the seat. See [[ejection seats|Guide-Aircraft-Equipment#ejection-seats]].

## How it is set up

`Su25.et` inherits `R3D_Airplane_Combat_Base.et`. With the mod loaded you can open it in Workbench next to [[Aircraft Setup|Aircraft-Setup]]. Look at:

| Topic | Where in the mod | What to learn from it |
| --- | --- | --- |
| Wings | `ADM_FixedWingSimulation` | Three sections per side that get narrower: 3.06, 2.59 and 1.92 m chord. Flaps on the inner two; aileron and speed brakes outside. One fin. |
| High speed | `m_fCriticalMach`, `m_fMachDragRise` | Drag that grows close to the speed of sound |
| Engines | two `ADM_EngineComponent` | Thrust sits on the `exhaust_l` / `exhaust_r` bones, so no positions to type in |
| Fuel | `SCR_FuelManagerComponent` | Three tanks with their own ids and damage zones |
| Head-up display | `R3D_HUDComponent` | One unit (eye position, glass size) and a list of Core symbols: gun mark, heading tape, readouts, climb arc, pitch lines, range dial |
| Instruments | `R3D_Su25InstrumentsComponent` (`scripts/Game/Su25/`) | Works out what each needle shows and hands it to the animation graph as signals |
| Radar warning | `R3D_RadarWarningDisplayComponent` | A lamp panel (`R3D_RadarLampFace`) with one entry per lamp |
| Ejection seat | `R3D_EjectionSeatComponent` | Own seat model, the bone it hides in the cockpit, and where the launch effect starts |
| Loadouts | `VehParts/Su25_Hardpoints_*.et` | One base with all stations and support station actions; each loadout is a small child |
| Sound | `R3D_Su25EngineAudioComponent` | Built on Core's jet class; start-up, whine in front, exhaust behind |
| Loading | `scripts/Game/Su25/R3D_Su25_Preload.c` | Loads the aircraft on the loading screen, so the first one to appear causes no stutter |

An example, the start of its head-up display:

```
R3D_HUDUnit {
 m_sName "Pilot"
 m_vEye 0 2.36 3.545
 m_vEyebox 0.2 0.12 0.3
 m_vFieldOfView 20 20 0
}
```

## Pictures

| | |
| --- | --- |
| ![From behind](images/SU25_ground_rear.png) | ![In flight](images/SU25_air_front.png) |
| ![Cockpit](images/SU25_cockpit.png) | ![In flight from behind](images/SU25_air_rear.png) |
