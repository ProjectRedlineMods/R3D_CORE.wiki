# Weapons and sensors

**Work in progress.** Rocket and missile flight, guidance, stores release, radar and thermal sensors. Some of these are prototypes (see the notes per class); check them before building on them.

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_WeaponRecoilComponent](#r3d_weaponrecoilcomponent), [R3D_LoopedGunSound](#r3d_loopedgunsound), [R3D_MissileTriggerMode](#r3d_missiletriggermode), [R3D_MissileTriggerModeDistance](#r3d_missiletriggermodedistance), [R3D_MissileTriggerModeCollision](#r3d_missiletriggermodecollision), [R3D_MissileGuidanceComponent](#r3d_missileguidancecomponent), [R3D_NEWMissileGuidanceComponent](#r3d_newmissileguidancecomponent), [ADM_MissileAerodynamicSurface](#adm_missileaerodynamicsurface), [R3D_RocketMoveComponent](#r3d_rocketmovecomponent), [R3D_SetExplosionLiveAction](#r3d_setexplosionliveaction), [R3D_RadarCrossSectionComponent](#r3d_radarcrosssectioncomponent), [R3D_RadarEmitterComponent](#r3d_radaremittercomponent), [R3D_RadarTrackingInfo](#r3d_radartrackinginfo), [R3D_RadarReceiverComponent](#r3d_radarreceivercomponent), [R3D_ThermalEmitterComponent](#r3d_thermalemittercomponent), [R3D_ThermalReceiverComponent](#r3d_thermalreceivercomponent), [R3D_StoresFire](#r3d_storesfire)

## R3D_WeaponRecoilComponent

`class R3D_WeaponRecoilComponent` : `ScriptComponent` · [scripts/Game/R3D_WeaponRecoilComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/R3D_WeaponRecoilComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iWeaponIndex` | `int` |  |  |
| `m_fRecoilForce` | `float` |  |  |
| `m_vRecoilPosition` | `PointInfo` |  |  |

## R3D_LoopedGunSound

`class R3D_LoopedGunSound` : `ScriptGameComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_LoopedGunSound.c:3](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_LoopedGunSound.c#L3)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iWeaponIndex` | `int` |  |  |
| `m_fSignalReleaseDelay` | `float` |  |  |

## R3D_MissileTriggerMode

`class R3D_MissileTriggerMode` · [scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c:14](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c#L14)

## R3D_MissileTriggerModeDistance

`class R3D_MissileTriggerModeDistance` : `R3D_MissileTriggerMode` · [scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c:20](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c#L20)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Distance` | `float` |  |  |

<details><summary>Script functions</summary>

- `bool CanTrigger(R3D_MissileGuidanceComponent missile, vector target)`

</details>

## R3D_MissileTriggerModeCollision

`class R3D_MissileTriggerModeCollision` : `R3D_MissileTriggerMode` · [scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c:36](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c#L36)

<details><summary>Script functions</summary>

- `bool CanTrigger(R3D_MissileGuidanceComponent missile, vector target)`

</details>

## R3D_MissileGuidanceComponent

`class R3D_MissileGuidanceComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c:49](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_MissileGuidanceComponent.c#L49)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_TriggerMode` | `R3D_MissileTriggerMode` |  |  |
| `m_TargetPos` | `vector` |  |  |
| `m_TargetingMode` | `EMissileTargetingMode` |  |  |
| `KpX` | `float` |  | *Direct Guidance.*  |
| `KiX` | `float` |  | *Direct Guidance.*  |
| `KdX` | `float` |  | *Direct Guidance.*  |
| `KpY` | `float` |  | *Direct Guidance.*  |
| `KiY` | `float` |  | *Direct Guidance.*  |
| `KdY` | `float` |  | *Direct Guidance.*  |

<details><summary>Script functions</summary>

- `vector GetTargetPosition()`
- `void SetTargetPosition(vector pos)`
- `void TriggerDetonation()`
- `void EOnContact(IEntity owner, IEntity other, Contact contact)`

</details>

## R3D_NEWMissileGuidanceComponent

`class R3D_NEWMissileGuidanceComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_NEWMissileGuidanceComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_NEWMissileGuidanceComponent.c#L2)

## ADM_MissileAerodynamicSurface

`class ADM_MissileAerodynamicSurface` · [scripts/Game/Vehicles/Miscellaneous/R3D_RocketMoveComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_RocketMoveComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vCoordinateSystem` | `PointInfo` |  | Aerodynamic Center and Orientation of Surface. +Y should be normal, +Z should be chord |
| `m_fSurfaceArea` | `float` |  |  |

<details><summary>Script functions</summary>

- `void Init(IEntity owner)`
- `float GetSweepAngle()`
- `float GetDihedralAngle()`
- `float GetTwistAngle()`

</details>

## R3D_RocketMoveComponent

`class R3D_RocketMoveComponent` : `ADM_RigidbodyComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_RocketMoveComponent.c:54](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_RocketMoveComponent.c#L54)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fStructuralMass` | `float` | 10 | *Mass Parameters.* Vehicle Specifications |
| `m_fPropellantMass` | `float` | 70 | *Mass Parameters.* [kg] |
| `m_fPayloadMass` | `float` | 20 | *Mass Parameters.* [kg] |
| `m_fMaxConeAngle` | `float` | 10 | *Thrust Vectoring.* Degrees |
| `m_ExhaustParticle` | `ResourceName` |  | *Engine Parameters.* Prefab of particle |
| `m_fIsp` | `float` | 250 | *Engine Parameters.* Specific impulse |
| `m_fBurnTime` | `float` | 100 | *Engine Parameters.* [s] |
| `m_vExhaustLocation` | `PointInfo` | 250 | *Engine Parameters.* Exhaust particles & thrust location |
| `m_AeroSurfaces` | `array<ref ADM_MissileAerodynamicSurface>` |  | *Aerodynamics.* Aerodynamic Surfaces |
| `m_vAeroCenter` | `vector` | 0 0 0 | *Aerodynamics.*  |
| `m_fWindStrength` | `float` | 1 | *Aerodynamics.*  |
| `m_fFrontalDragArea` | `float` |  | *Aerodynamics.*  |
| `m_fFrontalDragCoefficient` | `float` |  | *Aerodynamics.*  |
| `m_fSideDragArea` | `float` |  | *Aerodynamics.*  |
| `m_fSideDragCoefficient` | `float` |  | *Aerodynamics.*  |

<details><summary>Script functions</summary>

- `float GetThrustAngleX()`
- `float GetThrustAngleY()`
- `void SetThrustAngleX(float angle)`: Set in degrees
- `void SetThrustAngleY(float angle)`: Set in degrees
- `float GetAltitude(IEntity owner)`
- `float GetTimeUntilBurnout()`
- `float GetMachNumber(IEntity owner, float speed)`
- `void Launch()`
- `void Setup(IEntity owner)`
- `vector GetWindVector()`
- `vector CalculateTrajectoryCollision(IEntity object)`

</details>

## R3D_SetExplosionLiveAction

`class R3D_SetExplosionLiveAction` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_SetExplosionLiveAction.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_SetExplosionLiveAction.c#L1)

<details><summary>Script functions</summary>

- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool CanBePerformedScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`

</details>

## R3D_RadarCrossSectionComponent

`class R3D_RadarCrossSectionComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Sensors/R3D_RadarCrossSectionComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_RadarCrossSectionComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `RCS_area` | `vector` |  | RCS ellipsoid extents in m^2 |

<details><summary>Script functions</summary>

- `float GetEffectiveRCSFrom(vector worldPos)`: Return the effective radar cross section from a viewing position, in m^2
- `float GetSpeedTowards(vector worldPos)`: Return the effective speed towards a position in m/s. Positive is closing.

</details>

## R3D_RadarEmitterComponent

`class R3D_RadarEmitterComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Sensors/R3D_RadarEmitterComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_RadarEmitterComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `origin` | `vector` |  | Emitter position in local space |
| `azumith_min` | `float` | -90 | Start azumith of the search volume in deg |
| `azumith_max` | `float` | 90 | End azumith of the search volume in deg |
| `elev_min` | `float` | -20 | Start elev of the search volume in deg |
| `elev_max` | `float` | 20 | End elev of the search volume in deg |
| `P_t` | `float` | 150 | Radar transmitter power (W) |
| `B_n` | `float` | 1000000 | Radar bandwidth (Hz) |
| `T_s` | `float` | 900 | System noise temp (K) |
| `lambda` | `float` | 0.1 | Wavelength (m) |
| `beamwidth_azumith` | `float` | 1.5 | Beamwidth azumith (deg) |
| `scan_period` | `float` | 1 | Search volume frequency (Hz) |
| `L` | `float` | 6.3 | Total system losses. Convert from dB, 8dB is a good estimate |

## R3D_RadarTrackingInfo

`class R3D_RadarTrackingInfo` · [scripts/Game/Vehicles/Sensors/R3D_RadarReceiverComponent.c:8](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_RadarReceiverComponent.c#L8)

## R3D_RadarReceiverComponent

`class R3D_RadarReceiverComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Sensors/R3D_RadarReceiverComponent.c:18](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_RadarReceiverComponent.c#L18)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `origin` | `vector` |  | Receiver position in local space |
| `A` | `float` | 1 | Effective antenna area (m^2) |
| `factor_iso` | `float` | 0.1 | Isotropic factor. All factors should sum to 1 |
| `factor_parabolic` | `float` | 0.9 | Parabolic factor. All factors should sum to 1 |
| `parabolic_beamwidth` | `float` | 1.5 | Isotropic beamwidth (deg) |

<details><summary>Script functions</summary>

- `event void OnDetect(vector posWS, float SNR, R3D_RadarSignalType type)`

</details>

## R3D_ThermalEmitterComponent

`class R3D_ThermalEmitterComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Sensors/R3D_ThermalEmissionComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_ThermalEmissionComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `origin` | `vector` |  | The position of this particular heat signature. You can have multiple in different locations! |
| `radius` | `float` | 1 | Heat emission radius |
| `T_max_K` | `float` | 1073 | Maximum temperature (K) when the engines are operating at full power/burner |
| `T_nominal_K` | `float` | 673 | Temperature (K) when the engines are operating near idle |
| `t_heat_transfer` | `float` | 10 | Time constant (s) for the dumb simulation of heat transfer |

<details><summary>Script functions</summary>

- `bool Filter(IEntity ent)`: = GetGame().GetTimeAndWeatherManager().GetAmbientTemperature(); // someday
- `void EOnDiag(IEntity owner, float timeSlice)`

</details>

## R3D_ThermalReceiverComponent

`class R3D_ThermalReceiverComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Sensors/R3D_ThermalReceiverComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_ThermalReceiverComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `origin` | `vector` |  | Receiver position in local space |
| `azumith_min` | `float` | -45 | Start azumith of the search volume in deg |
| `azumith_max` | `float` | 45 | End azumith of the search volume in deg |
| `elev_min` | `float` | -45 | Start elev of the search volume in deg |
| `elev_max` | `float` | 45 | End elev of the search volume in deg |
| `beam_angle` | `float` | 7 | Beam radius in deg |

<details><summary>Script functions</summary>

- `vector GetSeekerForwardWS()`
- `bool AddTarget(IEntity ent)`
- `R3D_ThermalEmitterComponent TryLock()`
- `void DropLock()`
- `void EOnDiag(IEntity owner, float timeSlice)`

</details>

## R3D_StoresFire

`class R3D_StoresFire` · [scripts/Game/Weapons/R3D_StoresFire.c:12](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Weapons/R3D_StoresFire.c#L12)

Releases the stores (rocket pods, bomb racks) of an aircraft's weapons rack for its selected weapon group. The game's own weapon-group firing does nothing under the car-based airplane controller, so for each shot the server empties one loaded barrel of a store and spawns and launches that barrel's projectile. Only stores whose rounds sit in their barrels (RocketEjectorMuzzleComponent, MuzzleInMagComponent) are handled here: guns keep firing through the turret as before, so nothing fires twice. The group's fire mode is honoured: SALVO fires every station once, RIPPLE fires the ripple quantity across the stations at the ripple interval, SEQUENTIAL fires the next station.

<details><summary>Script functions</summary>

- `void R3D_StoresFire(IEntity vehicle, ADM_AirplaneInput input)`
- `TurretControllerComponent FindRack(IEntity vehicle, out SCR_FireModeManagerComponent fireModes)`: The weapons rack the pilot fires: the first child turret with a fire-mode manager, preferring the one the pilot compartment took over
- `int GetGroupStores(TurretControllerComponent rack, SCR_FireModeManagerComponent fireModes, notnull array<BaseMuzzleComponent> stores)`: Store muzzles of the rack's selected weapon group. Weapon group ids index the rack's weapon slots as the weapon manager lists them (sorted by component ID, not by WeaponSlotIndex), the same way the game picks the group's weapon.
- `bool HasGroupStores(IEntity vehicle)`: True when the rack's selected group holds stores this class fires
- `float GetRippleIntervalMs(IEntity rack, SCR_FireModeManagerComponent fireModes)`: Time between ripple shots, in ms. The cockpit ripple-interval knob (SCR_RippleFireIntervalAction) keeps its value in a signal on every machine, while the fire mode manager's own interval is fixed; the knob wins once it is set.
- `void Fire()`: Server: release the selected group's stores for one press of the fire button
- `void Launch(IEntity projectile, vector direction, vector velocity, IEntity gunner, IEntity store)`: Launch a released round. The store is the projectile's parent entity, which its hit detection ignores: with the aircraft as parent instead, the pod (moving on at the aircraft's speed) catches the round in its first frames and it ricochets off as a dud.

</details>
