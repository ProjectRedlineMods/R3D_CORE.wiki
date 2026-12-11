# Flight model (ADM)

The aerodynamics: wings, control surfaces, engines, landing gear, the controller and pilot input, and the multiplayer movement sync. Every R3D aircraft has these. See [[Aircraft Setup|Aircraft-Setup]] for how they fit together.

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [ADM_AirplaneControllerComponent](#adm_airplanecontrollercomponent), [ADM_AirplaneInput](#adm_airplaneinput), [ADM_ControlSurface](#adm_controlsurface), [ADM_ControlSurfaceDragDevice](#adm_controlsurfacedragdevice), [ADM_ControlSurfaceFlap](#adm_controlsurfaceflap), [ADM_EngineComponent](#adm_enginecomponent), [ADM_FixedWingSimulation](#adm_fixedwingsimulation), [ADM_GasTurbineEngineComponent](#adm_gasturbineenginecomponent), [ADM_InternationalStandardAtmosphere](#adm_internationalstandardatmosphere), [ADM_LandingGear](#adm_landinggear), [ADM_PropulsionComponent](#adm_propulsioncomponent), [ADM_RigidbodyComponent](#adm_rigidbodycomponent), [ADM_SubstepSpringComponent](#adm_substepspringcomponent), [ADM_Wing](#adm_wing), [ADM_WingSection](#adm_wingsection), [NwkPlaneMovementComponent](#nwkplanemovementcomponent), [ADM_FixedWingSimulationSystem](#adm_fixedwingsimulationsystem)

## ADM_AirplaneControllerComponent

`class ADM_AirplaneControllerComponent` : `CarControllerComponent` · [scripts/Game/Aerodynamics/ADM_AirplaneControllerComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_AirplaneControllerComponent.c#L9)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fTrimVelocityAdjustment` | `float` | 0.1 | *Fixed Wing Simulation.* Adjustment on actuation velocity when applying trim |
| `m_fThrustVelocity` | `float` | 0.01 | *Fixed Wing Simulation.* How much the throttle moves per input update while its key is held (not scaled by frame time) |
| `m_bAutoZeroSteerAngle` | `bool` | 1 | *Fixed Wing Simulation.* Return steering to zero when no input applied. |
| `m_fMaxSteerAngle` | `float` |  | *Fixed Wing Simulation.* Max angle defined in vehicle wheeled simulation steering component. THIS MUST MATCH FOR STEERING STRENGTH TO BE MAPPED CORRECTLY! |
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
- `void HotStart(float throttle, bool gearUp = true)`: Authority: power, APU and every engine running at this throttle, gear up: an aircraft that starts in the air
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
- `void SetPilotFlaps(float flap)`: Flap lever -1..1 (the flaps travel toward input * max angle)
- `void SetPilotBrakes(float wheel, bool parking)`: Toe brakes 0..1 and the parking brake
- `void SetPilotSteer(float steer)`: Nose wheel steering -1..1, applied at once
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
- `void OnStoreLaunched(IEntity projectile, vector direction, vector velocity, IEntity store)`: Server: a store's projectile was launched; launch it on the clients too
- `bool IsWeaponFireInput()`
- `float GetTrimModifier()`
- `float GetFOVZoom()`
- `bool IsControlActive()`
- `void UpdateSteering(float timeSlice)`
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

`class ADM_ControlSurfaceDragDevice` : `ADM_ControlSurface` · [scripts/Game/Aerodynamics/ADM_ControlSurface.c:103](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_ControlSurface.c#L103)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vDragCurve` | `Curve` |  | Extra drag coefficient against the surface deflection, degrees |

<details><summary>Script functions</summary>

- `float GetDeltaCD(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`

</details>

## ADM_ControlSurfaceFlap

`class ADM_ControlSurfaceFlap` : `ADM_ControlSurfaceDragDevice` · [scripts/Game/Aerodynamics/ADM_ControlSurface.c:119](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_ControlSurface.c#L119)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vLiftCurve` | `Curve` |  | Extra lift coefficient against the surface deflection, degrees |

<details><summary>Script functions</summary>

- `float GetDeltaCL(ADM_WingSection curSection, float deflectionAngle, float angleOfAttack)`

</details>

## ADM_EngineComponent

`class ADM_EngineComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/ADM_EngineComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/ADM_EngineComponent.c#L9)

A brief explanation of what this component does. The explanation can be spread across multiple lines. This should help with quickly understanding the script's purpose.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_EngIndex` | `int` |  | Engine number, unique on the aircraft. Starts at 1: the signals are named after it (IntakeRotation1, PropPitch1) |
| `m_vThrustInfo` | `PointInfo` |  | Where the thrust acts and which way (point and direction in model space): the propeller hub or the nozzle |
| `m_fMaxThrust` | `float` |  | Thrust at full throttle, newtons |
| `m_fMinThrottle` | `float` | 0 | Lowest throttle the engine runs at, 0..1: a lower input is clamped up to it (the engine keeps running) |
| `m_fMaxThrottle` | `float` | 1 | Highest throttle, 1..2: a higher input is clamped down to it. The pilots throttle (ADM_AirplaneInput) only goes to 1, so values above 1 need your own input |
| `m_sHitzone` | `string` |  | Hit zone of this engine (e.g. Engine_01): once its damage reaches Fail Damage the engine stops, and will not restart until repaired below that damage |
| `m_fMinRPM` | `float` |  | Engine RPM at idle (sound and animation) |
| `m_fMaxRPM` | `float` |  | Engine RPM at full power (sound and animation) |
| `m_fSpinUpTime` | `float` | 0 | Seconds to spool from stopped to m_fMinRPM after the engine starts (0 = instant) |
| `m_fSpinDownTime` | `float` | 0 | Seconds to wind down from m_fMinRPM to stopped after the engine shuts off (0 = instant) |
| `m_fThrottleResponseTime` | `float` | 0 | Seconds for the engine power to follow a full throttle change (0 = instant). RPM, blade pitch, thrust and the engine sound all follow this one spooled power, so they stay in step. Power holds at idle until the engine is spooled up. |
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
- `void Simulate(IEntity owner, float timeSlice)`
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
- `void HotStart(float throttle)`: Authority: the engine is already running at this throttle (an aircraft that starts in the air). Other machines spool their propeller up from the replicated engine state.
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
| `m_fWindStrength` | `float` | 1 | *Fixed Wing Simulation.* How much the wind moves the aircraft, 0..1 (1: fully) |
| `m_Gear` | `array<ref ADM_LandingGear>` |  | *Fixed Wing Simulation.* Retractable landing gear: drag and the signal that animates each leg |
| `m_sHullHitzone` | `string` |  | *Fixed Wing Simulation.* Not used by the code at present |
| `m_fStallWarnMargin` | `float` | 3 | *Fixed Wing Simulation.* Stall warning (vehicle signal StallWarning) when a wing section comes within this many degrees of its stall angle of attack |

<details><summary>Script functions</summary>

- `void OnDestroyed(int instigatorPlayerId)`
- `void EOnPhysicsActive(IEntity owner, bool activeState)`
- `float GetStallMargin()`: Degrees of angle of attack left before the nearest lifting wing section stalls (30 on the ground or slow); negative once stalled. Machine simulating the aircraft; others read the StallMargin signal.
- `float GetWingStallMargin()`: Degrees of angle of attack left before the main wing stalls nose up (the tailplane and the negative side left out): what stall protection eases the nose down for. Machine simulating the aircraft.
- `int GetStallSection()`: Wing index * 100 + section index nearest its stall, -1 for none
- `float GetStallWarnMargin()`: Stall warning margin, degrees
- `void GetControlSurfaces(notnull array<ADM_ControlSurface> surfaces)`: Every control surface, wing by wing and section by section (a fixed order)
- `void ResetTrim()`
- `void Simulate(float timeSlice)`
- `void CalculatePanels()`
- `vector GetWindVector()`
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
| `m_TwistAngle` | `float` | 0 | Angle of twist relative to body in degrees |
| `m_SweepAngle` | `float` | 0 | Angle of sweep relative to body in degrees |
| `m_DihedralAngle` | `float` | 0 | Angle of wing relative to horizontal in degrees. (Make negative for anhedral) |
| `m_vLiftCurve` | `Curve` |  | Lift coefficient against angle of attack (-90..90°). Twist does not change the angle of attack: build incidence into this curve |
| `m_vDragCurve` | `Curve` |  | Drag coefficient against angle of attack (-90..90°) |
| `m_ControlSurfaces` | `array<ref ADM_ControlSurface>` |  | Control surfaces on this section (ailerons, flaps, elevator, rudder) |

<details><summary>Script functions</summary>

- `void FindStallAngles()`: Finds the stall angles from the lift curve, once
- `void SetNormalVector(vector n)`
- `void SetSpanVector(vector c)`
- `void SetChordVector(vector c)`
- `void SetAerodynamicCenter(vector ac)`
- `void SetSurfaceArea(float f)`

</details>

## NwkPlaneMovementComponent

`class NwkPlaneMovementComponent` : `ScriptGameComponent` · [scripts/Game/Aerodynamics/NwkPlaneMovementComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/NwkPlaneMovementComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_bInterpolate` | `bool` | 1 | interpolation |

<details><summary>Script functions</summary>

- `void UpdateStateInformation(vector mat[4], vector velocity, vector angularVelocity)`
- `void Rpc_Server_ReceiveNewStates(vector mat[4], vector velocity, vector angularVelocity)`
- `void Rpc_Broadcast_ReceiveNewStates(vector mat[4], vector velocity, vector angularVelocity)`: not back to the owner, which sent it (and would discard it): one stream fewer per client-owned aircraft

</details>

## ADM_FixedWingSimulationSystem

`class ADM_FixedWingSimulationSystem` : `GameSystem` · [scripts/Game/Systems/ADM_FixedWingSimulationSystem.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Systems/ADM_FixedWingSimulationSystem.c#L1)

<details><summary>Script functions</summary>

- `void InitInfo(WorldSystemInfo outInfo)`: Current world system API: systems without InitInfo() are abstract and never created. PostSimulatePhysics matches the legacy "SystemPoints 256" (bit 8) from ChimeraSystemsConfig.conf.
- `void OnUpdatePoint(WorldUpdatePointArgs args)`
- `void Register(ADM_FixedWingSimulation component)`
- `void Unregister(ADM_FixedWingSimulation component)`

</details>
