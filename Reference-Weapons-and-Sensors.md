# Weapons and sensors

**Work in progress.** Rocket and missile flight, guidance, stores release, radar and thermal sensors. Some of these are prototypes (see the notes per class); check them before building on them.

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_WeaponRecoilComponent](#r3d_weaponrecoilcomponent), [R3D_SeekerScreenComponent](#r3d_seekerscreencomponent), [R3D_MagazineWellFlarePod](#r3d_magazinewellflarepod), [R3D_MagazineWellM134](#r3d_magazinewellm134), [R3D_MagazineWellGSh30_2](#r3d_magazinewellgsh30_2), [R3D_LoopedGunSound](#r3d_loopedgunsound), [R3D_MissileTriggerMode](#r3d_missiletriggermode), [R3D_MissileTriggerModeDistance](#r3d_missiletriggermodedistance), [R3D_MissileTriggerModeCollision](#r3d_missiletriggermodecollision), [R3D_MissileGuidanceComponent](#r3d_missileguidancecomponent), [R3D_NEWMissileGuidanceComponent](#r3d_newmissileguidancecomponent), [ADM_MissileAerodynamicSurface](#adm_missileaerodynamicsurface), [R3D_RocketMoveComponent](#r3d_rocketmovecomponent), [R3D_SetExplosionLiveAction](#r3d_setexplosionliveaction), [R3D_RadarCrossSectionComponent](#r3d_radarcrosssectioncomponent), [R3D_RadarEmitterComponent](#r3d_radaremittercomponent), [R3D_RadarTrackingInfo](#r3d_radartrackinginfo), [R3D_RadarReceiverComponent](#r3d_radarreceivercomponent), [R3D_ThermalEmitterComponent](#r3d_thermalemittercomponent), [R3D_ThermalReceiverComponent](#r3d_thermalreceivercomponent), [R3D_RackSlotSyncComponent](#r3d_rackslotsynccomponent), [R3D_StoresFire](#r3d_storesfire), [R3D_GuidanceSourceComponent](#r3d_guidancesourcecomponent), [R3D_GuidedMissileComponent](#r3d_guidedmissilecomponent), [R3D_LaserDesignatorComponent](#r3d_laserdesignatorcomponent), [R3D_TVSeekerComponent](#r3d_tvseekercomponent)

## R3D_WeaponRecoilComponent

`class R3D_WeaponRecoilComponent` : `ScriptComponent` · [scripts/Game/R3D_WeaponRecoilComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/R3D_WeaponRecoilComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iWeaponIndex` | `int` |  |  |
| `m_fRecoilForce` | `float` |  |  |
| `m_vRecoilPosition` | `PointInfo` |  |  |

## R3D_SeekerScreenComponent

`class R3D_SeekerScreenComponent` : `ScriptGameComponent` · [scripts/Game/Cockpit/R3D_SeekerScreenComponent.c:14](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_SeekerScreenComponent.c#L14)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSlot` | `string` |  | SlotManagerComponent slot holding the screen part; empty: the screen is in the aircraft's own mesh |
| `m_sLayout` | `ResourceName` | {7E5EE4E25C0A65E1}UI/layouts/Seeker/R3D_SeekerScreen_TV.layout | Layout drawn onto the screen |
| `m_sRTWidget` | `string` | RTTexture0 | RTTextureWidget in the layout |
| `m_sRenderWidget` | `string` | RenderTarget | RenderTargetWidget in the layout (the camera picture) |
| `m_sGateWidget` | `string` | Gate | Widget shown while the seeker is locked |
| `m_sPointingWidget` | `string` | Pointing | Widget moved to where the seeker looks inside its gimbal limits |
| `m_fPointingTravel` | `float` | 150 | Travel of the pointing widget at a gimbal limit, layout units from the centre |
| `m_iCameraIndex` | `int` | 6 | World camera index used for the picture (1-31, not one a weapon sight uses) |
| `m_fResolutionScale` | `float` | 0.5 | Resolution scale of the picture |
| `m_fFarPlane` | `float` | 8000 | Far plane of the picture, m |
| `m_fFieldOfView` | `float` | 3 | Field of view when the seeker gives none, degrees |
| `m_sColorsMaterial` | `ResourceName` | {A68C509B19E2AD16}Common/Postprocess/R3D_SeekerColors.emat | Colour post-process on the seeker camera (the default is greyscale); empty: none |
| `m_sHDRMaterial` | `ResourceName` | {9DEECCABE8357209}Common/Postprocess/HDR.emat | Exposure (HDR) post-process on the seeker camera (the game's standard one); empty: none |

<details><summary>Script functions</summary>

- `bool IsOn()`

</details>

## R3D_MagazineWellFlarePod

`class R3D_MagazineWellFlarePod` : `BaseMagazineWell` · [scripts/Game/generated/Weapon/FlareMagazineWell.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/FlareMagazineWell.c#L5)

## R3D_MagazineWellM134

`class R3D_MagazineWellM134` : `BaseMagazineWell` · [scripts/Game/generated/Weapon/M134MagazineWell.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/M134MagazineWell.c#L5)

## R3D_MagazineWellGSh30_2

`class R3D_MagazineWellGSh30_2` : `BaseMagazineWell` · [scripts/Game/generated/Weapon/R3D_RuGunMagazineWells.c:6](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3D_RuGunMagazineWells.c#L6)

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
| `m_TargetingMode` | `R3D_EMissileTargetingMode` |  |  |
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

<details><summary>Script functions</summary>

- `void R3D_RadarTrackingInfo(IEntity trackTarget = null)`: The location used to be a member initializer reading target.GetOrigin() while target was still null, so every construction failed. It is now taken from the entity the track is created for, if one is given.

</details>

## R3D_RadarReceiverComponent

`class R3D_RadarReceiverComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Sensors/R3D_RadarReceiverComponent.c:27](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Sensors/R3D_RadarReceiverComponent.c#L27)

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

## R3D_RackSlotSyncComponent

`class R3D_RackSlotSyncComponent` : `ScriptComponent` · [scripts/Game/Weapons/R3D_RackSlotSyncComponent.c:12](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Weapons/R3D_RackSlotSyncComponent.c#L12)

Arma Reforger puts a replicated launcher of the rack's 9th slot or a later one into the 8th on a joining client. The launchers of those slots push each other out: the client's pods hang in the wrong place or not on the aircraft at all, and it weighs the aircraft without them. The server sends which launcher is in which slot; a client that has it differently puts it there. It goes on the aircraft, not on the rack.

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

## R3D_GuidanceSourceComponent

`class R3D_GuidanceSourceComponent` : `ScriptGameComponent` · [scripts/Game/Weapons/Guidance/R3D_GuidanceSourceComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Weapons/Guidance/R3D_GuidanceSourceComponent.c#L9)

<details><summary>Script functions</summary>

- `bool GetGuidancePoint(out vector point, out vector velocity)`: The point to home on now, world space, and its velocity; false while there is none (the round flies on unguided)
- `R3D_GuidanceSourceComponent Of(IEntity entity)`: The source component of an entity, if it has one

</details>

## R3D_GuidedMissileComponent

`class R3D_GuidedMissileComponent` : `ScriptGameComponent` · [scripts/Game/Weapons/Guidance/R3D_GuidedMissileComponent.c:18](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Weapons/Guidance/R3D_GuidedMissileComponent.c#L18)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_eSeeker` | `R3D_ESeekerType` | 0 | Seeker |
| `m_fSeekerHalfAngle` | `float` | 30 | Seeker view: half angle about the round's axis, degrees |
| `m_fNavConstant` | `float` | 3.5 | Navigation constant (3-5) |
| `m_fMaxG` | `float` | 12 | Most sideways acceleration, g |
| `m_fDelay` | `float` | 0.5 | Flight time before guidance starts, s (clear of the aircraft) |
| `m_bGravityCompensation` | `bool` | 1 | Hold the round up against gravity while it guides |
| `m_fSightInterval` | `float` | 0.2 | Interval of the seeker's check that it sees the point, s (0: no check) |
| `m_fNoAuthoritySpeed` | `float` | 80 | Speed below which the fins have no authority, m/s |
| `m_fFullAuthoritySpeed` | `float` | 220 | Speed from which the fins have full authority, m/s |

<details><summary>Script functions</summary>

- `void SetSource(IEntity sourceEntity)`: Server: the entity whose R3D_GuidanceSourceComponent this round homes on
- `void SetOwnTarget(IEntity target, vector spot)`: Server: the round's own target from now on: a point on an entity (entity space), or with no entity a world point
- `bool HasOwnTarget()`
- `R3D_GuidanceSourceComponent GetSource()`
- `bool IsGuiding()`: Homing on a point this frame (for tests and HUDs)
- `float GetLastRange()`: Range to the point when last guided, m (-1: never)

</details>

## R3D_LaserDesignatorComponent

`class R3D_LaserDesignatorComponent` : `R3D_GuidanceSourceComponent` · [scripts/Game/Weapons/Guidance/R3D_LaserDesignatorComponent.c:15](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Weapons/Guidance/R3D_LaserDesignatorComponent.c#L15)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vOrigin` | `vector` | 0 1 5 | Laser window, model space |
| `m_fBoresightElevation` | `float` | -3 | Boresight line: elevation from the nose line, degrees (negative: down) |
| `m_fAzimuthLimit` | `float` | 12 | Gimbal limit left and right of the nose line, degrees |
| `m_fElevationUp` | `float` | 6 | Gimbal limit above the nose line, degrees |
| `m_fElevationDown` | `float` | 30 | Gimbal limit below the nose line, degrees |
| `m_fLimitWarning` | `float` | 3 | The HUD mark warns when the spot is this close to a gimbal limit, degrees |
| `m_fMaxRange` | `float` | 7000 | Longest range the spot is taken and held at, m |
| `m_fHoldAfterRounds` | `float` | 3 | The laser stays on this long after its last round is gone, s |
| `m_fCheckInterval` | `float` | 0.1 | Interval of the server's checks of the held spot, s |

<details><summary>Script functions</summary>

- `bool IsLasing()`
- `IEntity GetTargetEntity()`: The entity the spot is held on (a vehicle), null for a point of the world
- `vector GetBoresight()`: World direction of the boresight line
- `vector GetOriginWorld()`
- `bool GetAimPoint(out vector point, out IEntity hitEntity = null)`: Where the boresight line meets the world now (the aiming mark); false beyond the range. For HUDs and the server.
- `bool GetGuidancePoint(out vector point, out vector velocity)`: The held spot, world space
- `void OnRoundLaunched(R3D_GuidedMissileComponent round)`
- `void OnRoundGone(R3D_GuidedMissileComponent round)`
- `bool Designate()`: Server: take the point under the boresight as the spot; false (laser stays off) with nothing in range
- `void Release()`: Server: laser off
- `bool NearLimit(vector point)`: The point is within m_fLimitWarning of a gimbal limit (the pilot's cue to ease off)

</details>

## R3D_TVSeekerComponent

`class R3D_TVSeekerComponent` : `R3D_LaserDesignatorComponent` · [scripts/Game/Weapons/Guidance/R3D_TVSeekerComponent.c:15](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Weapons/Guidance/R3D_TVSeekerComponent.c#L15)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fSlewRate` | `float` | 6 | Slew rate at full deflection, degrees per second |
| `m_fFieldOfView` | `float` | 3 | Field of view of the seeker picture (vertical), degrees |

<details><summary>Script functions</summary>

- `void GetSeekerAngles(out float az, out float el)`: Seeker line from the nose line, degrees right and up
- `bool IsLocked()`
- `vector GetBoresight()`: World direction of the seeker line: at the lock, else as slewed
- `void RequestLock()`: Pilot's machine: lock what is under the cross, or break the lock
- `void RequestCage()`: Pilot's machine: line back to boresight, lock broken
- `void Slew(float dAz, float dEl)`: Pilot's machine: slew by (right, up) degrees; breaks a lock
- `void SlewTo(vector point)`: Pilot's machine: point the seeker at a world point (slaved to a HUD mark, say), within the gimbal limits; breaks a lock
- `bool ServerLockAt(vector point)`: Server, for AI crews (R3D_AirAction_Attack): point the seeker at a world point and lock what is there; false when the point is outside the gimbal limits or nothing is in range
- `bool IsLocalPilot()`: The local player flies this aircraft

</details>
