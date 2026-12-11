# Aircraft systems

Optional components that add to the flight model: autopilot, weight, ditching, touchdown effects, propeller blur, cockpit control animation, engine effects and light interlocks.

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_AircraftDitchingComponent](#r3d_aircraftditchingcomponent), [R3D_AircraftMassComponent](#r3d_aircraftmasscomponent), [R3D_AutopilotComponent](#r3d_autopilotcomponent), [R3D_CockpitControlVariable](#r3d_cockpitcontrolvariable), [R3D_CockpitControlsAnimComponent](#r3d_cockpitcontrolsanimcomponent), [R3D_PropBlurEntry](#r3d_propblurentry), [R3D_PropBlurComponent](#r3d_propblurcomponent), [R3D_TouchdownEffectsComponent](#r3d_touchdowneffectscomponent), [R3D_LightInterlockComponent](#r3d_lightinterlockcomponent), [R3D_EffectParticleAircraftEngineAction](#r3d_effectparticleaircraftengineaction)

## R3D_AircraftDitchingComponent

`class R3D_AircraftDitchingComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_AircraftDitchingComponent.c:15](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AircraftDitchingComponent.c#L15)

What happens when an aircraft comes down in the sea. - Ditched: once the water reaches m_fFloodDepth above the aircraft's origin (its lowest point on the wheels), every ADM engine floods and stops for good, and the autopilot lets go. - Sinking: the aircraft is pushed down (m_fSinkWeight of its weight) so it does not float about. - Lost: once the water is m_fSubmergedDepth above the origin (the cabin is full), or m_fMaxFloatTime after ditching, the aircraft is destroyed, and everyone still inside dies: people in its seats and people standing in its hold. Who got out in time swims (vanilla drowning takes over from there). Damage is dealt on the authority (it replicates); the sinking push runs where the physics is simulated. Only the sea counts (lakes and rivers have no height query).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fFloodDepth` | `float` | 1.5 | Water this far above the origin (m) floods the engines: the aircraft has ditched |
| `m_fSubmergedDepth` | `float` | 4 | Water this far above the origin (m) fills the cabin: the aircraft and everyone inside are lost |
| `m_fMaxFloatTime` | `float` | 90 | Lost at the latest this long after ditching, seconds |
| `m_fSinkWeight` | `float` | 0.3 | Downward push while ditched, as a share of the aircraft's weight |
| `m_fCabinHalfWidth` | `float` | 2.5 | Half width of the cabin, metres to either side of the centreline: people further out (under a wing) are outside |
| `m_fWreckCheckTime` | `float` | 60 | After the aircraft is lost, keep drowning anyone in the wreck this long, seconds |
| `m_fInterval` | `float` | 0.25 | How often the water is checked, seconds |

<details><summary>Script functions</summary>

- `bool IsDitched()`: Ditched (in the sea, engines flooded); replicated, so the machine simulating the physics keeps pushing it under
- `bool IsLost()`
- `float GetWaterDepth()`: Water above the aircraft's origin, m (negative: the origin is above the water)

</details>

## R3D_AircraftMassComponent

`class R3D_AircraftMassComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_AircraftMassComponent.c:18](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AircraftMassComponent.c#L18)

Makes an aircraft as heavy as what it carries. The prefab's physics Mass is the empty weight; on top of it come - supplies in its resource store (kg per supply point, vanilla crates weigh about 1.25 kg per supply), - fuel in its fuel tanks (kg per litre), - vehicles attached to it (cargo slots), at their own physics mass, - people in its seats (kg each, with kit), - extra payload a mission or a test sets. Payload is everything but the fuel; it may not pass the maximum payload (loading checks CanCarry). Every machine works the weight out from state it already has replicated (supplies, fuel, attachments, seats), so the physics on the owner and the prediction on the clients agree and nothing extra goes over the network. The mass only changes when the load changes by more than a few kilograms, checked once a second. Replaces R3D_DynamicMassComponent on aircraft: do not use both on one prefab.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fKgPerSupply` | `float` | 1.25 | *Weight.* Weight of one supply point, kg (vanilla crates: 50 kg for 40 supplies) |
| `m_fKgPerLitre` | `float` | 0.8 | *Weight.* Fuel density, kg per litre (jet fuel 0.8) |
| `m_fKgPerPerson` | `float` | 100 | *Weight.* Weight of a person on board with kit, kg |
| `m_fMaxPayload` | `float` | 19051 | *Weight.* Maximum payload, kg (C-130J: 42,000 lb); 0 for no limit |
| `m_fInterval` | `float` | 1 | *Weight.* How often the weight is worked out, seconds |

<details><summary>Script functions</summary>

- `void UpdateMass()`: Work the weight out now and give it to the physics
- `void SetExtraPayload(float kg)`: Extra payload in kg on top of what the aircraft counts itself (mission settings, tests); weighs on every machine where it is set, so set it on all of them (or from replicated mission data)
- `float GetEmptyMass()`
- `float GetPayload()`: Everything carried except the fuel, kg
- `float GetCargoMass()`: Vehicles and pallets in the cargo slots, kg (part of the payload)
- `float GetFuelMass()`
- `float GetTotalMass()`
- `float GetMaxPayload()`
- `float GetKgPerSupply()`
- `bool CanCarry(float kg)`: May this much more be loaded without passing the maximum payload?
- `float GetSupplyRoom()`: How many more supplies fit within the maximum payload (-1: no limit)
- `string DebugState()`

</details>

## R3D_AutopilotComponent

`class R3D_AutopilotComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_AutopilotComponent.c:34](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AutopilotComponent.c#L34)

Flies an ADM aircraft through ADM_AirplaneInput's pilot setters, the way a pilot's stick, pedals and throttle would. Multiplayer and single player: the commands (mode, route, orbit, altitude, speed) are set on the authority (the server, or the single player game) and replicated, and whichever machine simulates the aircraft flies them: the server for an aircraft without a player pilot, otherwise the machine that owns it. While a player in a pilot seat has the controls on that machine the autopilot leaves the controls to them; it picks up again when they leave. R3D_TerrainAwarenessComponent's automatic fly-up still overrides the stick (ADM_AirplaneInput.GetInput).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iPullSign` | `int` | 1 | *Controls.* Elevator input that raises the nose: 1 or -1 |
| `m_iRollRightSign` | `int` | 1 | *Controls.* Aileron input that rolls right: 1 or -1 |
| `m_iYawRightSign` | `int` | 1 | *Controls.* Rudder and nose wheel steering input that turns right: 1 or -1 |
| `m_fApproachSpeed` | `float` | 240 | *Landing.* Final approach speed, gear down and full flaps, km/h |
| `m_fApproachExtra` | `float` | 50 | *Landing.* Extra speed flown until the glide path is captured, km/h |
| `m_iLandingAttempts` | `int` | 2 | *Landing.* Landing attempts before the landing is called off (each failed one is a go-around) |
| `m_fFlareTime` | `float` | 7.5 | *Landing.* Flare: seconds from the flare height to touchdown (C-130 tests: 6.8 s empty, 7.7 s at 59 t) |
| `m_fBrakeDecel` | `float` | 2.8 | *Landing.* Deceleration from the wheel brakes on the runway, m/s2 (about the same at any weight) |
| `m_fReverseForce` | `float` | 40000 | *Landing.* Reverse thrust of all engines together, N (slows a light aircraft more than a heavy one) |
| `m_fTouchdownSpeedShare` | `float` | 0.82 | *Landing.* Touchdown speed as a share of the speed on short final (the flare bleeds speed) |
| `m_fStopMargin` | `float` | 100 | *Landing.* Runway that must be left over at the predicted stop, m; less and it goes around |
| `m_fDecisionHeight` | `float` | 40 | *Landing.* Decision height, wheels above the runway, m: the go-around decision is made above it; below it the landing is committed |
| `m_fGoAroundHeight` | `float` | 300 | *Landing.* Go-around: climb straight ahead to this height above the ground before turning back, m |
| `m_fReferenceMass` | `float` | 0 | *Landing.* Weight the landing speeds are set for, kg; 0: the prefab's physics mass (empty). Heavier flies faster by sqrt(mass / this) |
| `m_fLandingFlaps` | `float` | 1 | *Landing.* Flap lever for the landing, 0..1 (half flaps are set on the way to the final approach) |
| `m_fApproachMargin` | `float` | 5 | *Landing.* Stall margin kept on the approach: speed is added while the wing comes closer to its stall than this, degrees |
| `m_fGlideSlope` | `float` | 3 | *Landing.* Glide path angle, degrees |
| `m_fAimPoint` | `float` | 150 | *Landing.* Aim point: where the glide path meets the runway, metres past the threshold (the flare then carries the aircraft about 250 m further before the wheels touch) |
| `m_fFinalLength` | `float` | 6000 | *Landing.* Length of the straight final approach, metres from the threshold |
| `m_fFlareHeight` | `float` | 12 | *Landing.* Flare height: wheels above the runway, metres |
| `m_fTouchdownPitch` | `float` | 4 | *Landing.* Landing attitude the flare raises the nose to, so the main wheels touch first, degrees |
| `m_fTouchdownSink` | `float` | 1 | *Landing.* Sink rate at touchdown, m/s |
| `m_fAssaultBelow` | `float` | 2000 | *Assault landing.* Runways shorter than this (m) get the assault landing: steep approach, short aim point, little flare, firm touchdown, reverse at once. 0: never; a huge value: always |
| `m_fAssaultGlideSlope` | `float` | 4 | *Assault landing.* Assault landing: glide path angle, degrees |
| `m_fAssaultAimPoint` | `float` | 90 | *Assault landing.* Assault landing: aim point, metres past the threshold |
| `m_fAssaultFlareHeight` | `float` | 9 | *Assault landing.* Assault landing: flare height, wheels above the runway, metres |
| `m_fAssaultTouchdownSink` | `float` | 2.2 | *Assault landing.* Assault landing: sink rate at touchdown (firm, no float), m/s |
| `m_fAssaultFlareTime` | `float` | 3.5 | *Assault landing.* Assault landing: seconds from the flare height to touchdown (for the stop prediction) |
| `m_fAssaultMaxDescent` | `float` | 9 | *Assault landing.* Assault landing: fastest descent, m/s (the steep path at approach speed) |
| `m_fMaxFlarePitch` | `float` | 7 | *Landing.* Highest pitch in the flare (tail strike), degrees |
| `m_fWheelHeight` | `float` | 0.2 | *Landing.* Height of the entity origin above the ground when standing on its wheels, metres |
| `m_fBrakeSpeed` | `float` | 150 | *Landing.* Full wheel brakes below this speed on the rollout (half above it), km/h |
| `m_fMaxBank` | `float` | 45 | *Limits.* Largest bank angle, degrees |
| `m_fMaxPitch` | `float` | 12 | *Limits.* Highest nose-up pitch, degrees |
| `m_fMinPitch` | `float` | -10 | *Limits.* Lowest nose-down pitch, degrees |
| `m_fMaxClimb` | `float` | 6 | *Limits.* Fastest climb, m/s |
| `m_fMaxDescent` | `float` | 7 | *Limits.* Fastest descent, m/s |
| `m_fMinThrottle` | `float` | 0.15 | *Limits.* Lowest throttle in flight |
| `m_fCruiseSpeed` | `float` | 400 | *Defaults.* Speed when none is given, km/h |
| `m_fTerrainClearance` | `float` | 50 | *Terrain.* Height the flight path keeps over the ground ahead (trees and buildings are not seen: allow for them), metres |
| `m_fTerrainLookAhead` | `float` | 25 | *Terrain.* Ground ahead looked at for the terrain floor, seconds of flight |
| `m_fArriveRadius` | `float` | 400 | *Navigation.* A route point counts as reached within this distance, metres |
| `m_fHeadingGain` | `float` | 1.5 | *Navigation.* Bank angle per degree of heading error |
| `m_fAltitudeGain` | `float` | 0.07 | *Gains.* Wanted climb rate per metre of altitude error, 1/s |
| `m_fClimbGain` | `float` | 0.4 | *Gains.* Pitch per m/s of climb rate error, degrees |
| `m_fPitchTrimRate` | `float` | 0.12 | *Gains.* Pitch trim found per m/s of climb rate error and second |
| `m_fPitchGain` | `float` | 0.12 | *Gains.* Elevator per degree of pitch error |
| `m_fPitchDamping` | `float` | 0.08 | *Gains.* Elevator per degree a second of pitch rate (damping) |
| `m_fRollGain` | `float` | 0.04 | *Gains.* Aileron per degree of bank error |
| `m_fRollDamping` | `float` | 0.03 | *Gains.* Aileron per degree a second of roll rate (damping) |
| `m_fMaxAileron` | `float` | 0.5 | *Gains.* Largest aileron input |
| `m_fSpeedGain` | `float` | 0.012 | *Gains.* Throttle per km/h of speed error |
| `m_fThrottleTrimRate` | `float` | 0.006 | *Gains.* Throttle trim found per km/h of speed error and second |
| `m_fClimbThrottle` | `float` | 0.04 | *Gains.* Throttle added per m/s of wanted climb rate |
| `m_fBankPitch` | `float` | 8 | *Gains.* Extra nose-up pitch in a bank, degrees per unit of (load factor - 1): holds the height in turns |
| `m_fAltitudeDeadband` | `float` | 10 | *Smoothing.* Altitude errors smaller than this are eased in gently (no hunting about the target), metres |
| `m_fClimbSlew` | `float` | 1.5 | *Smoothing.* Fastest change of the wanted climb rate, m/s each second |
| `m_fPitchSlew` | `float` | 3 | *Smoothing.* Fastest change of the wanted pitch, degrees a second |
| `m_fBankSlew` | `float` | 10 | *Smoothing.* Fastest change of the wanted bank, degrees a second |
| `m_fStickSmoothing` | `float` | 0.25 | *Smoothing.* Stick smoothing time, seconds |
| `m_fThrottleSlew` | `float` | 0.3 | *Smoothing.* Fastest throttle movement, full travel a second |
| `m_fFloorDecay` | `float` | 3 | *Terrain.* Fastest drop of the terrain floor once past high ground, m/s |
| `m_bStallProtection` | `bool` | 1 | *Limits.* Stall protection: ease the bank and the pull, add power, while the wing nears its stall (ADM_FixedWingSimulation StallMargin) |

<details><summary>Script functions</summary>

- `float WeightFactor()`: Speeds for the same lift at the current weight: sqrt(mass / reference mass), 0.8 .. 1.6
- `bool IsAuthority()`: Commands (authority only: the server, or the single player game) True where the commands can be given
- `void EngageHold(float heading, float altitude, float speedKmh = 0)`: Fly a heading (degrees) at an altitude above sea level (metres) and speed (km/h; 0 for the cruise speed)
- `void EngageRoute(notnull array<vector> points, float speedKmh = 0, bool loop = false)`: Fly through points (x, altitude above sea level, z), at a speed (km/h; 0 for the cruise speed). After the last point it starts again (loop), or orbits the last point.
- `void EngageOrbit(vector centre, float radius, bool right, float altitude, float speedKmh = 0)`: Circle a point (its y is ignored) at a radius (metres), to the right (clockwise seen from above) or left
- `bool IsAssaultLanding()`: The landing profile: normal, or the assault landing for a short runway (steep, short, firm) Short runway: the assault landing (decided from the replicated runway length, so on every machine alike)
- `void EngageLanding(vector threshold, float heading, float length)`: Land on a runway: threshold is the start of the usable runway on its centreline (its y is the runway elevation; 0 or less: the ground there), heading the landing direction (degrees), length the usable metres from the threshold. Flies to a gate m_fFinalLength out on the extended centreline, lowers the gear and flaps, flies the glide path to the aim point, flares, touches down and stops on the runway. Then the autopilot disengages with the parking brake set.
- `float PredictStop(float along, float groundSpeed)`: Where the aircraft would stop (metres past the threshold) if it touched down now or at the aim point, whichever is later: touchdown at m_fTouchdownSpeedShare of the speed now, then braking and reverse thrust. Brakes slow any weight about alike (their grip grows with the weight); reverse thrust is a fixed force, so it slows a heavy aircraft less.
- `bool IsLandingAborted()`: The landing was called off after m_iLandingAttempts tries; the aircraft circles the airfield
- `string GetGoAroundReason()`: Why the last go-around was flown
- `float GetPredictedStop()`: Last predicted stop, metres past the threshold (0 before the short final)
- `void Disengage()`: Leave the controls where they are and stop flying
- `void SetTargets(float altitude, float speedKmh = 0)`: Change the altitude (above sea level) and speed (km/h; 0 to keep it) of whatever is being flown
- `void HotStart(float speedKmh = 0)`: Authority: start in the air: engines running, gear up, flying straight ahead at speedKmh, then hold the heading and present altitude (call another Engage* after this to fly something else)
- `float TurnRadius(float speedKmh)`: Radius of a level turn at the largest bank angle, metres
- `R3D_EAutopilotMode GetMode()`: State
- `bool IsEngaged()`
- `int GetRouteIndex()`: Route point being flown to
- `float GetWantedAltitude()`: Altitude the autopilot is flying to now (the commanded one, or higher over high ground), above sea level
- `float GetTerrainFloor()`: Lowest altitude the flight path keeps over the ground ahead, above sea level
- `R3D_ELandPhase GetLandPhase()`: LAND: where the landing has got to (on the machine flying it)
- `void GetRunwayPosition(out float along, out float off)`: LAND: metres past the threshold along the runway, and off the centreline (+ right)
- `bool IsGlideCaptured()`: LAND: flying the glide path (or below it: flare, rollout)
- `int GetGoArounds()`: LAND: missed approaches flown
- `string DebugState()`

</details>

## R3D_CockpitControlVariable

`class R3D_CockpitControlVariable` · [scripts/Game/Aerodynamics/R3D_CockpitControlsAnimComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_CockpitControlsAnimComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sVariable` | `string` |  | Float variable in the character anim graph (player_main.agr), -1..1, e.g. R3D_YokePitch |
| `m_sSignal` | `string` |  | Vehicle signal it follows, e.g. ElevatorDeflect |
| `m_fFullSignal` | `float` | 25 | Signal value that maps to full travel (variable 1); negative when the signal runs the other way, e.g. -25 for ElevatorDeflect, which is negative when pulling |
| `m_fNegativeScale` | `float` | 1 | Travel for negative signal values, as a share of full travel. Must match the vehicle graph (e.g. 0.35 when the yoke pushes forward less than it pulls) |

## R3D_CockpitControlsAnimComponent

`class R3D_CockpitControlsAnimComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_CockpitControlsAnimComponent.c:30](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_CockpitControlsAnimComponent.c#L30)

Feeds the aircraft's control signals (surface deflections) into the anim graph variables of the characters sitting in the listed compartments, so their hand and foot IK follows the yokes and rudder pedals that the vehicle graph animates from the same signals. The variables are R3D_ ones in player_main.agr, because the engine overwrites the helicopter cyclic variables for whoever sits in the driver (pilot) seat. Visual only: runs on every machine from the replicated signals and does nothing on a dedicated server.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aVariables` | `array<ref R3D_CockpitControlVariable>` |  | Character variables and the signals that drive them |
| `m_aCompartments` | `array<string>` |  | CompartmentUniqueName of the seats whose occupants hold the controls, e.g. Pilot, Copilot |

## R3D_PropBlurEntry

`class R3D_PropBlurEntry` · [scripts/Game/Aerodynamics/R3D_PropBlurComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_PropBlurComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iEngineIndex` | `int` | 1 | Engine index (ADM_EngineComponent m_EngIndex) that turns this propeller |
| `m_sPropSlot` | `string` |  | SlotManagerComponent slot holding the propeller blades. Its entity needs a ParametricMaterialInstanceComponent and a material with AllowUserAlphaBias (plus a noise OpacityMap and AlphaTest for a dithered dissolve). |
| `m_sBlurSlot` | `string` |  | SlotManagerComponent slot holding the blur disc. Its entity needs a ParametricMaterialInstanceComponent and a blur material with AllowUserAlphaBias. |
| `m_sStrikeModel` | `ResourceName` |  | Propeller mesh with bent blades (ground strike), shown in place of the blades once the engine has failed (ADM_EngineComponent.IsFailed) or the propeller part is destroyed (with the aircraft, its hull destruction destroys every slotted part). Same skeleton and import settings as the normal mesh. |

## R3D_PropBlurComponent

`class R3D_PropBlurComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_PropBlurComponent.c:38](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_PropBlurComponent.c#L38)

Propeller blur for fixed-wing aircraft (the helicopter rotor blur swap is not available to them, and pops). For each entry, the blur disc fades in over m_fBlurStartRPM..m_fBlurEndRPM and the blades dissolve over the shorter, later band m_fBladeStartRPM..m_fBladeEndRPM, so the blur covers the dissolve, using the material instance alpha test bias (SetUserAlphaTestParam, 0 = fully shown, 255 = hidden). Both run from the engine's spooled RPM, so the crossfade follows engine spin-up and spin-down smoothly. Visual only: runs on every machine from replicated engine state and does nothing on a dedicated server.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aProps` | `array<ref R3D_PropBlurEntry>` |  | One entry per propeller |
| `m_fBlurStartRPM` | `float` | 180 | RPM where the blur disc starts to appear |
| `m_fBlurEndRPM` | `float` | 320 | RPM where the blur disc is fully shown |
| `m_fBladeStartRPM` | `float` | 220 | RPM where the blades start to dissolve. Keep this band short and late, so the blur already covers the dissolve. |
| `m_fBladeEndRPM` | `float` | 300 | RPM where the blades are at their least visible |
| `m_fBladeKeep` | `float` | 0 | How much of the blades stays visible over the blur at full RPM (0 = blades fully dissolve) |

<details><summary>Script functions</summary>

- `float GetBlurAmount(int entry)`: 0 = no blur, 1 = blur fully shown
- `float GetBladeFade(int entry)`: 0 = blades fully shown, 1 = blades dissolved
- `bool IsStruck(int entry)`: True while entry's propeller shows its bent (ground strike) mesh

</details>

## R3D_TouchdownEffectsComponent

`class R3D_TouchdownEffectsComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_TouchdownEffectsComponent.c:13](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_TouchdownEffectsComponent.c#L13)

Landing touchdown effects for wheeled aircraft. A wheel coming down from the air at speed touches the runway standing still and is spun up by the tyre's grip in a fraction of a second: the tyre slides, smokes and chirps. The machine simulating the aircraft (its wheel contacts are real there) sees each wheel touch down and sends the contact point and an intensity to everyone (unreliable RPC, at most one per wheel and landing); every machine with a screen spawns the smoke there and plays the vehicle sound component's skid event for a moment. A dedicated server only relays.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSmokeEffect` | `ResourceName` | {CB7FF9B17383E587}Particles/Vehicle/R3D_Tyre_Touchdown_Smoke.ptc | Smoke at the tyre's contact point |
| `m_sSkidEvent` | `string` | SOUND_TIRE_SKID_FRONT_LEFT_LP | Skid sound event on the vehicle sound component; empty for none |
| `m_sSkidSignal` | `string` | Skid | Sound signal the skid event's volume follows (held at the touchdown intensity while it plays) |
| `m_fChirpTime` | `float` | 0.35 | How long the chirp plays, seconds |
| `m_fMinSpeed` | `float` | 90 | No effect below this ground speed, km/h |
| `m_fMaxSpinShare` | `float` | 0.5 | Effect only while the wheel turns slower than this share of its rolling speed (it still has to spin up) |
| `m_fMinAirTime` | `float` | 1 | The wheel must have been off the ground this long first (no effect for bumps), seconds |

<details><summary>Script functions</summary>

- `int GetChirpCount()`: Chirps playing now (tests)
- `int GetTouchdownCount()`: Wheel touchdowns seen on this (simulating) machine (tests)

</details>

## R3D_LightInterlockComponent

`class R3D_LightInterlockComponent` : `ScriptComponent` · [scripts/Game/Vehicles/R3D_LightInterlockComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_LightInterlockComponent.c#L9)

Authority-side interlock: while any signal is above m_fMaxValue the light type is forced off. If it was on (or switched on meanwhile), it comes back on once every signal is within the limit again. Light state replicates through the light manager, so only the server checks.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eLightType` | `ELightType` | 9 | Light type held off (9 = HiBeam, the landing lights) |
| `m_aSignals` | `array<string>` |  | Vehicle signals that must all be at most Max Value for the lights to work, e.g. GearMainL GearMainR |
| `m_fMaxValue` | `float` | 5 | Highest signal value that still allows the lights, e.g. 5 deg of a gear that reads 0 down and 90 up |
| `m_fCheckInterval` | `float` | 0.25 | Seconds between checks |

<details><summary>Script functions</summary>

- `bool IsAllowed()`: True while the interlock lets the lights work

</details>

## R3D_EffectParticleAircraftEngineAction

`class R3D_EffectParticleAircraftEngineAction` : `SCR_BaseEffectParticleAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_EffectParticleAircraftEngineAction.c:8](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_EffectParticleAircraftEngineAction.c#L8)

Effect module action for SCR_BaseEffectManagerComponent on ADM aircraft: plays the module's particle while one ADM_EngineComponent turns (RPM above a fraction of its idle RPM) and stops it when the engine winds down. Use one module per engine exhaust, each with this action and the engine's m_EngIndex. A damage range picks which module plays: e.g. the clean exhaust below 0.5 damage and a second module with thick smoke (m_bWhileStopped, so a failed engine keeps smoking) from 0.5 up.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iEngineIndex` | `int` | 1 | m_EngIndex of the ADM_EngineComponent this exhaust belongs to |
| `m_fOnFraction` | `float` | 0.5 | The effect plays while the engine RPM is above this fraction of its idle (min) RPM |
| `m_fMinDamage` | `float` | 0 | Plays only with engine damage (ADM_EngineComponent.GetDamage) at or above this |
| `m_fMaxDamage` | `float` | 1.01 | Plays only with engine damage below this |
| `m_bWhileStopped` | `bool` | 0 | Keep playing after the engine stops (smoke from a damaged or failed engine) |

<details><summary>Script functions</summary>

- `void Init(notnull SCR_EffectModule module)`
- `void DeInit()`
- `bool IsPlaying()`: True while this module's particle plays
- `void Update()`

</details>
