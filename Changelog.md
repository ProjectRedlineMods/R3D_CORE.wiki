# Changelog

R3D Core changes for Arma Reforger (Enfusion), newest first, by merged pull request. Settings marked **opt-in** do nothing until an aircraft prefab sets them.

## December 2026

| PR | Change |
| --- | --- |
| 118 | Ground radar (US and USSR) that searches, tracks and locks, and a radar warning for the pilot: `R3D_RadarWarningReceiverComponent`, a round scope or a lamp panel, and one call for other mods to report their own systems. See [docs/RADAR.md](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/docs/RADAR.md) |
| 117 | Review and refactor. **Aircraft mods must be updated together with Core.** The server checks requests from players' machines (engines, gear, power, stores, cargo, jump mode, missions); parked aircraft sleep after 5 seconds and distant ones send fewer updates; base airplane prefabs for combat and transport aircraft; texts in the language file; test switches do nothing in the normal game. Gamepad: the right shoulder button brakes on the ground and fires in the air |
| 116 | Windshield rain: an offset for the overlay meshes, for versions with a shorter or longer nose |
| 115 | `R3D_MovingPartSoundComponent`: sounds for ramps, doors and canopies that start, move and stop |
| 114 | Joystick, throttle and pedal support for the airplane controls. See [[Joystick, throttle and pedals|Guide-Joystick]] and [docs/JOYSTICK.md](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/docs/JOYSTICK.md) |
| 113 | Autopilot: flaps come up by airspeed, also after a take-off that was cut short or handed over |
| 112 | Autopilot: **opt-in** `m_fFlapsUpSpeed` and `m_fFlapsUpClimb`, so a heavy aircraft keeps its height when the flaps come in |
| 111 | Core holds no aircraft-specific values. Defaults are neutral (payload, reverse thrust, wheel height, seat and cargo positions): **set your own in the aircraft mod**. Air support finds its aircraft through `R3D_AirSupportCatalog` |
| 110 | The pilot seat of a player who lost connection is freed once a friendly player is aboard or at the cockpit |
| 109 | Airfield profile for Kolguyev |
| 108 | Players who join late see running engines at their running speed |
| 107 | Server checks for aircraft movement, signals and levers |
| 106 | Paint versions use the crew and ramp settings of the aircraft they are made from; the shared engine switch still works with one engine failed |
| 105 | Flight model: a stall carries over when another machine takes over the flying; better pitch test output |
| 104 | Tyre screech at touchdown carries further, at half the volume |
| 103 | Air missions: the Engines action waits for the aircraft's start time |
| 102 | Autopilot: checks that the approach is steady, and goes around if not |
| 101 | Airfield profiles for Chernarus Minus: NW Airfield, NE Airfield and Balota |
| 100 | Jump lamps: facing direction and lens parts |
| 99 | Autopilot taxi: takes exits ahead, rounds corners, parks at a heading |
| 98 | Autopilot: steering works on high ground |
| 97 | Autopilot: checks for floating in the flare; gusts no longer cause needless go-arounds |
| 96 | Autopilot: allowances for gusts in rough air |
| 95 | Flight model: pitch response test |
| 94 | Flight model: **opt-in** `m_bFuelAtWing`, the fuel weighs at the wing's centre |
| 92 | Flight model: fixes from the third review |
| 91 | AI air support: requests by radio and map, and fixes to the attack pass |
| 90 | Flight model: **opt-in** `m_fTurbulence`, turbulence that follows the weather |
| 89 | Flight model: **opt-in** `m_bWingFlex`, signals `WingFlexL` and `WingFlexR` for bending wings |
| 88 | Flight model: **opt-in** `m_bAirTemperature`, and `m_bWingGround` for ground effect under each wing |
| 87 | Flight model: **opt-in** `m_bMachLift`, lift at high speed; the autopilot pulls out of a fast dive |
| 86 | Flight model: **opt-in** `m_bPerWing`, left and right wings carry their own load and damage |
| 85 | Flight model: **opt-in** `m_fStallLag`, stalls build up and recover over time |
| 84 | Flight model: **opt-in** `m_bSlipstreamFlow`, propeller slipstream turns the flow |
| 83 | Weight: **opt-in** `m_vSupplyStation` and `m_vFuelStation`, supply and fuel positions for the balance point |
| 82 | Flight model: **opt-in** pitch stability, wing pitching moment and tail downwash |
| 81 | Flight model: stall at the first lift peak, equivalent airspeed |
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
