# Signals and Inputs

## Vehicle signals

R3D components talk to an aircraft's animation, sound and displays through vehicle signals (`SignalsManagerComponent`). Read them in your anim graph (`.agr` variables), procedural animation (`.siga`), sound (`.sig`) or MFD text (`{SIG_Name}`).

Unless marked *local*, a signal is set where the aircraft is simulated and replicated, so every machine sees the same value.

### Set by Core, fixed names

| Signal | Set by | Value |
| --- | --- | --- |
| `AircraftIsPowerOn` | `ADM_AirplaneControllerComponent` | 0/1 electrical power |
| `AircraftIsAPUOn` | `ADM_AirplaneControllerComponent` | 0/1 |
| `AircraftIsEngineOn` | `ADM_AirplaneControllerComponent` | 0/1 engines switched on |
| `IntakeRotation<n>` | `ADM_EngineComponent` (engine *n*) | fan or propeller angle, 0..360° (spin your fan or prop bone with it) |
| `PropPitch<n>` | `ADM_EngineComponent` | propeller blade angle, degrees (only when `m_fFeatherPitch` is above 0) |
| `RPM` | `ADM_FixedWingSimulation` | throttle input, 0 idle .. 1 full (it is also set negative in reverse though the signal is compressed as 0..1: animate reversing levers from `ThrustLever`) |
| `ThrustLever` | `ADM_FixedWingSimulation` | throttle lever, 0..1 with 0.5 at idle (below 0.5 is reverse) |
| `StallMargin` | `ADM_FixedWingSimulation` | degrees of angle of attack left before the wing stalls (−30..30) |
| `StallWarning` | `ADM_FixedWingSimulation` | 0/1, on within `m_fStallWarnMargin` of the stall while flying |
| `MFDBrightness` | `R3D_MFDBrightnessAction` | MFD brightness, 0..1 |
| `RadarAltitude` | `R3D_TerrainAwarenessComponent`, *local* | height above whatever is below, metres |
| `TAWSAutoOff` | read by `R3D_TerrainAwarenessComponent` | above 0.5 switches the automatic fly-up off (set it from your own switch, e.g. `R3D_SignalToggleAction`) |
| `TAWSState` | `R3D_TerrainAwarenessComponent`, *local* | 0 none, 1 sink rate, 2 terrain, 3 pull up, 4 fly-up, 5 inhibited |
| `TAWSTime` | `R3D_TerrainAwarenessComponent`, *local* | time to the warning or impact, seconds |
| `VehicleFire`, `VehicleFireReleased` | `R3D_LoopedGunSound` | gun firing / just released, for a looped gun sound |

Engine numbers start at 1: a twin has `IntakeRotation1` and `IntakeRotation2`.

### Named in your prefab

| Signal | Set by | Value |
| --- | --- | --- |
| each control surface's `m_sSignal` (e.g. `AileronDeflect`, `ElevatorDeflect`, `RudderDeflect`, `FlapDeflection`) | `ADM_FixedWingSimulation` | surface angle, degrees |
| each gear leg's `m_sSignal` (e.g. `GearNose`, `GearMainL`) | `ADM_FixedWingSimulation` | 0 down, rising to the leg's Rotation Angle when up |
| ramp `m_sSignal` and each state's `LinkedSignal` (e.g. `RampMain`, `RampRear`) | `R3D_ToggleAircraftRampAction` | the state's value |
| folding seats `m_sSignal` (e.g. `CargoSeatsDown09`) | `R3D_FoldingSeatComponent` | 0 folded, 1 lowered |
| HUD stow `m_sStowSignal` (e.g. `HUDStowL`) | `R3D_SignalToggleAction` | 0 deployed, 1 stowed |
| any `R3D_SignalToggleAction` `m_sSignal` | the action | 0/1 |
| touchdown `m_sSkidSignal` (default `Skid`) | `R3D_TouchdownEffectsComponent`, *local*, a **sound component** signal (not a vehicle signal) | skid sound volume |

Components that **read** signals: `R3D_HUDComponent` (stow), `R3D_SignalPortalComponent` (portal opening), `R3D_ParatroopDropComponent` (exit open), `R3D_LightInterlockComponent` (lights off while a signal is high), `R3D_CockpitControlsAnimComponent` (pilot hands and feet), MFD text `{SIG_Name}`.

### Setting a signal from your own action or script

Change replicated state on the server. From an action or script with the aircraft's controller:

```c
ADM_AirplaneControllerComponent ctrl = ADM_AirplaneControllerComponent.Cast(aircraft.FindComponent(ADM_AirplaneControllerComponent));
if (ctrl && Replication.IsServer())
    ctrl.Rpc_Server_SetSignalValue("MySignal", 1);   // on the server; it replicates
```

## Input actions

Core adds the input context **`R3D_AirplaneContext`** (in `Configs/System/chimeraInputCommon.conf`); `ADM_AirplaneInput` switches it on for the pilot in place of the car context.

| Action | Does |
| --- | --- |
| `R3D_AirplaneThrust` | throttle up and down (into reverse after holding at idle, on engines with reverse) |
| `R3D_AirplaneElevators` | pitch |
| `R3D_AirplaneAilerons` | roll |
| `R3D_AirplaneRudder` | yaw |
| `R3D_AirplaneFlaps` | flaps |
| `R3D_AirplaneSpeedBrake` | speed brake |
| `R3D_AirplaneSteering` | nose wheel steering |
| `R3D_AirplaneWheelBrake` | wheel brakes |
| `R3D_AirplaneParkingBrake` | parking brake |
| `R3D_AirplaneHandBrake` | hand brake |
| `R3D_AirplaneToggleGear` | gear up and down |
| `R3D_AirplaneTrimModifierNew` | hold to trim with the pitch and roll controls |
| `R3D_AirplaneTrimReset` | trim back to neutral |
| `R3D_AirplaneAdjustFOV` | cockpit zoom |
| `R3D_WeaponLock`, `R3D_WeaponRelease` | weapons (work in progress) |
| `R3D_VehicleFire` | guns (mouse left button, gamepad right shoulder). Core's own action since PR 76: vanilla Reforger 1.9 no longer defines `VehicleFire`. The sound signals `VehicleFire` / `VehicleFireReleased` keep their names |
| `R3D_AirplaneEject` | ejection seat: hold Backspace (filter preset `eject`), on aircraft with `R3D_EjectionSeatComponent` |
| `R3D_SeekerSlewX`, `R3D_SeekerSlewY`, `R3D_SeekerCage` | move and cage a TV seeker (`R3D_TVSeekerComponent`); cage is numpad 5 |

Core also adds the context **`R3D_ParachuteContext`**, active while a player hangs under a canopy:

| Action | Does |
| --- | --- |
| `R3D_ParachuteCutAway` | cut away from the canopy (Backspace, gamepad Y, filter preset `cutaway`) |

Players rebind them in the game's controls settings.
