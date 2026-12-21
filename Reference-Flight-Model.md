# Flight model (ADM)

The aerodynamics: wings, control surfaces, engines, landing gear, the controller and pilot input, and the multiplayer movement sync. Every R3D aircraft has these. See [[Aircraft Setup|Aircraft-Setup]] for how they fit together.

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [ADM_AirplaneControllerComponent](#adm_airplanecontrollercomponent), [ADM_AirplaneInput](#adm_airplaneinput), [ADM_ControlSurface](#adm_controlsurface), [ADM_ControlSurfaceDragDevice](#adm_controlsurfacedragdevice), [ADM_ControlSurfaceFlap](#adm_controlsurfaceflap), [ADM_DamageEffect](#adm_damageeffect), [ADM_EngineComponent](#adm_enginecomponent), [ADM_FixedWingSimulation](#adm_fixedwingsimulation), [ADM_GasTurbineEngineComponent](#adm_gasturbineenginecomponent), [ADM_InternationalStandardAtmosphere](#adm_internationalstandardatmosphere), [ADM_LandingGear](#adm_landinggear), [ADM_PropulsionComponent](#adm_propulsioncomponent), [ADM_RigidbodyComponent](#adm_rigidbodycomponent), [ADM_SubstepSpringComponent](#adm_substepspringcomponent), [ADM_Wing](#adm_wing), [ADM_WingSection](#adm_wingsection), [R3D_AircraftFrameComponent](#r3d_aircraftframecomponent), [R3D_AircraftOverstressComponent](#r3d_aircraftoverstresscomponent), [R3D_NwkPlaneMovementComponent](#r3d_nwkplanemovementcomponent), [R3D_Math](#r3d_math), [R3D_Physics](#r3d_physics), [ADM_FixedWingSimulationSystem](#adm_fixedwingsimulationsystem)

## ADM_AirplaneControllerComponent

`class ADM_AirplaneControllerComponent` : `CarControllerComponent` · [scripts/Game/Aerodynamics/ADM_AirplaneControllerComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_AirplaneControllerComponent.c#L9)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fTrimVelocityAdjustment` | `float` | 0.1 | *Fixed Wing Simulation.* Adjustment on actuation velocity when applying trim |
| `m_fThrustVelocity` | `float` | 0.01 | *Fixed Wing Simulation.* How much the throttle moves per input update while its key is held (not scaled by frame time) |
| `m_bAutoZeroSteerAngle` | `bool` | 1 | *Fixed Wing Simulation.* Return steering to zero when no input applied. |
| `m_fMaxSteerAngle` | `float` |  | *Fixed Wing Simulation.* Max angle defined in vehicle wheeled simulation steering component. THIS MUST MATCH FOR STEERING STRENGTH TO BE MAPPED CORRECTLY! |
| `m_fSteerFastAngle` | `float` | 8 | *Fixed Wing Simulation.* Smallest nose wheel angle limit at speed, degrees: above m_fSteerSlowSpeedKmh the limit falls as 1 / speed squared (the same sideways grip at any speed) down to this. 0 or less turns the speed limit off. |
| `m_fSteerSlowSpeedKmh` | `float` | 30 | *Fixed Wing Simulation.* Ground speed up to which the full m_fMaxSteerAngle is allowed [km/h] |
| `m_fSteeringForwardStrength` | `Curve` |  | *Fixed Wing Simulation.* Steering speed when actively steering away from center [km/h deg/s] |
| `m_fSteeringBackwardStrength` | `Curve` |  | *Fixed Wing Simulation.* Steering speed when actively steering away toward center [km/h deg/s] |
| `m_fSteeringCenterStrength` | `Curve` |  | *Fixed Wing Simulation.* Steering speed when no steering applied [km/h deg/s] |
| `m_fMinZoomFOV` | `float` | 30 | *Fixed Wing Simulation.* degrees |

<details><summary>Script functions</summary>

- `ADM_FixedWingSimulation GetFixedWingSimulation()`
- `ADM_AirplaneInput GetAirplaneInput()`
- `array<ADM_EngineComponent> GetEngines()`
- `void OnAircraftDestroyed()`: The aircraft is destroyed (ADM_FixedWingSimulation.OnDestroyed): engines, APU and electrics go off with it, so their sounds stop (the engine components stop their own RPM). Runs wherever the destruction is seen; the signals and switches are also replicated from the server.
- `bool IsAirplaneEngineOn()`
- `bool GetAPUStatus()`
- `bool GetPowerStatus()`
- `bool IsGearDeployed()`
- `void ResetTrim()`
- `void UpdateFOV(float fovZoom)`
- `void Rpc_Server_ToggleEngine(int idx)`
- `void Rpc_Server_ToggleAPU()`
- `void Rpc_Server_TogglePower()`
- `void Rpc_Server_SetSignalValue(string name, float value)`
- `void StartEngines()`: Authority: power, APU and every engine running at this throttle, gear up: an aircraft that starts in the air Authority: switches the power and every engine on the way a pilot does, so they spool up to idle over their m_fSpinUpTime with the start-up sound (HotStart puts them at running speed at once, for aircraft spawned flying)
- `void OnEngineStoppedByItself()`: Authority: an engine stopped by itself (out of fuel, failed). The aircraft's own "engines on" flag and signal follow the engines, so the start action works again after refuelling. The vanilla wheeled engine is left running: with it off the wheels are held on full brake, which is not wanted on an aircraft still rolling or flying.
- `bool IsAnyEngineOn()`: True when at least one engine is switched on (running or spooling up). The controller's own engine flag can still say "on" after every engine has stopped by itself (out of fuel, failed).
- `bool AreEnginesAtIdle()`: True when every engine that is switched on has spooled up to idle (and at least one is on)
- `void HotStart(float throttle, bool gearUp = true)`
- `void ToggleGear()`
- `void Rpc_Server_ToggleGear()`

</details>

## ADM_AirplaneInput

`class ADM_AirplaneInput` : `ScriptComponent` · [scripts/Game/Aerodynamics/ADM_AirplaneInput.c:23](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_AirplaneInput.c#L23)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fParkingBrakeHoldKmh` | `float` | 5 | Parking/hand brake locks the wheels only at or below this speed (km/h); above it they apply full wheel brakes |
| `m_fIdleGateTime` | `float` | 0.4 | Seconds to hold the throttle back at idle before it goes into reverse |

<details><summary>Script functions</summary>

- `float GetInput(ADM_InputType type)`
- `void SetPilotControls(float aileron, float elevator, float rudder)`: An autopilot or AI pilot (R3D_AutopilotComponent) flies the aircraft through these, on the machine that simulates it: the server for an AI-flown aircraft in multiplayer, the player's own machine in single player. The player's input handlers only act for a player in a pilot seat on that machine, so the two never fight while no player flies. The levers set here are shared like a player's (m_fSharedThrust), so a player taking the seat carries on. Stick and pedals, -1..1 (the same values the pilot's axes give)
- `void SetPilotThrust(float thrust)`: Throttle lever position, ReverseLimit()..1
- `void SetPilotFlaps(float flap)`: Flap lever -1..1 (the flaps travel toward input * max angle) 0 means flaps up: a flap surface that does not auto-zero HOLDS its angle on an input of exactly 0 (the lever's "no input"), so 0 here is passed on as a hair below it, which sends the flaps to their retracted angle
- `void SetPilotSpeedBrake(float brake)`: Speed brake lever -1..1 for the autopilot: above 0 out by that share, -1 fully in (a speed brake that holds its angle on 0 needs -1 to come back in; 0 afterwards leaves it there)
- `void SetPilotBrakes(float wheel, bool parking)`: Toe brakes 0..1 and the parking brake
- `void SetPilotSteer(float steer)`: Nose wheel steering -1..1, applied at once
- `float GetSteerLimit()`: Nose wheel angle limit for the current ground speed, degrees: full angle when taxiing, then falling as 1 / speed squared (the same sideways grip at any speed) to m_fSteerFastAngle (a keyboard tap at takeoff speed cannot put 20 degrees on; a 60 degree A-10 wheel allows 15 at 60 km/h and 8 from 82 km/h)
- `float GetThrustLever()`: Throttle lever position
- `bool HasAnyInput()`
- `void AileronInput(float aileron = 0.0, EActionTrigger reason = 0)`
- `void ElevatorInput(float elevator = 0.0, EActionTrigger reason = 0)`
- `void RudderInput(float rudder = 0.0, EActionTrigger reason = 0)`
- `void ThrustInput(float thrust = 0.0, EActionTrigger reason = 0)`
- `float ReverseLimit()`: Lowest throttle input now: -1 with reverse-capable engines on the ground, otherwise 0
- `void SpeedBrakeInput(float airBrake = 0.0, EActionTrigger reason = 0)`
- `void FlapInput(float flap = 0.0, EActionTrigger reason = 0)`
- `void ToggleGear(float gear = 0.0, EActionTrigger reason = 0)`
- `void TrimReset(float trimReset = 0.0, EActionTrigger reason = 0)`
- `void Steering(float steering = 0.0, EActionTrigger reason = 0)`
- `void WheelBrake(float wheelBrake = 0.0, EActionTrigger reason = 0)`
- `void HandBrake(float handBrake = 0.0, EActionTrigger reason = 0)`
- `void ParkingBrake(float parkingBrake = 0.0, EActionTrigger reason = 0)`
- `void TrimModifier(float trimModifier = 0.0, EActionTrigger reason = 0)`
- `void AdjustFOV(float input = 0.0, EActionTrigger reason = 0)`
- `void WeaponFire(float value = 0.0, EActionTrigger reason = 0)`
- `void SetAutopilotFire(bool held)`: Authority: hold (true) or release the trigger of the selected weapon group for an AI-flown aircraft. Stores (bombs, rocket pods) release once per press, as for a player; guns fire while held.
- `bool IsAutopilotFiring()`
- `bool SetAutopilotWeaponGroup(int index)`: Authority: select a weapon group of the pilot's weapons rack by index (as listed on the rack); false if none
- `void OnStoreLaunched(IEntity projectile, vector direction, vector velocity, IEntity store)`: Server: a store's projectile was launched; launch it on the clients too
- `bool IsWeaponFireInput()`
- `float GetTrimModifier()`
- `float GetFOVZoom()`
- `bool IsControlActive()`
- `void UpdateSteering(float timeSlice)`
- `bool GetSharedSurfaceAngle(int i, out float angle)`: The angle the machine simulating the aircraft last shared for control surface i (in GetControlSurfaces order); false if it has not shared one
- `void EOnDiag(IEntity owner, float timeSlice)`

</details>

## ADM_ControlSurface

`class ADM_ControlSurface` · [scripts/Game/Aerodynamics/ADM_ControlSurface.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_ControlSurface.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Type` | `ADM_InputType` |  | Which pilot input moves it: Aileron, Elevator, Rudder, Flap or Speedbrake |
| `m_bInvertInput` | `bool` |  | Move the surface the other way (e.g. the left aileron) |
| `m_bAutoZero` | `bool` | 1 | Automatically return to zero when no input |
| `m_fChordPercent` | `float` |  | Width of control surface in terms of % chord |
| `m_fMinAngle` | `float` |  | degrees |
| `m_fMaxAngle` | `float` |  | degrees |
| `m_fMaxActuationRate` | `float` |  | degrees/sec |
| `m_sSignal` | `string` |  | Vehicle signal set to the surface angle in degrees, for the animation |

<details><summary>Script functions</summary>

- `void ResetZeroAngle()`
- `void Update(float timeSlice, float input, bool trim = false, float trimAdjVel = 1)`
- `float GetAngle()`
- `float GetDeltaAoA(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`: Control surfaces essentially change the camberline of the airfoil, resulting in a new AoA.
- `float GetDeltaCL(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`
- `float GetDeltaCD(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`

</details>

## ADM_ControlSurfaceDragDevice

`class ADM_ControlSurfaceDragDevice` : `ADM_ControlSurface` · [scripts/Game/Aerodynamics/ADM_ControlSurface.c:107](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_ControlSurface.c#L107)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vDragCurve` | `Curve` |  | Extra drag coefficient against the surface deflection, degrees |

<details><summary>Script functions</summary>

- `float GetDeltaCD(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`

</details>

## ADM_ControlSurfaceFlap

`class ADM_ControlSurfaceFlap` : `ADM_ControlSurfaceDragDevice` · [scripts/Game/Aerodynamics/ADM_ControlSurface.c:128](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_ControlSurface.c#L128)

A flap adds lift at the same angle of attack (camber; a Fowler flap also adds area), from its lift curve: the section's maximum lift rises by about that much. Its stall comes only a little earlier: m_fStallDrop shifts the section's curves by up to that many degrees (adding a little lift before the stall too). The other surfaces turn their whole deflection into angle of attack; for a flap that made the flapped section stall several degrees sooner than a clean one (5 deg at half flap on the C-130), so flaps cut the stall margin. The added lift stays past the stall.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vLiftCurve` | `Curve` |  | Lift added to the section by the flap against its deflection, degrees (a 2D coefficient: the wing's aspect-ratio factor applies to it) |
| `m_fStallDrop` | `float` | 2 | Degrees by which the section stalls earlier at full deflection (in proportion below it) |

<details><summary>Script functions</summary>

- `float GetDeltaAoA(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`
- `float GetDeltaCL(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`

</details>

## ADM_DamageEffect

`class ADM_DamageEffect` : `Managed` · [scripts/Game/Aerodynamics/ADM_DamageEffect.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_DamageEffect.c#L5)

What damage to one hit zone does to the way the aircraft flies: drag at a point (torn skin, a bent panel) and lift lost on one wing. Both grow with the health the zone has lost, from a fifth of it on. The machine simulating the aircraft reads the zone's replicated health, so nothing extra goes over the network.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sHitzone` | `string` |  | Hit zone (name in the damage manager) |
| `m_vPosition` | `vector` | 0 0 0 | Where the drag acts, model space: off the centreline it also yaws the aircraft |
| `m_fDragArea` | `float` | 1 | Drag area x drag coefficient with the zone destroyed, m^2 |
| `m_iWing` | `int` | -1 | Wing (index in Wings) that loses lift, -1: none |
| `m_fLiftLoss` | `float` | 0 | Share of that wing's lift lost with the zone destroyed |

<details><summary>Script functions</summary>

- `float GetAmount(SCR_DamageManagerComponent manager)`: 0 (undamaged, or under a fifth of the health lost) .. 1 (destroyed)

</details>

## ADM_EngineComponent

`class ADM_EngineComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Aerodynamics/ADM_EngineComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_EngineComponent.c#L9)

A brief explanation of what this component does. The explanation can be spread across multiple lines. This should help with quickly understanding the script's purpose.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_EngIndex` | `int` |  | Engine number, unique on the aircraft. Starts at 1: the signals are named after it (IntakeRotation1, PropPitch1) |
| `m_vThrustInfo` | `PointInfo` |  | Where the thrust acts and which way (point and direction in model space): the propeller hub or the nozzle |
| `m_fMaxThrust` | `float` |  | Thrust at full throttle, newtons |
| `m_fShaftPower` | `float` | 0 | Propeller shaft power, kW: the pull falls off with airspeed as efficiency x power / speed once that is below m_fMaxThrust (the static pull). 0: the same pull at any speed |
| `m_fPropEfficiency` | `float` | 0.8 | Propeller efficiency at speed, 0..1 (with m_fShaftPower) |
| `m_fPropDiameter` | `float` | 0 | Propeller diameter, m: its slipstream raises the airflow over the wing sections behind it (ADM_WingSection m_iSlipstreamEngine). 0: no slipstream |
| `m_fThrustMachLapse` | `float` | 0 | Jet thrust lost per Mach of airspeed along the thrust line: thrust x max(0.05, 1 - lapse x Mach). About 0.6 for a high-bypass turbofan, 0.2 for a low-bypass one, 0: the same thrust at any speed |
| `m_fThrustDensityExp` | `float` | 0 | Thrust (or shaft power) scales with (air density / sea-level density) ^ this. About 0.7 for jets, 1 for piston and turboprop power, 0: no change with altitude |
| `m_fPropIdleDrag` | `float` | 0 | Drag coefficient of the propeller disc at flight idle (with m_fPropDiameter): a running propeller at idle pitch holds the aircraft back by this x dynamic pressure x disc area, fading out as the power comes up. About 0.1 for a turboprop, 0: none |
| `m_bPropDiscLimit` | `bool` | 0 | Propeller pull also limited by the ideal disc (momentum theory, with m_fShaftPower and m_fPropDiameter): the power must also speed up the air through the disc, so near the static pull and at low speed the pull is less than efficiency x power / speed. Off: only that limit (the old behaviour) |
| `m_fPropProfileEfficiency` | `float` | 0.85 | With m_bPropDiscLimit: share of the shaft power the blades turn into ideal disc work (blade drag and swirl lost), 0..1. The disc loss itself comes from momentum theory, so this is above m_fPropEfficiency |
| `m_fMinThrottle` | `float` | 0 | Lowest throttle the engine runs at, 0..1: a lower input is clamped up to it (the engine keeps running) |
| `m_fMaxThrottle` | `float` | 1 | Highest throttle, 1..2: a higher input is clamped down to it. The pilots throttle (ADM_AirplaneInput) only goes to 1, so values above 1 need your own input |
| `m_sHitzone` | `string` |  | Hit zone of this engine (e.g. Engine_01): once its damage reaches Fail Damage the engine stops, and will not restart until repaired below that damage |
| `m_fMinRPM` | `float` |  | Engine RPM at idle (sound and animation) |
| `m_fMaxRPM` | `float` |  | Engine RPM at full power (sound and animation) |
| `m_fSpinUpTime` | `float` | 0 | Seconds to spool from stopped to m_fMinRPM after the engine starts (0 = instant) |
| `m_fSpinDownTime` | `float` | 0 | Seconds to wind down from m_fMinRPM to stopped after the engine shuts off (0 = instant) |
| `m_fThrottleResponseTime` | `float` | 0 | Seconds for the engine power to follow a full throttle change (0 = instant). RPM, blade pitch, thrust and the engine sound all follow this one spooled power, so they stay in step. Power holds at idle until the engine is spooled up. |
| `m_fSpoolIdleShare` | `float` | 1 | How a turbine follows the throttle: the speed of the power change at idle as a share of that at full power (with m_fThrottleResponseTime, which stays the time from idle to full). Below 1 it picks up slowly from idle and quicker higher up, and drops fast first on the way down. 1: the same speed throughout |
| `m_fMaxRotationPerFrame` | `float` | 0 | Largest turn of the rotation signal per frame in degrees, so propeller blades don't strobe at high RPM (0 = no limit). Keep it below half the blade spacing, e.g. 25 for six blades. |
| `m_fFeatherPitch` | `float` | 0 | *Propeller pitch.* Propeller blade angle in degrees when the engine is off (feathered). 0 = no PropPitch signal. Published as signal PropPitch<index> for the anim graph to turn the blade bones. |
| `m_fIdlePitch` | `float` | 0 | *Propeller pitch.* Blade angle in degrees with the engine running at zero throttle |
| `m_fMaxPitch` | `float` | 0 | *Propeller pitch.* Blade angle in degrees at full throttle |
| `m_fPitchRate` | `float` | 15 | *Propeller pitch.* How fast the blades turn to a new angle, degrees per second (0 = instant) |
| `m_fReverseThrust` | `float` | 0 | *Reverse.* Reverse: throttle input below 0 (on the ground only, see ADM_AirplaneInput) runs from idle through ground idle (beta, no thrust) to full reverse at -1. Thrust at full reverse as a fraction of m_fMaxThrust; 0 = no reverse |
| `m_fGroundIdleInput` | `float` | -0.5 | *Reverse.* Throttle input at ground idle: above it (up to 0) the blades only flatten, below it reverse thrust builds |
| `m_fReversePitch` | `float` | -10 | *Reverse.* Blade angle in degrees at full reverse |
| `m_fFailDamage` | `float` | 0.75 | *Damage.* Damage (0..1 of the m_sHitzone hit zone's health lost) at which the engine fails: it shuts down and cannot be started again until repaired. Effects key off GetDamage too (thick exhaust smoke from 0.5, bent propeller once failed). |
| `m_fFailSpinDownTime` | `float` | 1.5 | *Damage.* Seconds a failed engine takes to stop from where it was (it seizes and the bent propeller stops almost at once) |
| `m_fFuelBurnIdle` | `float` | 0 | *Fuel.* Fuel burned at idle power, litres per hour (times the game's global fuel consumption scale, as for vanilla vehicles). 0 with m_fFuelBurnMax 0 = this engine uses no fuel. Drawn evenly from every tank of the vehicle's FuelManagerComponent that still has fuel; the engine flames out when they are all dry and will not start without fuel. |
| `m_fFuelBurnMax` | `float` | 0 | *Fuel.* Fuel burned at full power (and full reverse), litres per hour |

<details><summary>Script functions</summary>

- `int GetIndex()`
- `float GetSlipstreamPressure()`: The pressure the propeller's thrust adds over its disc, Pa (thrust / disc area): the fully grown slipstream's dynamic pressure is the free stream's plus this (actuator disc). 0 with no propeller diameter, or in reverse
- `void Simulate(IEntity owner, float timeSlice)`
- `float GetThrustNewtons()`: The pull now, newtons (negative in reverse), with the propeller's fall-off with airspeed
- `float DiscPull(float power, float v, float rhoA, float guess)`: The most an ideal propeller disc pulls with this power, newtons: momentum theory, power = pull x (v + w), with the speed added at the disc w = (sqrt(v^2 + 2 pull / (rho A)) - v) / 2. Solved by iteration from the guess; rhoA = air density x disc area. Static (v 0): (2 rho A power^2)^(1/3)
- `float GetThrustFraction()`: Thrust as a fraction of m_fMaxThrust, negative in reverse. A propeller with pitch set up pulls by its actual blade angle and speed, the same state GetPropLoad (and so the sound) reads; other engines by the spooled power.
- `float GetThrottle()`: Throttle as set (lever position), before the engine spools to it
- `float GetPower()`: Spooled throttle, -1..m_fMaxThrottle: what RPM, blade pitch and thrust follow
- `float GetPitch()`: Blade angle in degrees (feathered when the engine is off); 0 when the engine has no pitch set up
- `bool HasPitch()`: True when the engine drives a PropPitch signal (m_fFeatherPitch set)
- `float GetIdlePitch()`
- `float GetMaxPitch()`
- `float GetPropLoad()`: How hard the propeller is working, 0..1: blade angle from idle to max pitch, scaled by (RPM / idle RPM)^2 as the blade's air load grows with the square of its speed. 0 with the engine off (windmilling or feathering).
- `float GetReverse()`: How far into reverse the throttle is, 0 at ground idle and above, 1 at full reverse
- `float ReverseBite()`: How far the blades have turned from the ground idle angle to the reverse angle, 0..1 (1 without pitch set up)
- `bool CanReverse()`: True when this engine has a reverse range (m_fReverseThrust set)
- `float GetRPM()`: Current (spooled) RPM; 0 when stopped
- `float GetMinRPM()`
- `float GetMaxRPM()`
- `bool GetEngineStatus()`
- `bool IsAtIdle()`: Running and spooled up to idle (m_fSpinUpTime after the start): only from here does it give thrust
- `float GetDamage()`: Damage to the engine, 0 (intact) .. 1 (destroyed): health lost from the m_sHitzone hit zone; 0 without one
- `bool IsWrecked()`: True once the whole aircraft is destroyed: every engine stops at once and cannot be started
- `bool IsFailed()`: True once damage reaches m_fFailDamage, or the engine has been flooded: the engine stops and cannot be started
- `void Flood()`: Authority: the engine went under water (ditching). It stops and never starts again; the engine state replicates.
- `bool IsFlooded()`
- `float GetFailDamage()`
- `bool UsesFuel()`: True when this engine burns fuel (m_fFuelBurnIdle or m_fFuelBurnMax set) and the vehicle has a fuel manager
- `bool HasFuel()`: False when the engine uses fuel and every tank is dry
- `float GetFuelFlow()`: Litres per hour at the current power (before the global consumption scale); 0 when off
- `HitZone GetHitZone()`: The engine's hit zone (m_sHitzone), null when none is set
- `void HotStart(float throttle)`: Authority: the engine is already running at this throttle (an aircraft that starts in the air)
- `void SetEngineStatus(bool status)`
- `void Rpc_Owner_SetEngineStatus(bool status)`
- `void DrawDebug(IEntity owner)`

</details>

## ADM_FixedWingSimulation

`class ADM_FixedWingSimulation` : `ScriptGameComponent` · [scripts/Game/Aerodynamics/ADM_FixedWingSimulation.c:6](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_FixedWingSimulation.c#L6)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Wings` | `array<ref ADM_Wing>` |  | *Fixed Wing Simulation.* Contains wing sections which form the entire wing |
| `m_pAerodynamicCenterOffset` | `PointInfo` |  | *Fixed Wing Simulation.* Offset for aerodynamic center. For drag calculation. |
| `m_fFrontalDragArea` | `float` |  | *Fixed Wing Simulation.* Fuselage area seen from the front, m² (drag acts against the aircrafts nose direction) |
| `m_fFrontalDragCoefficient` | `float` |  | *Fixed Wing Simulation.* Drag coefficient of the fuselage from the front |
| `m_fSideDragArea` | `float` |  | *Fixed Wing Simulation.* Fuselage area seen from the side, m² (drag in a sideslip) |
| `m_fSideDragCoefficient` | `float` |  | *Fixed Wing Simulation.* Drag coefficient of the fuselage from the side |
| `m_fVerticalDrag` | `float` | 0 | *Fixed Wing Simulation.* Fuselage drag when the air meets it from below or above (a high angle of attack, a hard pull): drag area x drag coefficient seen from below, m^2. 0: none (aircraft tuned without it) |
| `m_fMachDragRise` | `float` | 0 | *Fixed Wing Simulation.* Drag rise near the speed of sound: how much the frontal drag grows, as a share of itself, from m_fCriticalMach to Mach 1.05 (2: three times as much). 0: none (aircraft tuned without it) |
| `m_fCriticalMach` | `float` | 0.7 | *Fixed Wing Simulation.* Mach number where the drag rise starts |
| `m_fWindStrength` | `float` | 1 | *Fixed Wing Simulation.* How much the wind moves the aircraft, 0..1 (1: fully) |
| `m_Gear` | `array<ref ADM_LandingGear>` |  | *Fixed Wing Simulation.* Retractable landing gear: drag and the signal that animates each leg |
| `m_sHullHitzone` | `string` |  | *Fixed Wing Simulation.* Not used by the code at present |
| `m_fStallWarnMargin` | `float` | 3 | *Fixed Wing Simulation.* Stall warning (vehicle signal StallWarning) when a wing section comes within this many degrees of its stall angle of attack |
| `m_bForcesAtBody` | `bool` | 0 | *Fixed Wing Simulation.* Place the aerodynamic forces on the physics body instead of the entity. At speed the body is a step ahead of the entity (measured 1.5 m at 100 m/s), so forces placed from the entity act that far aft of the centre of mass: a nose-down moment growing with speed that holds the nose on the runway. Off: as before (aircraft tuned around it) |
| `m_fSlipstreamFactor` | `float` | 0.6 | *Fixed Wing Simulation.* Propeller slipstream over the wing: the share of the fully grown slipstream's extra dynamic pressure (thrust / disc area) that the sections behind a propeller feel (ADM_WingSection m_iSlipstreamEngine). It fades in from 10 to 30 m/s (no lift standing still) |
| `m_bSectionAoA` | `bool` | 0 | *Fixed Wing Simulation.* Measure each wing section's angle of attack against its own surface (the flow across the section's normal), not against the aircraft's up axis. An upright section (a fin) then answers to sideslip, as a fin does; off, it takes the aircraft's pitch for its angle of attack, so a single fin pushes sideways whenever the nose is raised (two mirrored fins cancel). Level sections are unchanged apart from dihedral, which now adds its roll response to sideslip. Off: as before (aircraft tuned around it). Fins need a symmetric lift curve with this on |
| `m_fInducedDrag` | `float` | 0 | *Fixed Wing Simulation.* Drag that comes with lift (the wingtip vortices): CL^2 / (pi x aspect ratio x 0.8) is added to every level section's drag, times this. 1: the textbook amount; less where the wing's own drag curve already grows with lift; 0: only the drag curve (aircraft tuned without it) |
| `m_fGroundEffect` | `float` | 0 | *Fixed Wing Simulation.* Ground effect: close to the ground or the water (within about a wingspan) the wing makes more lift and less induced drag, so the aircraft floats in the flare and lifts off a little earlier. 1: the textbook amount, 0: off (aircraft tuned without it) |
| `m_aDamageEffects` | `array<ref ADM_DamageEffect>` |  | *Fixed Wing Simulation.* What damage to the hit zones does to the flying: drag and lost lift |

<details><summary>Script functions</summary>

- `void SendGearCommand()`: Server: the gear was commanded up or down. Sends the new command (and where the gear is now) to every machine, which moves its gear itself from there. The gear's position is not sent as it moves: each copy arriving a moment late pulled the gear back on the machines that move it themselves, so it popped out and in.
- `void OnDestroyed(int instigatorPlayerId)`
- `void EOnPhysicsActive(IEntity owner, bool activeState)`
- `float GetStallMargin()`: Degrees of angle of attack left before the nearest lifting wing section stalls (30 on the ground or slow); negative once stalled. Machine simulating the aircraft; others read the StallMargin signal.
- `float GetWingStallMargin()`: Degrees of angle of attack left before the main wing stalls nose up (the tailplane and the negative side left out): what stall protection eases the nose down for. Machine simulating the aircraft.
- `int GetDebugForceCount()`: Moment of all aerodynamic forces of the last step (wing sections, fuselage, gear; not thrust) about a world point, N m in world axes. For tests and diagnostics; machine simulating the aircraft. Diagnostics: the aero forces of the last simulated frame, in order (per wing section its lift then its drag, then the fuselage's long and side drag, then each lowered gear's drag), world space, N
- `vector GetDebugForce(int i)`
- `vector GetDebugForcePos(int i)`: Diagnostics: where GetDebugForce(i) acts, world space
- `vector GetAeroMomentAbout(vector point)`
- `float GetLoadFactor()`: Load factor of the last simulated step, g: the aerodynamic forces (wing sections, fuselage, gear; not thrust) along the aircraft's up axis over its weight. 1 in level flight, 0 on the ground at rest; negative pushing. Worked out on every machine from its own copy of the flight (smooth, unlike velocity differences).
- `bool TakeLoadFactorRange(out float minLoad, out float maxLoad)`: Highest and lowest load factor of the physics steps since the last call (several steps can run in one frame), then starts again. False when no step ran since.
- `int GetStallSection()`: Wing index * 100 + section index nearest its stall, -1 for none
- `float GetStallWarnMargin()`: Stall warning margin, degrees
- `void GetControlSurfaces(notnull array<ADM_ControlSurface> surfaces)`: Every control surface, wing by wing and section by section (a fixed order)
- `void ResetTrim()`
- `void Simulate(float timeSlice)`
- `void CalculatePanels()`
- `vector GetWindVector()`: The wind on this aircraft, m/s (the weather's, times m_fWindStrength)
- `float GetAltitude()`
- `vector GetCenterOfMass()`
- `vector GetWorldVelocity(vector pos = vector.Zero)`
- `vector GetTrueAirVelocity(vector pos = vector.Zero)`
- `array<ref ADM_LandingGear> GetGear()`
- `void Draw(IEntity owner)`
- `void EOnDiag(IEntity owner, float timeSlice)`

</details>

## ADM_GasTurbineEngineComponent

`class ADM_GasTurbineEngineComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/ADM_GasTurbineEngineComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_GasTurbineEngineComponent.c#L9)

A brief explanation of what this component does. The explanation can be spread across multiple lines. This should help with quickly understanding the script's purpose.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fShaftInertia` | `float` |  | Rotational Inertia of shaft that drives compressor and turbine. Units of kilogram*meter^2 |
| `m_fShaftFrictionCoef` | `float` | 0.02 | Dynamic friction on shaft |

<details><summary>Script functions</summary>

- `void EOnDiag(IEntity owner, float timeSlice)`

</details>

## ADM_InternationalStandardAtmosphere

`class ADM_InternationalStandardAtmosphere` · [scripts/Game/Aerodynamics/ADM_InternationalStandardAtmosphere.c:10](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_InternationalStandardAtmosphere.c#L10)

International Standard Atmosphere Model

<details><summary>Script functions</summary>

- `float GetValue(float lookupAltitude, ADM_ISAProperties property)`: LookupAltitude is in meters
- `float Interpolate(array<float> lookupArray, array<float> returnValueArray, float lookupValue, float delta)`
- `float GetDynamicViscosity(float lookupAltitude)`: https://doc.comsol.com/5.5/doc/com.comsol.help.cfd/cfd_ug_fluidflow_high_mach.08.27.html

</details>

## ADM_LandingGear

`class ADM_LandingGear` : `Managed` · [scripts/Game/Aerodynamics/ADM_LandingGear.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_LandingGear.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fDragArea` | `float` |  | Area of the extended gear seen from the front, m² |
| `m_fDragCoefficient` | `float` |  | Drag coefficient of the extended gear |
| `m_sSignal` | `string` |  | Vehicle signal for the gear animation (0 down, rising to the Rotation Angle when up) |
| `m_vPosition` | `PointInfo` |  | Where the gear leg is, model space |
| `m_fRotationAngle` | `float` | 90 | Signal value when the gear is fully up |
| `m_fRotationRate` | `float` | 10 | How fast the gear moves, signal units per second |
| `m_fWheelPickRadius` | `float` | 0 | Wheels of the vehicle's VehicleWheeledSimulation within this distance (m) of Position belong to this gear: they stop carrying the vehicle as the gear retracts (their radius shrinks with the gear), so a gear raised on the ground lets the vehicle settle onto its belly. 0 = the wheels are not touched |

## ADM_PropulsionComponent

`class ADM_PropulsionComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/ADM_PropulsionComponent.c:6](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_PropulsionComponent.c#L6)

## ADM_RigidbodyComponent

`class ADM_RigidbodyComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/ADM_Rigidbody.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_Rigidbody.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iSubsteps` | `int` | 1 | Number of substeps per physics frame |
| `m_vInertiaDiag` | `vector` | 1 1 1 | kg*m^2 |

<details><summary>Script functions</summary>

- `void UpdateStoredTransform(IEntity owner)`
- `void UpdateTransformFromStored(IEntity owner)`
- `vector CoordToLocal(vector worldCoord)`
- `vector CoordToWorld(vector localCoord)`
- `vector VectorToLocal(vector worldVector)`
- `vector VectorToWorld(vector localVector)`

</details>

## ADM_SubstepSpringComponent

`class ADM_SubstepSpringComponent` : `ADM_RigidbodyComponent` · [scripts/Game/Aerodynamics/ADM_SubstepSpringComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_SubstepSpringComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fStiffness` | `float` | 10 | N/m |
| `m_fInitialDisplacement` | `float` | 1 | m |
| `m_fRotationalStiffness` | `float` | 10 | N*m/rad |

## ADM_Wing

`class ADM_Wing` · [scripts/Game/Aerodynamics/ADM_Wing.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_Wing.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vRootPosition` | `vector` | 0 0 0 | Where the wing starts, model space, metres; sections run out along +X from here |
| `m_Sections` | `array<ref ADM_WingSection>` |  | The wing's sections, root to tip |

<details><summary>Script functions</summary>

- `float GetAspectRatio()`
- `float GetWingspan()`: Tip to tip span, metres (both halves when this is one half of a wing)
- `float GetWholeAspectRatio()`: Aspect ratio of the whole wing, tip to tip (GetAspectRatio is this ADM_Wing's own, half of it for a wing half)
- `float GetSurfaceArea()`
- `vector GetAerodynamicCenter()`
- `void CalculatePanels()`

</details>

## ADM_WingSection

`class ADM_WingSection` · [scripts/Game/Aerodynamics/ADM_WingSection.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_WingSection.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Span` | `float` | 1 | Length of wing section in meters |
| `m_Chord` | `float` | 1 | Width of wing in meters |
| `m_ACPosition` | `float` | 0.25 | Position of aerodynamic center line in terms of x/c |
| `m_TwistAngle` | `float` | 0 | Angle of twist relative to body in degrees: the section meets the air at its body angle of attack minus this (negative = leading edge up, more lift; positive = leading edge down) |
| `m_SweepAngle` | `float` | 0 | Angle of sweep relative to body in degrees |
| `m_DihedralAngle` | `float` | 0 | Angle of wing relative to horizontal in degrees. (Make negative for anhedral) |
| `m_iSlipstreamEngine` | `int` | 0 | Engine (ADM_EngineComponent m_EngIndex) whose propeller slipstream flows over this section, 0: none. The lift and drag of the blown part go with the slipstream's dynamic pressure |
| `m_fSlipstreamShare` | `float` | 0 | Share of this section's span inside that slipstream, 0..1 (the propeller diameter over the section's span, where the disc is wholly in front of it) |
| `m_vLiftCurve` | `Curve` |  | Lift coefficient against angle of attack (-90..90°). Twist does not change the angle of attack: build incidence into this curve |
| `m_vDragCurve` | `Curve` |  | Drag coefficient against angle of attack (-90..90°) |
| `m_ControlSurfaces` | `array<ref ADM_ControlSurface>` |  | Control surfaces on this section (ailerons, flaps, elevator, rudder) |

<details><summary>Script functions</summary>

- `void FindStallAngles()`: Finds the stall angles from the lift curve, once
- `float GetIncidence()`: Degrees added to the body angle of attack to give this section's own (the sign the original ADM code used for twist)
- `void SetNormalVector(vector n)`
- `void SetSpanVector(vector c)`
- `void SetChordVector(vector c)`
- `void SetAerodynamicCenter(vector ac)`
- `void SetSurfaceArea(float f)`

</details>

## R3D_AircraftFrameComponent

`class R3D_AircraftFrameComponent` : `ScriptGameComponent` · [scripts/Game/Aerodynamics/R3D_AircraftFrameComponent.c:13](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AircraftFrameComponent.c#L13)

Base for aircraft components that work every frame on every machine: what players see and hear (propellers, engine sound, HUD, screens, cockpit levers, touchdown smoke), not only on the machine simulating the aircraft. The engine calls EOnFrame / EOnSimulate of a component on a remote proxy (any client that does not own the aircraft: a passenger, or anyone watching one flown by the server or another player) only when the component is a ScriptGameComponent that answers true to OnTicksOnRemoteProxy. A plain ScriptComponent, or a game component left at the default, never gets them there: the propellers stood still, the engines were silent outside, and the HUD and screens stayed dark for passengers, while everything worked for the pilot and in single player.

## R3D_AircraftOverstressComponent

`class R3D_AircraftOverstressComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Aerodynamics/R3D_AircraftOverstressComponent.c:15](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AircraftOverstressComponent.c#L15)

Arma Reforger (Enfusion) R3D Core: an optional g limit for an aircraft. Add it to the vehicle prefab next to ADM_FixedWingSimulation and set m_fGLimit; without the component, or with m_fGLimit 0, nothing changes. The load factor is the flight model's own (ADM_FixedWingSimulation.GetLoadFactor: the aerodynamic forces along the aircraft's up axis over its weight), lightly smoothed. Every machine works it out from its own copy of the flight, so the pilot's warning needs no network; the damage is dealt on the authority (it replicates). A frame component, so passengers' and onlookers' machines (remote proxies) update the signals too. Signals for the cockpit and sound: LoadFactor (g), OverstressWarning (1 from m_fWarnFraction of the limit), Overstress (1 while past the limit). The local pilot also gets an on-screen warning.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fGLimit` | `float` | 0 | *Overstress.* Positive g limit; 0 = off (no warning, no damage) |
| `m_fNegativeGLimit` | `float` | 0 | *Overstress.* Negative g limit, as a negative number (e.g. -3); 0 = half the positive limit |
| `m_fWarnFraction` | `float` | 0.9 | *Overstress.* Warning from this share of the limit |
| `m_fDamagePerGSecond` | `float` | 0.08 | *Overstress.* Share of the airframe's health lost per second for each g past the limit |
| `m_fUltimateFactor` | `float` | 1.5 | *Overstress.* At this many times the limit the airframe breaks at once (destroyed); 0 = never |
| `m_fSmoothing` | `float` | 0.15 | *Overstress.* Smoothing of the load factor, seconds |
| `m_bPilotHint` | `bool` | 1 | *Overstress.* Show the local pilot an OVERSTRESS warning on screen |

<details><summary>Script functions</summary>

- `float GetGLimit()`: Positive limit, g (0 = off)
- `float GetNegativeGLimit()`: Negative limit, g (a negative number)
- `float GetLoadFactor()`: Smoothed load factor, g
- `float GetPeakLoadFactor()`: Highest smoothed load factor since the last ResetPeak, g (tests)
- `void ResetPeak()`
- `float GetLimitFraction()`: How far into the limit, 0..1+ (1 = at the positive or negative limit)

</details>

## R3D_NwkPlaneMovementComponent

`class R3D_NwkPlaneMovementComponent` : `ScriptGameComponent` · [scripts/Game/Aerodynamics/R3D_NwkPlaneMovementComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_NwkPlaneMovementComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_bInterpolate` | `bool` | 1 | Smooth the movement between updates on the machines that do not simulate it; off: jump to each update |
| `m_fStreamRange` | `float` | 3000 | Players within this many metres always get this entity sent to them (an aircraft is seen from far away; the normal streaming range is about 1.1 km). 0: normal streaming, except for players aboard |

<details><summary>Script functions</summary>

- `void SetRemotePlacement(bool on)`: Machines that do not simulate it draw it from the updates (about 15-20 a second). Each update carries the sender's world time, and is carried forward on its velocity to the sender's time now (this machine's time less the measured clock offset), so it moves on evenly between updates however unevenly they arrive. Where a new update puts it somewhere else than it is drawn, the difference fades out over OFFSET_FADE instead of showing as a jump; the rotation follows the updates the same way. It is placed once a frame, by R3D_AircraftPresentationSystem after this machine's physics steps (which move the body on by itself, most of a metre at 300 km/h) and before the cameras follow it, so the camera, the HUD and what is drawn all see the same place. Placed in the frame and again after it, the camera saw it a frame late: a jitter for a camera following close, and no HUD for a player aboard. (Before: it was moved from the previous update to the last over a fixed 50 ms, so it stood still a frame or two before each update and jumped when one came late.) Stops (or resumes) placing the remote copy from the movement it receives: for something that has come to rest and is then posed by its own code on each machine (a landed parachute canopy collapsing)
- `void PlaceRemote()`
- `void UpdateStateInformation(vector mat[4], vector velocity, vector angularVelocity, float stamp)`
- `void Rpc_Server_ReceiveNewStates(vector pos, vector turn, float turnW, vector velocity, vector angularVelocity, float stamp)`
- `void Rpc_Broadcast_ReceiveNewStates(vector pos, vector turn, float turnW, vector velocity, vector angularVelocity, float stamp)`: not back to the owner, which sent it (and would discard it): one stream fewer per client-owned aircraft

</details>

## R3D_Math

`class R3D_Math` · [scripts/Game/Global/R3D_Math.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Global/R3D_Math.c#L1)

<details><summary>Script functions</summary>

- `vector Multiply(vector data, vector other)`
- `float Interpolate(float in, float Xmin, float Xmax, float Ymin, float Ymax)`
- `float Log2(float x, float tolerance = 1e-13)`
- `float Log10(float x, float tolerance = 1e-13)`

</details>

## R3D_Physics

`class R3D_Physics` · [scripts/Game/Global/R3D_Physics.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Global/R3D_Physics.c#L1)

## ADM_FixedWingSimulationSystem

`class ADM_FixedWingSimulationSystem` : `GameSystem` · [scripts/Game/Systems/ADM_FixedWingSimulationSystem.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Systems/ADM_FixedWingSimulationSystem.c#L1)

<details><summary>Script functions</summary>

- `void InitInfo(WorldSystemInfo outInfo)`: Current world system API: systems without InitInfo() are abstract and never created. PostSimulatePhysics matches the legacy "SystemPoints 256" (bit 8) from ChimeraSystemsConfig.conf.
- `void OnUpdatePoint(WorldUpdatePointArgs args)`
- `void Register(ADM_FixedWingSimulation component)`
- `void Unregister(ADM_FixedWingSimulation component)`

</details>
