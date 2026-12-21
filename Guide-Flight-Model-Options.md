# Flight model options

R3D Core's flight model for Arma Reforger (Enfusion) has a set of **opt-in** settings that make an aircraft fly closer to its published figures. Every one of them is off by default: an aircraft that doesn't set them flies exactly as before. Turn them on in your aircraft prefab, one group at a time, and re-test the take-off, circuit and landing after each.

All settings below are listed in full in [[Reference: Flight Model|Reference-Flight-Model]] and [[Reference: Aircraft Systems|Reference-Aircraft-Systems]]. The values in the *Example* column are the ones the R3D aircraft use.

## Engines (`ADM_EngineComponent`)

| Setting | What it does | Example |
| --- | --- | --- |
| `m_fThrustMachLapse` | Jet thrust falls with airspeed: thrust × max(0.05, 1 − lapse × Mach) | A-10 0.75, Su-25 0.35 |
| `m_fThrustDensityExp` | Thrust (or shaft power) × (air density ratio)^exp, so it falls with altitude | 0.7 for jets |
| `m_fShaftPower`, `m_fPropEfficiency` | Propeller pull is capped at efficiency × power / airspeed, with `m_fMaxThrust` as the static pull | C-130, An-12B |
| `m_bPropDiscLimit`, `m_fPropProfileEfficiency` | Propeller pull is also capped by the ideal actuator disc (momentum theory). Needs `m_fShaftPower` and `m_fPropDiameter` | off by default |
| `m_fPropDiameter` | Propeller slipstream raises the airflow over the wing sections behind it (see wing sections below) | |
| `m_fPropIdleDrag` | A running propeller at flight idle drags (dynamic pressure × disc area × coefficient). Fades out by 25 % power | C-130 0.1 |
| `m_fSpoolIdleShare` | Turbine-like throttle response: slow from idle, quicker higher up. Total idle-to-full time is unchanged (`m_fThrottleResponseTime`) | 1 = linear (off) |

## Wings and fuselage (`ADM_FixedWingSimulation`, `ADM_WingSection`)

| Setting | What it does | Example |
| --- | --- | --- |
| `m_iSlipstreamEngine`, `m_fSlipstreamShare` (wing section) | Which engine's propeller blows over this section, and how much of the span is in its slipstream | C-130 inner and outer sections |
| `m_fSlipstreamFactor` | Share of the fully grown slipstream the wing feels; fades in from 10 to 30 m/s | 0.6 |
| `m_fGroundEffect` | Less drag due to lift within about a wingspan of the ground or water (0 off, 1 full) | 1 |
| `m_fInducedDrag` | Drag that comes with lift | C-130 0.75, An-12B 0.65 |
| `m_fMachDragRise`, `m_fCriticalMach` | Frontal drag grows near the speed of sound | jets |
| `m_fVerticalDrag` | Fuselage drag when the air meets it from below or above | |
| `m_aDamageEffects` | Damage to a hit zone (e.g. `Hull`) adds drag and takes lift off one or both wings. Split it over both wings for an even effect | all four aircraft |
| `m_bForcesAtBody` | Applies the forces on the physics body (and samples the airflow there) | all four R3D aircraft |
| `m_fSideDragCoefficient`, `m_fWindStrength` | Side force in a sideslip and how much the wind moves the aircraft. The corrected values are much lower side force and full wind | C-130 0.01582 and 1, An-12B 0.01536 and 1 |

## Weight and balance (`R3D_AircraftMassComponent`)

| Setting | What it does |
| --- | --- |
| `m_bCountStores` | Counts the stores on the hardpoints. Racks, pods and gun rounds add their weight through `R3D_StoreWeightComponent` |
| `m_fStoreDrag` | Air drag of the loaded stores (needs `m_bCountStores`) |
| `m_bStoreImbalance` | An uneven load on the hardpoints pulls the heavier wing down |
| `m_vInertia`, `m_fInertiaMass` | Resistance to turning per axis at a given weight, scaled as the weight changes. A-10: `180000 280000 130000` at 13,700 kg |
| `m_bLoadBalance` | Where the load sits moves the balance point: vehicles and pallets in cargo slots, people in seats and counted stores weigh at their own position. Replaces `m_bStoreImbalance` when both are on. It logs one line each time the placed load changes |

## Ground handling (`ADM_AirplaneControllerComponent`)

| Setting | What it does | Default |
| --- | --- | --- |
| `m_fSteerSlowSpeedKmh` | Full nose wheel angle up to this ground speed | 30 km/h |
| `m_fSteerFastAngle` | Above it the angle limit falls with speed squared, down to this | 8° |

Nose wheel slew curves (`m_fSteeringForwardStrength` and the others) set how fast the wheel follows the keys. Gentler curves make the keyboard easier to hold on the centreline.

## Autopilot (`R3D_AutopilotComponent`)

The autopilot flies AI aircraft, missions, supply flights and air drops. These per-aircraft settings were added for the realism work; the full list is in [[Reference: Aircraft Systems|Reference-Aircraft-Systems]].

| Setting | What it does |
| --- | --- |
| `m_fGainRefSpeed`, `m_fGainMinScale`, `m_fGainMaxScale`, `m_fRollGainRefSpeed` | Gains scale with airspeed, so control feels the same slow and fast |
| `m_fMaxPush`, `m_fStallPullFloor` | Elevator push limit and the pull limit at the stall. Stall recovery itself is on for every aircraft |
| `m_fLowBank` | Bank limit while well below the wanted height (default 15°; the A-10 and Su-25 use 40) |
| `m_bAirspeedSpeeds` | Rotation, take-off reject and speed hold use airspeed instead of ground speed |
| `m_fFlareIdleFrac`, `m_bFlareKeepSpeed` | When power comes off in the flare, and keep the stall margin speed until then |
| `m_bFlareHoldLine`, `m_fDecrabHeight`, `m_fDecrabGain` | Crosswind landings: hold the centreline through the flare, straighten the nose just before touchdown |
| `m_fRolloutSteerLearn`, `m_fRolloutRudderGain`, `m_fRolloutSteerDamping` | Landing roll steering: learn a steady pull, rudder strength, and damping so the nose doesn't weave |
| `m_fAileronTrimRate` | Learns the aileron that holds the wings level against an uneven load |
| `m_fGroundTurnRadius`, `m_fGroundTurnClearance`, `m_fGroundMinRadiusFrac` | Turning round at the runway end after landing. The radius tightens to fit narrow runways (Everon, 40 m) |
| `m_bAimSpeedBrakes`, `m_fAimRudderGain` | AIM dive (AI attack runs): speed brakes hold the commanded speed; optional rudder against the crab |

## Tuning order

1. Weight and inertia (`R3D_AircraftMassComponent`).
2. Engines: thrust, lapse, propeller power and diameter.
3. Drag: frontal, induced, ground effect.
4. Side force and wind.
5. Autopilot: rotation, flare, landing roll and crosswind settings.

Test each step with the same circuit on Arland and Everon, and set the [[weight panel limits|Guide-Aircraft-Equipment#weight-counter-panel]] from the heaviest weight that lifts off inside each runway.
