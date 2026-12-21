# Vehicle parts and actions

Seats, portals, colliders and the cockpit actions (engines, APU, power, gear, autostart).

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_FoldingSeatComponent](#r3d_foldingseatcomponent), [R3D_FoldSeatAction](#r3d_foldseataction), [R3D_PoseCollider](#r3d_posecollider), [R3D_PoseColliderComponent](#r3d_posecollidercomponent), [R3D_PortalSignal](#r3d_portalsignal), [R3D_SignalPortal](#r3d_signalportal), [R3D_SignalPortalComponent](#r3d_signalportalcomponent), [R3D_StandUpAction](#r3d_standupaction), [R3D_VehiclePartBaseComponentClass](#r3d_vehiclepartbasecomponentclass), [R3D_VehiclePartBaseComponent](#r3d_vehiclepartbasecomponent), [R3D_VehicleSimulationComponent](#r3d_vehiclesimulationcomponent), [R3D_WheelComponent](#r3d_wheelcomponent), [R3D_AircraftAutostart](#r3d_aircraftautostart), [R3D_BuoyancyComponent](#r3d_buoyancycomponent), [R3D_BuoyancyComponentClass](#r3d_buoyancycomponentclass), [R3D_DynamicMassPoint](#r3d_dynamicmasspoint), [R3D_DynamicMassComponent](#r3d_dynamicmasscomponent), [R3D_ToggleAircraftAPU](#r3d_toggleaircraftapu), [R3D_ToggleAircraftEngineAction](#r3d_toggleaircraftengineaction), [R3D_ToggleAircraftGearAction](#r3d_toggleaircraftgearaction), [R3D_ToggleAircraftPower](#r3d_toggleaircraftpower)

## R3D_FoldingSeatComponent

`class R3D_FoldingSeatComponent` : `ScriptComponent` · [scripts/Game/Vehicles/R3D_FoldingSeatComponent.c:11](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_FoldingSeatComponent.c#L11)

Folding seats (e.g. the C-130's folded cargo seats). Put it on the seat part that holds the seats' compartments. The seats count as lowered while the vehicle signal is set, and always while someone sits in one: getting in (from a door or at the seat) lowers them, so no one ever sits on a folded seat. When someone sits, the server sets the signal, so the seats stay down after they get out. The signal is replicated, so every machine shows the same mesh. R3D_FoldSeatAction lowers and raises them by hand.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSignal` | `string` |  | Vehicle signal holding the lowered state (0 folded, 1 lowered); one per seat part |
| `m_LoweredMesh` | `ResourceName` |  | Mesh of the lowered seats |

<details><summary>Script functions</summary>

- `string GetSignalName()`
- `bool IsLowered()`: Lowered by the signal or by someone sitting in one of the seats
- `bool IsOccupied()`
- `void SetLoweredServer(bool lowered)`: Server only: lower or raise the seats. Raising is refused while someone sits in them.

</details>

## R3D_FoldSeatAction

`class R3D_FoldSeatAction` : `ScriptedUserAction` · [scripts/Game/Vehicles/R3D_FoldingSeatComponent.c:168](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_FoldingSeatComponent.c#L168)

Lowers or raises a part's folding seats (R3D_FoldingSeatComponent with the same signal). Put it on the vehicle, in the contexts at the seats. Raising is only offered while the seats are empty.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSignal` | `string` |  | Signal of the R3D_FoldingSeatComponent this action works |
| `m_sSeatName` | `string` | Seats | Name in the prompt, e.g. 'Lower Seats' |

<details><summary>Script functions</summary>

- `R3D_FoldingSeatComponent GetSeat()`
- `bool CanBeShownScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_PoseCollider

`class R3D_PoseCollider` · [scripts/Game/Vehicles/R3D_PoseColliderComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_PoseColliderComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sCollider` | `string` |  | Collider name in the vehicle's own model, e.g. UCX_Ramp_Main |
| `m_sSignal` | `string` |  | Vehicle signal that moves the part, e.g. RampMain |
| `m_fModelledValue` | `float` | 0 | Signal value of the pose the collider was modelled in, e.g. 0 for a ramp modelled down |
| `m_fTolerance` | `float` | 1 | The collider collides only while the signal is within this distance of the modelled value |

## R3D_PoseColliderComponent

`class R3D_PoseColliderComponent` : `ScriptGameComponent` · [scripts/Game/Vehicles/R3D_PoseColliderComponent.c:33](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_PoseColliderComponent.c#L33)

A collider inside the vehicle's own model stays in the pose it was modelled in: it does not follow animated bones. For a part that moves (a cargo ramp modelled down) such a collider is only right while the part is in that pose; anywhere else it is an invisible obstacle (a lowered-ramp collider dragging on the runway with the ramp closed). This component removes each listed collider from all collision while its signal is away from the modelled pose and restores the model's own layers when the part returns to it. Runs on every machine from the replicated signals, so the server simulation and the clients agree.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aColliders` | `array<ref R3D_PoseCollider>` |  | Body colliders of moving parts and the signals that move them |

## R3D_PortalSignal

`class R3D_PortalSignal` · [scripts/Game/Vehicles/R3D_SignalPortalComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_SignalPortalComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSignal` | `string` |  | Vehicle signal that moves the part, e.g. RampMain |
| `m_fClosedValue` | `float` | 0 | Signal value when the part is closed (portal opening 0), e.g. 35 for a ramp angle |
| `m_fOpenValue` | `float` | 1 | Signal value when the part is fully open (portal opening 1) |

## R3D_SignalPortal

`class R3D_SignalPortal` · [scripts/Game/Vehicles/R3D_SignalPortalComponent.c:17](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_SignalPortalComponent.c#L17)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sPortalName` | `string` |  | Portal object name in the model, e.g. PRT_Ramp |
| `m_aSignals` | `array<ref R3D_PortalSignal>` |  | Signals of the parts that cover the portal. The most open one sets the opening |

## R3D_SignalPortalComponent

`class R3D_SignalPortalComponent` : `ScriptGameComponent` · [scripts/Game/Vehicles/R3D_SignalPortalComponent.c:39](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_SignalPortalComponent.c#L39)

Compartment doors drive their portals through AnimVehicleLightPortal; parts moved by plain signals (a cargo ramp, a tail door) do not. This component maps those signals onto the portal opening of the vehicle's VehicleLightPortalComponent, so light and sound pass while the part is open. Visual and audio only: runs on every machine from the replicated signals and does nothing on a dedicated server.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aPortals` | `array<ref R3D_SignalPortal>` |  | Portals and the signals that open them |

## R3D_StandUpAction

`class R3D_StandUpAction` : `SCR_CompartmentUserAction` · [scripts/Game/Vehicles/R3D_StandUpAction.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_StandUpAction.c#L5)

Stand up from a cargo seat and stay in the vehicle: unlike Get Out, which leaves through a door, this puts the character on his feet on the floor in front of his seat (a step along the way he faces, on the cargo floor found by a trace), upright in the vehicle's frame, so he can walk around the cargo bay. Put it in a seat slot's AdditionalActions with the seat's context, like the slot's Get Out.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fStepForward` | `float` | 0.6 | How far in front of the seated character he stands up, metres (along the way he faces) |
| `m_fFloorSearchUp` | `float` | 1 | Highest the floor may be above the seated character's origin, metres (trace start) |
| `m_fFloorSearchDown` | `float` | 1.5 | Lowest the floor may be below the seated character's origin, metres (trace end) |

<details><summary>Script functions</summary>

- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool CanBePerformedScript(IEntity user)`
- `bool CanBeShownScript(IEntity user)`

</details>

## R3D_VehiclePartBaseComponentClass

`class R3D_VehiclePartBaseComponentClass` : `ScriptComponentClass` · [scripts/Game/Vehicles/R3D_VehiclePartBaseComponent.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_VehiclePartBaseComponent.c#L1)

<details><summary>Script functions</summary>

- `array<typename> Requires(IEntityComponentSource src)`

</details>

## R3D_VehiclePartBaseComponent

`class R3D_VehiclePartBaseComponent` : `ScriptComponent` · [scripts/Game/Vehicles/R3D_VehiclePartBaseComponent.c:13](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_VehiclePartBaseComponent.c#L13)

<details><summary>Script functions</summary>

- `vector GetBonePosition(string name)`
- `void GetBoneMatrix(string name, out vector mat[4])`
- `bool OnInitialize(R3D_VehicleSimulationComponent simulation)`
- `void OnCompute(float dt, Physics physics)`
- `void OnSimulate(float dt, Physics physics)`

</details>

## R3D_VehicleSimulationComponent

`class R3D_VehicleSimulationComponent` : `ScriptComponent` · [scripts/Game/Vehicles/R3D_VehicleSimulationComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/R3D_VehicleSimulationComponent.c#L5)

<details><summary>Script functions</summary>

- `float GetNumberWheels()`
- `float GetDensity()`
- `void R3D_VehicleSimulationComponent(IEntityComponentSource src, IEntity ent, IEntity parent)`
- `vector GetModelVelocityAt(vector relPos)`
- `vector GetWorldVelocityAt(vector relPos)`
- `void Multiply4(vector inTransform[4], inout vector outTransform[4])`
- `void InvMultiply4(vector inTransform[4], inout vector outTransform[4])`
- `void Multiply3(vector inTransform[4], inout vector outTransform[4])`
- `void InvMultiply3(vector inTransform[4], inout vector outTransform[4])`
- `void VMultiply4(vector inVector, inout vector outVector)`
- `void VInvMultiply4(vector inVector, inout vector outVector)`
- `void VMultiply3(vector inVector, inout vector outVector)`
- `void VInvMultiply3(vector inVector, inout vector outVector)`
- `void Debug_Add(Shape shape)`
- `void Debug_Add(R3D_DebugShape shape)`
- `void Debug_Add(DebugText text)`
- `void Debug_Clear()`

</details>

## R3D_WheelComponent

`class R3D_WheelComponent` : `R3D_VehiclePartBaseComponent` · [scripts/Game/Vehicles/Drivers/R3D_WheelComponent.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Drivers/R3D_WheelComponent.c#L5)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Bone` | `int` | -1 | Wheel bone |
| `m_Radius` | `float` | 0.5 | The radius of the wheel |
| `m_TraceLayer` | `int` | 0 | LayerMask |
| `m_Stiffness` | `float` |  | TODO: spring rate |
| `m_CompressionDamper` | `float` |  |  |
| `m_RelaxationDamper` | `float` |  |  |
| `m_MaxTravelUp` | `float` |  |  |
| `m_MaxTravelDown` | `float` |  |  |
| `m_SignalName` | `string` |  |  |
| `m_ControlIndex` | `int` |  |  |
| `m_FrictionCoefs` | `vector` | 1.5 0 0.5 |  |
| `m_Brake` | `bool` |  |  |

<details><summary>Script functions</summary>

- `string GetBoneNameForIndex(int index)`
- `bool OnInitialize(R3D_VehicleSimulationComponent simulation)`
- `void OnCompute(float dt, Physics physics)`
- `void OnSimulate(float dt, Physics physics)`

</details>

## R3D_AircraftAutostart

`class R3D_AircraftAutostart` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_AircraftAutostart.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_AircraftAutostart.c#L1)

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBePerformedScript(IEntity user)`
- `bool CanBeShownScript(IEntity user)`

</details>

## R3D_BuoyancyComponent

`class R3D_BuoyancyComponent` : `R3D_VehiclePartBaseComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_BuoyancyComponent.c:7](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_BuoyancyComponent.c#L7)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_LinearDamp` | `float` | 0.000001 |  |
| `m_LinearDampSquared` | `float` | 0.000001 |  |
| `m_AngularDamp` | `float` | 100.0 |  |
| `m_AngularDampSquared` | `float` | 100.0 |  |
| `m_CPDrag1` | `float` | 100.0 |  |
| `m_CPDrag2` | `float` | 100.0 |  |
| `m_FPDrag` | `float` | 0.4 |  |
| `m_CSDrag1` | `float` | 100.0 |  |
| `m_CSDrag2` | `float` | 100.0 |  |
| `m_FSDrag` | `float` | 0.4 |  |
| `m_VRDrag` | `float` | 1.0 |  |
| `m_SlamCoeff` | `float` | 0.2 |  |

<details><summary>Script functions</summary>

- `void Tetrahedron(inout int triangle, float dt, Physics physics)`
- `float ClipTriangle(vector normal, float dt, vector v1, vector v2, vector v3, float d1, float d2, float d3)`
- `void OnSimulate(float dt, Physics physics)`
- `void OnDebugUpdate(float dt)`
- `vector GetDebugPosition()`

</details>

## R3D_BuoyancyComponentClass

`class R3D_BuoyancyComponentClass` : `R3D_VehiclePartBaseComponentClass` · [scripts/Game/Vehicles/Miscellaneous/R3D_BuoyancyComponentClass.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_BuoyancyComponentClass.c#L1)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Model` | `ResourceName` |  |  |
| `m_Position` | `PointInfo` |  |  |
| `m_Size` | `vector` |  |  |

<details><summary>Script functions</summary>

- `void R3D_BuoyancyComponentClass(IEntityComponentSource componentSource, IEntitySource parentSource, IEntitySource prefabSource)`
- `void Load()`
- `bool CreateBodyFromMesh(string path)`
- `bool CreateFromBoundingBox()`
- `void RenderDebug(R3D_VehicleSimulationComponent simulation)`

</details>

## R3D_DynamicMassPoint

`class R3D_DynamicMassPoint` · [scripts/Game/Vehicles/Miscellaneous/R3D_DynamicMassComponent.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_DynamicMassComponent.c#L1)

<details><summary>Script functions</summary>

- `void R3D_DynamicMassPoint(float m, vector p)`

</details>

## R3D_DynamicMassComponent

`class R3D_DynamicMassComponent` : `ScriptComponent` · [scripts/Game/Vehicles/Miscellaneous/R3D_DynamicMassComponent.c:14](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_DynamicMassComponent.c#L14)

<details><summary>Script functions</summary>

- `void AddMass(float mass, vector localPos)`
- `void ResetInitialMassProperties()`: Go back to initial state
- `void GetAllChildren(notnull IEntity parent, notnull out array<IEntity> entityArray, bool recursive = false)`
- `void UpdateRecursiveMassProperties()`

</details>

## R3D_ToggleAircraftAPU

`class R3D_ToggleAircraftAPU` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftAPU.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftAPU.c#L1)

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`

</details>

## R3D_ToggleAircraftEngineAction

`class R3D_ToggleAircraftEngineAction` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftEngine.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftEngine.c#L1)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `idx` | `int` | -1 | Engine number this action starts or stops (ADM_EngineComponent Eng Index); -1 for all engines |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBePerformedScript(IEntity user)`
- `bool CanBeShownScript(IEntity user)`

</details>

## R3D_ToggleAircraftGearAction

`class R3D_ToggleAircraftGearAction` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftGear.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftGear.c#L1)

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBeShownScript(IEntity user)`

</details>

## R3D_ToggleAircraftPower

`class R3D_ToggleAircraftPower` : `ScriptedUserAction` · [scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftPower.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Vehicles/Miscellaneous/R3D_ToggleAircraftPower.c#L1)

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBePerformedScript(IEntity user)`

</details>
