# Changelog

R3D Core changes for Arma Reforger (Enfusion), newest first, by merged pull request. Settings marked **opt-in** do nothing until an aircraft prefab sets them.

## December 2026

| PR | Change |
| --- | --- |
| 80 | Weight: **opt-in** `m_bLoadBalance`, where the load sits moves the balance point |
| 79 | Propeller: **opt-in** `m_bPropDiscLimit`, pull limited by the ideal disc |
| 78 | Autopilot: **opt-in** `m_bAirspeedSpeeds`, rotation and speed hold by airspeed |
| 77 | Windshield rain classes brought into `update/reforger-latest` |
| 76 | `R3D_` prefix on Core's own class names, RPCs and the fire action. `NwkPlaneMovementComponent` is now `R3D_NwkPlaneMovementComponent`, the fire input is `R3D_VehicleFire`; aircraft mods must use the new names |
| 75 | Autopilot: the turn back on a narrow runway is centred |
| 74 | Bomb explosion effects show for every player and once each; `R3D_StoreWeightComponent` for racks, pods and gun rounds; AI aiming tables for the 30x165 rounds |
| 73 | Autopilot: **opt-in** `m_bFlareHoldLine` and `m_fRolloutSteerDamping` for crosswind landings |
| 72 | Position updates 56 bytes instead of 76 (quaternion rotation), also for parachutes and cargo |
| 71 | Flight simulation step about 16 % cheaper, same flying |
| 70 | Engines: **opt-in** turbine throttle curve `m_fSpoolIdleShare`; aircraft spawned in flight have running engines on every machine |
| 69 | Ejection seats: launch sound, optional seat model, bones and effects per aircraft |
| 68 | `R3D_RackSlotSyncComponent`: racks with more than 8 slots stay right in multiplayer |
| 67 | Autopilot: **opt-in** `m_fAileronTrimRate` against an uneven load |
| 66 | Parachutes: players can cut away; caught in trees until they do |
| 65 | Ejection seats (`R3D_EjectionSeatComponent`); parachutes fall by carried weight and canopy type |
| 64 | Flight model: **opt-in** drag due to lift, Mach drag rise, vertical drag, inertia with weight, flare that keeps its speed |
| 63 | Landing roll steering per aircraft, off by default |
| 62 | Flight model: **opt-in** ground effect, store drag and imbalance, damage effects |
| 61 | AI taxi: primary and secondary runway turnoffs, wheels stay on the paving |
| 60 | Engines: **opt-in** thrust lapse with Mach and altitude, propeller idle drag; firmer taxi braking |
| 59 | Air drop fixes: paratroop group joins, panel rank on clients, landings on roofs |
| 58 | VF-17 panel in the US, USSR and FIA arsenals |
| 57 | Propeller: **opt-in** slipstream over the wing and pull falling with airspeed |
| 56 | Nose wheel angle limited by ground speed |
| 55 | Runway-end taxi turn fits narrow runways (Everon, 40 m) |
| 54 | `R3D_WeightCounterComponent`: pilot's weight panel with takeoff limits per airfield |
| 53 | Airfield config for Everon's main runway |
| 52 | `R3D_WindshieldRainComponent` and wipers |
| 51 | Attack action: gun solution aiming and run-to-run correction |
| 50 | Autopilot: turn at the runway's end after landing; per-aircraft `m_fLowBank` |
| 49 | Attack action: new target each run, racetrack between runs |
| 48 | Resupply: turn at the dump from the far side; runway-end turn after a missed turnoff |
| 46 | `R3D_ExhaustHeatComponent`: exhaust heat haze |
| 45 | Airflow sampled where body-placed forces act |
| 44 | Autopilot AIM dive: speed brakes hold the commanded speed |
| 43 | Air missions: Attack action (work in progress) |
| 42 | Air missions: World Editor air mission editor |
| 41 | Autopilot: speed-scaled gains, stall recovery, `R3D_AircraftOverstressComponent`, trim bindings fixed |
| 40 | Air drops: VF-17 panel supply drop and paradrop requests |
| 39 | Update to Arma Reforger 1.9.0.42 |

How to use the new features: [[Flight Model Options|Guide-Flight-Model-Options]], [[Aircraft Equipment|Guide-Aircraft-Equipment]], [[Air Operations|Guide-Air-Operations]].
