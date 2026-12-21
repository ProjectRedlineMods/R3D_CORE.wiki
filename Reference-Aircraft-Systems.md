# Aircraft systems

Optional components that add to the flight model: autopilot, weight, ditching, touchdown effects, propeller blur, cockpit control animation, engine effects and exhaust heat haze, light interlocks, the weight counter panel and store weights, ejection seats, windshield rain and wipers, and preloading.

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_Preload](#r3d_preload), [R3D_SrvOptions](#r3d_srvoptions), [R3D_AircraftDitchingComponent](#r3d_aircraftditchingcomponent), [R3D_AircraftMassComponent](#r3d_aircraftmasscomponent), [R3D_AutopilotComponent](#r3d_autopilotcomponent), [R3D_CockpitControlVariable](#r3d_cockpitcontrolvariable), [R3D_CockpitControlsAnimComponent](#r3d_cockpitcontrolsanimcomponent), [R3D_ExhaustHeatEntry](#r3d_exhaustheatentry), [R3D_ExhaustHeatComponent](#r3d_exhaustheatcomponent), [R3D_PropBlurEntry](#r3d_propblurentry), [R3D_PropBlurComponent](#r3d_propblurcomponent), [R3D_StoreWeightComponent](#r3d_storeweightcomponent), [R3D_TouchdownEffectsComponent](#r3d_touchdowneffectscomponent), [R3D_WiperModeAction](#r3d_wipermodeaction), [R3D_TakeoffWeightLimit](#r3d_takeoffweightlimit), [R3D_WeightCounterComponent](#r3d_weightcountercomponent), [R3D_HeatHazeComponent](#r3d_heathazecomponent), [R3D_EjectorInterfaceMk82](#r3d_ejectorinterfacemk82), [R3D_EjectorInterfaceFAB250M62](#r3d_ejectorinterfacefab250m62), [R3D_EjectorInterfaceFAB500M62](#r3d_ejectorinterfacefab500m62), [R3D_EjectorInterfaceS8KOM](#r3d_ejectorinterfaces8kom), [R3D_EjectorInterfaceKh25ML](#r3d_ejectorinterfacekh25ml), [R3D_EjectorInterfaceAGM65](#r3d_ejectorinterfaceagm65), [R3D_EjectedSeat](#r3d_ejectedseat), [R3D_EjectionSeatComponent](#r3d_ejectionseatcomponent), [R3D_EjectAction](#r3d_ejectaction), [R3D_CanopyLaunch](#r3d_canopylaunch), [R3D_RainLayerComponent](#r3d_rainlayercomponent), [R3D_RainSurface](#r3d_rainsurface), [R3D_WindshieldWiper](#r3d_windshieldwiper), [R3D_WindshieldRainComponent](#r3d_windshieldraincomponent), [R3D_AircraftPresentationSystem](#r3d_aircraftpresentationsystem), [R3D_LightInterlockComponent](#r3d_lightinterlockcomponent), [R3D_EffectParticleAircraftEngineAction](#r3d_effectparticleaircraftengineaction)

## R3D_Preload

`class R3D_Preload` · [scripts/Game/R3D_Preload.c:22](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/R3D_Preload.c#L22)

The first-time cost of an aircraft is paid when the game starts instead of in play. The first entity of a big prefab that a game creates loads its meshes, materials and the rest: the first C-130 to stream in to a client took about 100 ms, one frame, and every C-130 after it about 5 ms for the rest of the session (the engine keeps them once loaded). A dedicated server pays it too: a stick of paratroopers' first canopies held a server frame for 30-45 ms. So when the game starts, every machine creates each registered prefab once, out of sight and not replicated, one a frame, and deletes it the next frame (a server before any player has joined). Core registers its parachutes and pallet. An aircraft mod registers its own prefabs with a modded class that calls super, so the lists of several mods add up: modded class R3D_Preload { override void CollectPrefabs(notnull array<ResourceName> prefabs) { super.CollectPrefabs(prefabs); prefabs.Insert("{9BF2099EE33D7D15}Prefabs/Vehicles/FixedWing/R3D_C130/R3D_C130.et"); } } Register a base prefab, not every variant: variants share its meshes, and each one loaded here stays in memory.

<details><summary>Script functions</summary>

- `void CollectPrefabs(notnull array<ResourceName> prefabs)`: The prefabs to load once. Core: the parachute canopies and the cargo pallet. Aircraft mods add theirs (see above).
- `void Start()`: Called each time a game starts (R3D_Game.c): a new world is preloaded afresh (prefabs already loaded cost only a few milliseconds), and an earlier run that has not finished is stopped

</details>

## R3D_SrvOptions

`class R3D_SrvOptions` : `JsonApiStruct` · [scripts/Game/R3D_SrvOptions.c:1](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/R3D_SrvOptions.c#L1)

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

`class R3D_AircraftMassComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_AircraftMassComponent.c:21](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AircraftMassComponent.c#L21)

Makes an aircraft as heavy as what it carries. The prefab's physics Mass is the empty weight; on top of it come - supplies in its resource store (kg per supply point, vanilla crates weigh about 1.25 kg per supply), - fuel in its fuel tanks (kg per litre), - vehicles attached to it (cargo slots), at their own physics mass, - people in its seats (kg each, with kit), - with m_bCountStores, the bombs and rockets loaded on its hardpoints (their own physics mass; they leave the hierarchy when released, so the weight drops as they go), and the racks, pods and guns that carry an R3D_StoreWeightComponent, with the ammunition of the guns, - extra payload a mission or a test sets. Payload is everything but the fuel; it may not pass the maximum payload (loading checks CanCarry). Every machine works the weight out from state it already has replicated (supplies, fuel, attachments, seats), so the physics on the owner and the prediction on the clients agree and nothing extra goes over the network. The mass only changes when the load changes by more than a few kilograms, checked once a second. Replaces R3D_DynamicMassComponent on aircraft: do not use both on one prefab.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fKgPerSupply` | `float` | 1.25 | *Weight.* Weight of one supply point, kg (vanilla crates: 50 kg for 40 supplies) |
| `m_fKgPerLitre` | `float` | 0.8 | *Weight.* Fuel density, kg per litre (jet fuel 0.8) |
| `m_fKgPerPerson` | `float` | 100 | *Weight.* Weight of a person on board with kit, kg |
| `m_fMaxPayload` | `float` | 19051 | *Weight.* Maximum payload, kg (C-130J: 42,000 lb); 0 for no limit |
| `m_bCountStores` | `bool` | 0 | *Weight.* Count the stores loaded on the hardpoints (ejectable bombs and rockets, at their physics mass) as payload |
| `m_vInertia` | `vector` | 0 0 0 | Resistance to turning (pitch, yaw, roll), kg m^2, at m_fInertiaMass: give the prefab's InertiaOverride values. It then grows and shrinks with the weight, so a loaded aircraft answers more slowly; the physics engine keeps it the same whatever the weight. 0 0 0: left alone |
| `m_fInertiaMass` | `float` | 0 | Weight the m_vInertia values are for, kg (0: left alone) |
| `m_fStoreDrag` | `float` | 0 | *Weight.* Air drag of the loaded stores: drag area x drag coefficient (m^2) of a 1 kg one, growing with mass^(2/3) as a body's size does. 0.0006 gives 0.024 m^2 for 250 kg. 0: none. Needs the stores counted |
| `m_bStoreImbalance` | `bool` | 0 | *Weight.* An uneven load on the hardpoints pulls the heavier wing down. Needs the stores counted |
| `m_bLoadBalance` | `bool` | 0 | *Weight.* Where the load sits moves the balance point: vehicles and pallets in the cargo slots, people in the seats and (counted) stores weigh at their own positions, and the flight model adds the moment of the shifted centre of mass (the physics engine's own stays where the prefab put it). With m_vInertia, their distance from the centre also adds to the resistance to turning. Supplies, fuel and extra payload stay at the centre. Replaces m_bStoreImbalance |
| `m_fInterval` | `float` | 1 | *Weight.* How often the weight is worked out, seconds |

<details><summary>Script functions</summary>

- `void UpdateMass()`: Work the weight out now and give it to the physics
- `vector GetBalanceOffset()`: m_bLoadBalance: where the real centre of mass sits relative to the physics one, model frame, metres
- `void SetExtraPayload(float kg)`: Extra payload in kg on top of what the aircraft counts itself (mission settings, supply flights, tests). Set on the authority it is replicated to every machine; set on a client it weighs only there until the authority's value arrives.
- `float GetEmptyMass()`
- `float GetPayload()`: Everything carried except the fuel, kg
- `float GetCargoMass()`: Vehicles and pallets in the cargo slots, kg (part of the payload)
- `float GetStoresMass()`: Bombs and rockets on the hardpoints, kg (part of the payload; 0 unless m_bCountStores)
- `float GetStoresDrag(out float side)`: Drag area x coefficient of the stores, m^2, and how far right of the centreline it acts, metres
- `float GetStoresImbalance()`: Uneven load, kg x metres right of the centreline (0 unless m_bStoreImbalance)
- `float GetFuelMass()`
- `float GetTotalMass()`
- `float GetMaxPayload()`
- `float GetKgPerSupply()`
- `bool CanCarry(float kg)`: May this much more be loaded without passing the maximum payload?
- `float GetSupplyRoom()`: How many more supplies fit within the maximum payload (-1: no limit)
- `string DebugState()`

</details>

## R3D_AutopilotComponent

`class R3D_AutopilotComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_AutopilotComponent.c:48](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_AutopilotComponent.c#L48)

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
| `m_fGoAroundPitch` | `float` | 8 | *Landing.* Go-around: the nose comes straight up to at least this attitude, deg (the stall margin still caps it) |
| `m_fReferenceMass` | `float` | 0 | *Landing.* Weight the landing speeds are set for, kg; 0: the prefab's physics mass (empty). Heavier flies faster by sqrt(mass / this) |
| `m_fLandingFlaps` | `float` | 1 | *Landing.* Flap lever for the landing, 0..1 (half flaps are set on the way to the final approach) |
| `m_fApproachMargin` | `float` | 5 | *Landing.* Stall margin kept on the approach: speed is added while the wing comes closer to its stall than this, degrees |
| `m_fGlideSlope` | `float` | 3 | *Landing.* Glide path angle, degrees |
| `m_fAimPoint` | `float` | 150 | *Landing.* Aim point: where the glide path meets the runway, metres past the threshold (the flare then carries the aircraft about 250 m further before the wheels touch) |
| `m_fFlareFloat` | `float` | 40 | *Landing.* How far the flare carries the wheels past where the glide path meets the runway, metres: aiming at a runway's touchdown zone, the glide path meets the runway this far short of the zone |
| `m_fMinAimPoint` | `float` | 60 | *Landing.* Closest the glide path may meet the runway to the threshold when aiming at a touchdown zone, metres |
| `m_fFinalLength` | `float` | 6000 | *Landing.* Length of the straight final approach, metres from the threshold |
| `m_fFlareHeight` | `float` | 12 | *Landing.* Flare height: wheels above the runway, metres |
| `m_fFlareIdleFrac` | `float` | 1 | Part of the flare height below which the power goes to idle (1: from the start of the flare). Lower for an aircraft that loses speed quickly with the power off: it keeps its approach power until this close to the runway |
| `m_bFlareKeepSpeed` | `bool` | 0 | *Landing.* Flare: keep the speed added for the stall margin until the power comes off (m_fFlareIdleFrac). Off: it is taken away from the start of the flare, which cuts the power there; a heavy aircraft with a lot of drag then drops onto the runway |
| `m_fDecrabHeight` | `float` | 0 | Crosswind landing: wheel height (m) below which the flare turns the nose onto the runway heading with the rudder, so the wheels touch pointing down the runway and not across it. 0: no rudder in the flare (the aircraft lands with whatever crab the wind gives it). Set per aircraft: a second or so before touchdown at its flare sink rate |
| `m_fDecrabGain` | `float` | 0.1 | Crosswind landing: rudder (0..1) per degree the nose is off the runway heading, below m_fDecrabHeight |
| `m_bFlareHoldLine` | `bool` | 0 | *Landing.* Crosswind landing: hold the centreline with the crab all the way down the flare, instead of letting the track follow the nose as the wheels come down (which drifts a heavy aircraft with a long flare downwind). Use with m_fDecrabHeight |
| `m_fYawDamping` | `float` | 0 | Rudder (0..1) taken off per degree a second the nose is swinging, in the flare alignment and on the landing roll. 0: none. For an aircraft whose rudder swings the nose from side to side on the runway at speed (a strong crosswind) |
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
| `m_fRotateSpeed` | `float` | 190 | *Takeoff.* Rotation speed at the reference weight, km/h (heavier rotates faster by sqrt(mass / reference)) |
| `m_bAirspeedSpeeds` | `bool` | 0 | *Takeoff.* Speeds are airspeeds: rotation, the takeoff reject check and the speed the throttle holds use the speed through the air (ground speed plus the flight model's wind), so a headwind lifts off sooner and a tailwind later. Off: ground speed (the old behaviour) |
| `m_fRotatePitch` | `float` | 6 | *Takeoff.* Rotation attitude, degrees: held until the wheels leave the runway (below the tail strike pitch) |
| `m_fTakeoffFlaps` | `float` | 0.5 | *Takeoff.* Flap lever for the takeoff, 0..1 |
| `m_fRunupTime` | `float` | 3 | *Takeoff.* Run-up: seconds on the brakes with the power coming up and the flaps going out before the brakes come off |
| `m_fEngineStartTime` | `float` | 0 | *Takeoff.* Cold start: seconds from the engines being switched on until the autopilot lets the aircraft move (taxi, line-up, run-up). It holds on the parking brake with the power off until then, and until every running engine has reached idle. Set per aircraft to its engine start time (the engines' m_fSpinUpTime, plus any wait wanted on top); 0: move as soon as the engines are at idle |
| `m_fClimbOutSpeed` | `float` | 280 | *Takeoff.* Climb-out speed at the reference weight, km/h |
| `m_fGearUpHeight` | `float` | 8 | *Takeoff.* Gear up once climbing with the wheels this high, metres |
| `m_fFlapsUpHeight` | `float` | 120 | *Takeoff.* Flaps up at this height above the runway, metres |
| `m_fTakeoffClearHeight` | `float` | 300 | *Takeoff.* Climb straight ahead to this height above the runway, then hold the runway heading there, metres |
| `m_fInitialClimbHeight` | `float` | 30 | *Takeoff.* After lift-off hold the initial climb pitch up to this height above the runway, then fly the climb-out, metres |
| `m_fInitialClimbPitch` | `float` | 9 | *Takeoff.* Pitch held from lift-off up to the initial climb height (the rotation pitch near the stall), degrees |
| `m_fRejectShare` | `float` | 0.7 | *Takeoff.* Reject the takeoff below 80 % of the rotation speed past this share of the runway |
| `m_fTaxiSpeed` | `float` | 25 | *Taxi.* Taxi speed on straight taxiways, km/h |
| `m_fTaxiTurnSpeed` | `float` | 10 | *Taxi.* Taxi speed through turns, km/h |
| `m_fLowBank` | `float` | 15 | *Gains.* Turning while well below the wanted height (e.g. climbing back after an attack's pull-out): the bank is eased down to this, degrees, so the climb is not lost in the turn. A heavy aircraft needs it shallow; one with thrust to spare (A-10) can turn tighter. At most the max bank |
| `m_fGroundTurnRadius` | `float` | 0 | *Taxi.* Taxi after a landing: when the way off lies behind, roll on and turn round at the runway's end across its width on a circle of this radius, m (the nose wheel's tightest turn), instead of turning on the spot where it stopped. 0: off |
| `m_fGroundHalfTrack` | `float` | 2.5 | *Taxi.* Runway-end turn: half the distance across the outer main wheels, m, used only when no wheel is on the ground to measure (the turn measures each wheel's swept circle and tightens its radius to fit a narrow runway) |
| `m_fGroundMinRadiusFrac` | `float` | 0.6 | *Taxi.* Runway-end turn on a runway too narrow for the full radius: the tightest radius tried, as a fraction of m_fGroundTurnRadius. Below that the turn is not attempted (straight on to the node) |
| `m_fGroundTurnClearance` | `float` | 1.5 | *Taxi.* Runway-end turn: room kept between the outermost wheel's swept circle and the runway edge, m (the path is not followed exactly) |
| `m_fRolloutSteerLearn` | `float` | 0 | *Landing.* Landing roll: nose wheel steering learned against a steady pull to one side, per degree off and second (C-130: 0.03). 0: none; on a light aircraft it overshoots in a crosswind |
| `m_fRolloutSteerDamping` | `float` | 0 | *Landing.* Landing roll: nose wheel steering taken off per degree a second the nose is already turning, so it does not weave or swing round in a crosswind (0.02 to 0.05). 0: none |
| `m_fRolloutRudderGain` | `float` | 0.08 | *Landing.* Landing roll: rudder per degree off the centreline aim point |
| `m_fTaxiMaxThrottle` | `float` | 0.6 | *Taxi.* Most throttle used to taxi |
| `m_fTaxiThrottleStart` | `float` | 0.2 | *Taxi.* Throttle it starts taxiing with (it learns what holds the taxi speed from there) |
| `m_fWheelbase` | `float` | 10 | *Taxi.* Wheelbase, nose wheel to main wheels, metres (for the steering) |
| `m_fTaxiStopRadius` | `float` | 1.5 | *Taxi.* The taxi ends this close to the last point, metres |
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
| `m_fGainRefSpeed` | `float` | 0 | *Gains.* Speed the pitch gain, damping and elevator trim rate are set for, km/h. The elevator's power grows with the square of the speed, so away from it they are scaled by (this / speed)^2, within the two limits below; without it, gains that fly the approach well swing the nose at top speed. 0 = off (fixed gains, as before) |
| `m_fGainMinScale` | `float` | 0.2 | *Gains.* Pitch gain scaling never below this share (fast) |
| `m_fGainMaxScale` | `float` | 1 | *Gains.* Pitch gain scaling never above this share (slow, below the reference speed) |
| `m_fRollGainRefSpeed` | `float` | 0 | *Gains.* As m_fGainRefSpeed, for the roll gain and damping in flight: above this speed they are scaled by (this / speed)^2, never below m_fGainMinScale (an aileron strong enough for the circuit rocks the wings from stop to stop at top speed). 0 = off |
| `m_fMaxPush` | `float` | 0.6 | *Gains.* Most push the autopilot puts on the elevator in normal flight (0..1) |
| `m_fStallRecoveryPush` | `float` | 1 | *Gains.* Most push once the main wing is stalled (stall protection on): stall recovery. Reached 3 degrees past the stall; at least m_fMaxPush |
| `m_fStallRecoveryGain` | `float` | 0.15 | *Gains.* Extra push per degree past the main wing's stall (stall protection on): the attitude loop alone, pitch eased a few degrees, held the elevator near neutral at a deep stall's high angle of attack |
| `m_fStallPullFloor` | `float` | 0.2 | *Gains.* Pull limit at the main wing's stall (stall protection on, not in the flare); full pull from the stall warning margin up. 1 = no limit (as before) |
| `m_fElevatorTrimRate` | `float` | 0.01 | *Gains.* Elevator trim found per degree of pitch error and second: the steady elevator the attitude needs at this speed, weight and balance, as a pilot trims it |
| `m_fElevatorTrimStart` | `float` | 0 | *Gains.* Elevator trim it starts flying with (the steady up elevator this aircraft usually needs in level flight); it learns from there |
| `m_fRollGain` | `float` | 0.04 | *Gains.* Aileron per degree of bank error |
| `m_fRollDamping` | `float` | 0.03 | *Gains.* Aileron per degree a second of roll rate (damping) |
| `m_fAileronTrimRate` | `float` | 0 | *Gains.* Aileron trim learnt while the bank stays off the wanted one, per degree and second: holds the wings against an uneven load (Su-25: 0.004). Without it the heavy wing keeps the aircraft banked and it drifts off the approach. 0: none |
| `m_fMaxAileron` | `float` | 0.5 | *Gains.* Largest aileron input |
| `m_fSpeedGain` | `float` | 0.012 | *Gains.* Throttle per km/h of speed error |
| `m_fThrottleTrimRate` | `float` | 0.006 | *Gains.* Throttle trim found per km/h of speed error and second |
| `m_fClimbThrottle` | `float` | 0.04 | *Gains.* Throttle added per m/s of wanted climb rate |
| `m_fBankPitch` | `float` | 8 | *Gains.* Extra nose-up pitch in a bank, degrees per unit of (load factor - 1): holds the height in turns |
| `m_fAltitudeDeadband` | `float` | 10 | *Smoothing.* Altitude errors smaller than this are eased in gently (no hunting about the target), metres |
| `m_fClimbSlew` | `float` | 1.5 | *Smoothing.* Fastest change of the wanted climb rate, m/s each second |
| `m_fPitchSlew` | `float` | 3 | *Smoothing.* Fastest change of the wanted pitch, degrees a second |
| `m_fDiveRecoverySlew` | `float` | 10 | *Smoothing.* Fastest change of the wanted pitch while the nose is below the lowest pitch (m_fMinPitch), degrees a second: the pull out of a steep dive (after a stall recovery or an upset). At m_fPitchSlew the A-10 took 15 s to come up from 65 degrees nose down |
| `m_fBankSlew` | `float` | 10 | *Smoothing.* Fastest change of the wanted bank, degrees a second |
| `m_fStickSmoothing` | `float` | 0.25 | *Smoothing.* Stick smoothing time, seconds |
| `m_fThrottleSlew` | `float` | 0.3 | *Smoothing.* Fastest throttle movement, full travel a second |
| `m_fAimMaxDive` | `float` | 30 | *Aim.* AIM: steepest dive, degrees. A point that needs a steeper line is flown at this angle; diving 10 degrees past it starts the pull-out |
| `m_fAimPullG` | `float` | 4 | *Aim.* AIM: pull-out load factor, g, for an aircraft without an R3D_AircraftOverstressComponent limit (with one: 0.8 of its limit) |
| `m_fAimImpactTime` | `float` | 4 | *Aim.* AIM: pull out when the straight flight path meets the ground within this many seconds |
| `m_fAimClimbAfter` | `float` | 300 | *Aim.* AIM: after the pull-out, HOLD this many metres above the bottom of the pull-out |
| `m_fAimRudderGain` | `float` | 0 | *Aim.* AIM dive: rudder (0..1) per degree of sideslip, to fly the nose along the flight path (no crab onto the target). 0: no rudder |
| `m_bAimSpeedBrakes` | `bool` | 1 | *Aim.* AIM dive: the speed brakes out to hold the speed given to EngageAim (in again for the pull-out) |
| `m_fFloorDecay` | `float` | 3 | *Terrain.* Fastest drop of the terrain floor once past high ground, m/s |
| `m_bStallProtection` | `bool` | 1 | *Limits.* Stall protection: ease the bank and the pull, add power, while the wing nears its stall (ADM_FixedWingSimulation StallMargin) |

<details><summary>Script functions</summary>

- `float WeightFactor()`: Speeds for the same lift at the current weight: sqrt(mass / reference mass), 0.8 .. 1.6
- `bool IsAuthority()`: Commands (authority only: the server, or the single player game) True where the commands can be given
- `void EngageHold(float heading, float altitude, float speedKmh = 0)`: Fly a heading (degrees) at an altitude above sea level (metres) and speed (km/h; 0 for the cruise speed)
- `void EngageRoute(notnull array<vector> points, float speedKmh = 0, bool loop = false)`: Fly through points (x, altitude above sea level, z), at a speed (km/h; 0 for the cruise speed). After the last point it starts again (loop), or orbits the last point.
- `void EngageAim(vector aimPoint, float floorAglM, float speedKmh = 0)`: Dive at a point (world position, its y is used) with the flight path on it, at a speed (km/h; 0 keeps the speed of the last command), no steeper than m_fAimMaxDive. Pulls out by itself, at AimPullG(), so the wheels stay above floorAglM and the path never meets the ground within m_fAimImpactTime; once climbing again it goes to HOLD on the heading of the moment, m_fAimClimbAfter above the bottom of the pull-out. Wings level through the pull-out.
- `void SetAimPoint(vector aimPoint)`: Move the point of a dive already under way (a moving target, or another one picked); does not start a new dive
- `bool IsAimed(float degTol)`: In AIM, not pulling out, and the flight path within degTol degrees of the line to the point
- `float AimSlantRange()`: Metres from the aircraft to the aim point; -1 when not in AIM
- `float GetAimSpeedBrake()`: In AIM and the pull-out has started (stop firing) AIM dive: the speed brake share out (0: in)
- `bool IsAimPullingOut()`
- `float AimPullG()`: Load factor of the pull-out, g: 0.8 of the overstress limit where the aircraft has one, else m_fAimPullG
- `void EngageOrbit(vector centre, float radius, bool right, float altitude, float speedKmh = 0)`: Circle a point (its y is ignored) at a radius (metres), to the right (clockwise seen from above) or left
- `bool IsAssaultLanding()`: The landing profile: normal, or the assault landing for a short runway (steep, short, firm) Short runway: the assault landing (decided from the replicated runway length, so on every machine alike)
- `void EngageLanding(vector threshold, float heading, float length, float touchdown = 0)`: Land on a runway: threshold is the start of the usable runway on its centreline (its y is the runway elevation; 0 or less: the ground there), heading the landing direction (degrees), length the usable metres from the threshold. Flies to a gate m_fFinalLength out on the extended centreline, lowers the gear and flaps, flies the glide path to the aim point, flares, touches down and stops on the runway. Then the autopilot disengages with the parking brake set. touchdown: where the wheels should touch, metres past the threshold (0: the aircraft's own aim point)
- `float PredictStop(float along, float groundSpeed)`: Where the aircraft would stop (metres past the threshold) if it touched down now or at the aim point, whichever is later: touchdown at m_fTouchdownSpeedShare of the speed now, then braking and reverse thrust. Brakes slow any weight about alike (their grip grows with the weight); reverse thrust is a fixed force, so it slows a heavy aircraft less.
- `bool CommandGoAround(string reason)`: Go around now, from the final approach or the flare (a pilot's or a mission's call, or a test): the same go-around the autopilot flies on its own, counted against m_iLandingAttempts. Call it on the authority or on the simulating owner; the authority passes it on to an owning client. True if flown here, or (authority, client owner) passed on: the owner still ignores it unless it is on final or in the flare of that same landing. False if not landing, or here not on final or in the flare.
- `bool IsLandingAborted()`: The landing was called off after m_iLandingAttempts tries; the aircraft circles the airfield
- `void SetNoBoarding(bool noBoarding)`: Authority: players cannot get into this aircraft (AI-only flights such as supply flights); replicated
- `bool IsNoBoarding()`
- `string GetGoAroundReason()`: Why the last go-around was flown
- `float GetPredictedStop()`: Last predicted stop, metres past the threshold (0 before the short final)
- `void EngageTaxi(notnull array<vector> path, float speedKmh = 0)`: Taxi and takeoff On the ground: follow points (x, -, z) at taxi speed (km/h; 0 for m_fTaxiSpeed), slowing for the turns, and stop on the last point with the parking brake set. Then the autopilot disengages.
- `bool EngageTaxiTo(notnull R3D_AirfieldData airfield, string node, float speedKmh = 0)`: Taxi through an airfield's taxi network to one of its nodes. False if there is no way there.
- `void EngageTakeoff(vector threshold, float heading, float length)`: Take off on a runway from where the aircraft stands on it (lined up, engines running or not: they are started). threshold is where the runway starts in the takeoff direction (on the centreline), heading that direction, length the usable metres from the threshold. Run-up on the brakes, roll, rotate, climb straight ahead, gear and flaps up, then HOLD the runway heading m_fTakeoffClearHeight above the runway.
- `void EngageTakeoffRunway(notnull R3D_AirfieldRunway runway)`: Take off on an airfield runway
- `void SetTaxiAfterLanding(R3D_AirfieldData airfield, string node)`: After the landing now flown: taxi on to an airfield node as the rollout slows to taxi speed, without stopping on the runway first (authority; null clears it)
- `void SetTakeoffAfterTaxi(R3D_AirfieldRunway runway)`: After the taxi now driven: take off on this runway, turning onto it from the last stretch of the taxi without stopping before the line-up (authority; null clears it)
- `bool IsTaxiByTurnoff()`: Authority: the taxi now driven leaves the runway by one of its set turnoffs (nothing to add to the way off)
- `bool IsTurningBackOnRunway()`: Authority: turning back on the runway after the landing, with the taxi to the queued node to follow by itself
- `void EngageLandingRunway(notnull R3D_AirfieldRunway runway)`: Land on an airfield runway
- `float GetEngineStartTime()`: Seconds this aircraft stands still after a cold start before the autopilot moves it (the prefab's value): whatever times a taxi or takeoff from outside (a mission, a test) adds this to its own limit
- `void PilotTookOver()`: A player in the pilot seat moved the stick, pedals or throttle well past the centre while this was flying (ADM_AirplaneInput): the autopilot lets go, here or (from the player's machine) on the authority
- `R3D_ETakeoffPhase GetTakeoffPhase()`: TAKEOFF: where it has got to (on the machine flying it)
- `bool IsTakeoffRejected()`: The last takeoff was rejected (too slow for the runway left)
- `float GetLiftoffAlong()`: The last takeoff's lift-off: metres past the threshold (-1 before) and speed, km/h
- `float GetLiftoffKmh()`
- `float GetTaxiRemaining()`: TAXI: metres still to go along the path
- `void Disengage()`: Leave the controls where they are and stop flying
- `void SetTargets(float altitude, float speedKmh = 0)`: Change the altitude (above sea level) and speed (km/h; 0 to keep it) of whatever is being flown
- `void HotStart(float speedKmh = 0)`: Authority: start in the air: engines running, gear up, flying straight ahead at speedKmh, then hold the heading and present altitude (call another Engage* after this to fly something else)
- `float TurnRadius(float speedKmh)`: Radius of a level turn at the largest bank angle, metres
- `R3D_EAutopilotMode GetMode()`: State
- `bool IsEngaged()`
- `int GetRouteIndex()`: Route point being flown to
- `float GetWantedAltitude()`: Altitude the autopilot is flying to now (the commanded one, or higher over high ground), above sea level
- `float GetPitchWant()`: Lowest altitude the flight path keeps over the ground ahead, above sea level Pitch the loop is flying to, degrees (for tests and displays)
- `float GetElevatorCommand()`: Elevator commanded, -1 push .. 1 pull
- `float GetTerrainFloor()`
- `R3D_ELandPhase GetLandPhase()`: LAND: where the landing has got to (on the machine flying it)
- `void GetRunwayPosition(out float along, out float off)`: LAND: metres past the threshold along the runway, and off the centreline (+ right)
- `bool IsGlideCaptured()`: LAND: flying the glide path (or below it: flare, rollout)
- `int GetGoArounds()`: LAND: missed approaches flown
- `string DebugState()`
- `float FlownKmh(vector vel, float kmh)`: Share of the set pitch gains to use at this speed: (m_fGainRefSpeed / speed)^2 within the limits, 1 when off The speed the autopilot flies by, km/h: the airspeed with m_bAirspeedSpeeds (ground velocity plus the flight model's wind), else kmh, the ground speed
- `float PitchGainScale(float kmh)`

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

`class R3D_CockpitControlsAnimComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Aerodynamics/R3D_CockpitControlsAnimComponent.c:30](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_CockpitControlsAnimComponent.c#L30)

Feeds the aircraft's control signals (surface deflections) into the anim graph variables of the characters sitting in the listed compartments, so their hand and foot IK follows the yokes and rudder pedals that the vehicle graph animates from the same signals. The variables are R3D_ ones in player_main.agr, because the engine overwrites the helicopter cyclic variables for whoever sits in the driver (pilot) seat. Visual only: runs on every machine from the replicated signals and does nothing on a dedicated server.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aVariables` | `array<ref R3D_CockpitControlVariable>` |  | Character variables and the signals that drive them |
| `m_aCompartments` | `array<string>` |  | CompartmentUniqueName of the seats whose occupants hold the controls, e.g. Pilot, Copilot |

## R3D_ExhaustHeatEntry

`class R3D_ExhaustHeatEntry` · [scripts/Game/Aerodynamics/R3D_ExhaustHeatComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_ExhaustHeatComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iEngineIndex` | `int` | 1 | Engine index (ADM_EngineComponent m_EngIndex) whose thrust drives this plume |
| `m_Nozzle` | `PointInfo` |  | Nozzle exit: origin at the centre of the exit, +Z pointing downstream (aft) |
| `m_fRadius` | `float` | 0.35 | Nozzle exit radius in m: the plume starts this wide |
| `m_Plume` | `ResourceName` |  | Plume prefab (R3D_HeatHazeComponent); empty = the component's default |
| `m_fLengthMul` | `float` | 0 | Extra length multiplier for this engine (0 = 1) |

## R3D_ExhaustHeatComponent

`class R3D_ExhaustHeatComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Aerodynamics/R3D_ExhaustHeatComponent.c:36](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_ExhaustHeatComponent.c#L36)

Exhaust heat haze (Arma Reforger): a nearly invisible refractive plume behind each engine nozzle, client-side only. For every entry it spawns a local R3D_HeatPlume entity, attaches it to the aircraft at the nozzle, and every frame stretches it with the engine's thrust (length idle..full, the far end widening a little) and passes the thrust on as the shimmer strength (scroll speed, refraction). Hidden with the engine off, beyond m_fMaxDistance from the camera, and on dedicated servers. Built on R3D_AircraftFrameComponent so passengers and remote clients see it too.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aPlumes` | `array<ref R3D_ExhaustHeatEntry>` |  | One entry per engine nozzle |
| `m_DefaultPlume` | `ResourceName` | {912E832D0822BF28}Prefabs/Effects/R3D_ExhaustHeat/R3D_HeatPlume.et | Default plume prefab |
| `m_fLengthIdle` | `float` | 6 | Plume length at idle, in nozzle diameters |
| `m_fLengthFull` | `float` | 16 | Plume length at full thrust, in nozzle diameters |
| `m_fWidthIdle` | `float` | 1 | Width multiplier at idle (1 = starts exactly at the nozzle radius) |
| `m_fWidthFull` | `float` | 1.15 | Width multiplier at full thrust |
| `m_fIdleLevel` | `float` | 0.12 | Shimmer level while the engine runs at idle (0..1) |
| `m_fResponse` | `float` | 0.8 | Seconds for the plume to follow a thrust change (spool lag) |
| `m_fStrengthScale` | `float` | 1 | Strength scale: the shimmer level times this picks the level material (big nozzles and long plumes look right lower) |
| `m_bFaceCamera` | `bool` | 1 | Turn the plume about its axis to face the camera (flat strip mesh: never seen edge-on, which renders a dark rim on a cone) |
| `m_bSpin` | `bool` | 0 | Roll the plume about its axis (static-texture materials without a scroll; ignored with m_bFaceCamera) |
| `m_fMaxDistance` | `float` | 400 | Hide the plumes farther than this from the camera (m) |

<details><summary>Script functions</summary>

- `void SetTestTarget(float level)`: Test access. SetTestTarget(-1) gives control back to the engines.
- `void SetTestHidden(bool hidden)`
- `void SetTestLook(ResourceName model, ResourceName material)`: Test access: material on every plume (model left as is when empty)
- `bool GetNozzleTransform(int i, out vector mat[4])`: Nozzle transform in the owner's model space (+Z downstream); false before setup or without a nozzle
- `int GetPlumeCount()`
- `IEntity GetPlume(int i)`
- `float GetLevel(int i)`

</details>

## R3D_PropBlurEntry

`class R3D_PropBlurEntry` · [scripts/Game/Aerodynamics/R3D_PropBlurComponent.c:2](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_PropBlurComponent.c#L2)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_iEngineIndex` | `int` | 1 | Engine index (ADM_EngineComponent m_EngIndex) that turns this propeller |
| `m_sPropSlot` | `string` |  | SlotManagerComponent slot holding the propeller blades. Its entity needs a ParametricMaterialInstanceComponent and a material with AllowUserAlphaBias (plus a noise OpacityMap and AlphaTest for a dithered dissolve). |
| `m_sBlurSlot` | `string` |  | SlotManagerComponent slot holding the blur disc. Its entity needs a ParametricMaterialInstanceComponent and a blur material with AllowUserAlphaBias. |
| `m_sStrikeModel` | `ResourceName` |  | Propeller mesh with bent blades (ground strike), shown in place of the blades once the engine has failed (ADM_EngineComponent.IsFailed) or the propeller part is destroyed (with the aircraft, its hull destruction destroys every slotted part). Same skeleton and import settings as the normal mesh. |

## R3D_PropBlurComponent

`class R3D_PropBlurComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Aerodynamics/R3D_PropBlurComponent.c:38](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_PropBlurComponent.c#L38)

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

## R3D_StoreWeightComponent

`class R3D_StoreWeightComponent` : `ScriptComponent` · [scripts/Game/Aerodynamics/R3D_StoreWeightComponent.c:10](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_StoreWeightComponent.c#L10)

Weight of a hardpoint item whose entity has no physics mass of its own (rack, rocket pod, gun). R3D_AircraftMassComponent adds it to the aircraft's payload when it counts stores (m_bCountStores). Bombs and rockets on the rack or in the pod weigh their own physics mass and are not part of this. The round count is replicated by the weapon itself, so every machine works out the same weight.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fEmptyKg` | `float` | 0 | Weight of the item without ammunition, kg |
| `m_fKgPerRound` | `float` | 0 | Weight of one round of its gun, kg. Leave at 0 on bomb racks and rocket pods: their rounds weigh themselves |

<details><summary>Script functions</summary>

- `float GetWeight()`: Weight now, kg

</details>

## R3D_TouchdownEffectsComponent

`class R3D_TouchdownEffectsComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Aerodynamics/R3D_TouchdownEffectsComponent.c:15](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Aerodynamics/R3D_TouchdownEffectsComponent.c#L15)

Landing touchdown effects for wheeled aircraft. A wheel coming down from the air at speed touches the runway standing still and is spun up by the tyre's grip in a fraction of a second: the tyre slides, smokes and screeches. How much follows how hard the tyre comes down: a smooth landing leaves a small puff and no sound, a hard one a thick cloud and a loud screech. The machine simulating the aircraft (its wheel contacts are real there) sees each wheel touch down and sends the contact point and how hard it hit to everyone (unreliable RPC, at most one per wheel and landing); every machine with a screen spawns the smoke there and plays the screech from this component's own sound project (no part of the aircraft's sound setup is needed). A dedicated server only relays.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSmokeEffect` | `ResourceName` | {CB7FF9B17383E587}Particles/Vehicle/R3D_Tyre_Touchdown_Smoke.ptc | Smoke at the tyre's contact point |
| `m_fSoftSmoke` | `float` | 0.35 | Smoke of the smoothest touchdown, as a share of the hardest one's (particle count and size) |
| `m_sScreechSound` | `ResourceName` | {5E7D0C0A1E7A0001}Sounds/Vehicles/_SharedData/Wheels/R3D_Tyre_Touchdown.acp | Sound project with the screech events (light, medium, hard); empty for none |
| `m_sScreechLight` | `string` | SOUND_R3D_TOUCHDOWN_LIGHT | Screech event for a firm touchdown (level up to 1/3) |
| `m_sScreechMedium` | `string` | SOUND_R3D_TOUCHDOWN_MEDIUM | Screech event for a hard touchdown (level up to 2/3) |
| `m_sScreechHard` | `string` | SOUND_R3D_TOUCHDOWN_HARD | Screech event for the hardest touchdowns |
| `m_fScreechShort` | `float` | 0.3 | How long the screech of the lightest audible touchdown lasts, seconds (it fades out after) |
| `m_fScreechLong` | `float` | 0.8 | How long the screech of the hardest touchdown lasts, seconds |
| `m_fMinSpeed` | `float` | 90 | No effect below this ground speed, km/h |
| `m_fMaxSpinShare` | `float` | 0.5 | Effect only while the wheel turns slower than this share of its rolling speed (it still has to spin up) |
| `m_fMinAirTime` | `float` | 1 | The wheel must have been off the ground this long first (no effect for bumps), seconds |
| `m_fSoftScreech` | `float` | 0.1 | Screech level of the gentlest touchdown (0..1): every touchdown that puffs smoke screeches, a smooth one softly and briefly |
| `m_fLoudSink` | `float` | 3 | Tyre sink rate at contact for the loudest screech and the most smoke, m/s |

<details><summary>Script functions</summary>

- `float GetLastSmoke()`: Smoke (0..1) of the last touchdown shown here; -1 before any (tests)
- `float GetLastScreech()`: Screech level (0..1, lowest for a smooth touchdown) of the last touchdown shown here; -1 before any (tests)
- `int GetScreechCount()`: Screeches started on this machine (tests)
- `int GetTouchdownCount()`: Wheel touchdowns seen on this (simulating) machine (tests)

</details>

## R3D_WiperModeAction

`class R3D_WiperModeAction` : `ScriptedUserAction` · [scripts/Game/Cockpit/R3D_WiperModeAction.c:4](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_WiperModeAction.c#L4)

Cockpit wiper switch (Arma Reforger, R3D): steps the replicated signal m_sSignal ("WiperMode") Off (0) -> Slow (1) -> Fast (2) -> Off. The server sets it through the airplane controller; R3D_WindshieldRainComponent runs the wipers from it on every machine and parks them when switched off.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSignal` | `string` | WiperMode | Signal the switch sets: the same name as m_sModeSignal on R3D_WindshieldRainComponent |
| `m_iMaxMode` | `int` | 2 | Highest mode: 1 = on/off only, 2 = slow and fast |
| `m_bCrewOnly` | `bool` | 1 | Only someone in a pilot seat of this aircraft can use it |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `int GetMode(SignalsManagerComponent signals, string signal)`: Current mode 0..2 (0 until the switch has been used)
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBePerformedScript(IEntity user)`

</details>

## R3D_TakeoffWeightLimit

`class R3D_TakeoffWeightLimit` · [scripts/Game/Cockpit/UI/R3D_WeightCounterComponent.c:4](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/UI/R3D_WeightCounterComponent.c#L4)

A takeoff weight limit for this aircraft on one runway of one airfield (R3D_AirfieldData.m_sName, runway name; an empty runway is any runway there)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sAirfield` | `string` |  | Airfield name, as in its airfield config (e.g. Arland, Everon) |
| `m_sRunway` | `string` |  | Runway name (e.g. 07); empty: every runway of that airfield |
| `m_fMaxKg` | `float` | 0 | Heaviest takeoff weight from that runway, kg |

## R3D_WeightCounterComponent

`class R3D_WeightCounterComponent` : `ScriptComponent` · [scripts/Game/Cockpit/UI/R3D_WeightCounterComponent.c:23](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/UI/R3D_WeightCounterComponent.c#L23)

Arma Reforger aircraft HUD panel for the pilot: the aircraft's weight now and, at an airfield with a limit set here, the heaviest weight it can take off with there. Shown to the local pilot on the ground (and in the air when m_bShowInAir), red when the weight is over the limit.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sLayout` | `ResourceName` | {8B47CE429C2F8E16}UI/layouts/HUD/R3D_WeightCounter.layout | Panel layout (RichText widgets Labels and Values) |
| `m_aLimits` | `array<ref R3D_TakeoffWeightLimit>` |  | Takeoff weight limits per airfield and runway (this aircraft's) |
| `m_fDefaultMaxKg` | `float` | 0 | Limit where no airfield limit applies (e.g. the aircraft's maximum), kg; 0 none |
| `m_fAirfieldRange` | `float` | 3000 | Within this distance of an airfield's runway its limits apply, metres |
| `m_bShowInAir` | `bool` | 0 | Also shown in flight |

<details><summary>Script functions</summary>

- `float GetWeight()`: The weight now, kg: the mass component's count where there is one, else the physics mass
- `float GetLimit(out string where)`: The limit that applies where the aircraft is, kg (0: none); where = "Arland 07", "Everon", or ""
- `string FormatTons(float kg)`
- `bool IsShown()`: The panel is on screen

</details>

## R3D_HeatHazeComponent

`class R3D_HeatHazeComponent` : `ScriptComponent` · [scripts/Game/Effects/R3D_HeatHazeComponent.c:12](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Effects/R3D_HeatHazeComponent.c#L12)

Heat-haze (exhaust shimmer) plume entity, client-side only (Arma Reforger). The material (MatPBRBasicGlass, nearly zero alpha, refraction from a tileable normal map) reads m_fScrollV and m_fScrollU through its TCModShift Refs ("R3D_HeatHazeComponent.m_fScrollV"): that scroll is what makes the shimmer run downstream. RefractionIntensity cannot be bound to script (a Refs entry for it had no effect in game), so the strength steps between m_aLevelMaterials (weak .. strong). R3D_ExhaustHeatComponent on the aircraft spawns these, places, stretches and turns them to the camera every frame and sets SetStrength from the engine's thrust.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_Model` | `ResourceName` |  | Plume mesh (1 m long along +Z, nozzle end at the origin, radius 0.5 there) |
| `m_Material` | `ResourceName` |  | Refractive material put on every material slot of the mesh (used when no level materials are set) |
| `m_aLevelMaterials` | `array<ResourceName>` |  | Materials from weak to strong refraction, chosen by strength (equal bands) |
| `m_fScrollSpeed` | `float` | 1.5 | Texture scroll downstream, texture lengths per second at full strength |
| `m_fScrollIdle` | `float` | 0.35 | Share of the scroll speed kept at zero strength (idle) |
| `m_fDriftSpeed` | `float` | 0 | Slow sideways drift of the texture, per second |

<details><summary>Script functions</summary>

- `void ApplyLook(IEntity owner, ResourceName model, ResourceName material)`: Mesh + material (remapped onto every slot of the mesh)
- `void SetStrength(float s)`: 0 = idle, 1 = full power. Steps the material between the level materials (small hysteresis, so it does not flicker on a band edge).
- `float GetStrength()`
- `int GetLevel()`
- `float GetSpin()`: Accumulated roll angle (deg) for owners that roll a cone about its axis (static-texture variant)

</details>

## R3D_EjectorInterfaceMk82

`class R3D_EjectorInterfaceMk82` : `BaseEjectorInterface` · [scripts/Game/generated/Weapon/R3DEjectorInterfaces.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3DEjectorInterfaces.c#L5)

## R3D_EjectorInterfaceFAB250M62

`class R3D_EjectorInterfaceFAB250M62` : `BaseEjectorInterface` · [scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c:8](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c#L8)

## R3D_EjectorInterfaceFAB500M62

`class R3D_EjectorInterfaceFAB500M62` : `BaseEjectorInterface` · [scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c:16](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c#L16)

## R3D_EjectorInterfaceS8KOM

`class R3D_EjectorInterfaceS8KOM` : `BaseEjectorInterface` · [scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c:24](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c#L24)

## R3D_EjectorInterfaceKh25ML

`class R3D_EjectorInterfaceKh25ML` : `BaseEjectorInterface` · [scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c:32](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c#L32)

## R3D_EjectorInterfaceAGM65

`class R3D_EjectorInterfaceAGM65` : `BaseEjectorInterface` · [scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c:40](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/generated/Weapon/R3D_RuStoreEjectorInterfaces.c#L40)

## R3D_EjectedSeat

`class R3D_EjectedSeat` · [scripts/Game/Parachutes/R3D_EjectedSeat.c:3](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_EjectedSeat.c#L3)

The seat model of an ejection (Arma Reforger), on every machine that draws: it goes up with the packed parachute, under its occupant, and falls away when the parachute opens. Picture only: no physics, nothing replicated.

<details><summary>Script functions</summary>

- `void Show(notnull IEntity parachute, ResourceName model, vector offset, vector angles)`: model: a .xob, or a prefab with Hierarchy and without RplComponent and RigidBody. offset and angles: against the parachute.

</details>

## R3D_EjectionSeatComponent

`class R3D_EjectionSeatComponent` : `ScriptGameComponent` · [scripts/Game/Parachutes/R3D_EjectionSeatComponent.c:12](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_EjectionSeatComponent.c#L12)

Ejection seats. Goes on the aircraft prefab; everything that flies afterwards is ZEL_ParachuteComponent: 1. the pilot holds the eject key (R3D_AirplaneEject) or uses R3D_EjectAction; the server is asked 2. the cockpit canopy goes (m_sCanopyBones shrink away on every machine) 3. m_fCanopyDelay later each occupied ejection seat leaves in turn, m_fSeatInterval apart: the occupant goes straight from the seat into a packed parachute, which is launched along the aircraft's up axis 4. the parachute opens after m_fOpenDelay, once it is slow enough (or the ground is near), and lands like any other The parachute is the occupant's faction's (R3D_ParachuteCatalog). A seat works once; it cannot be boarded afterwards. Only the server ejects anyone. Other scripts (a mission, an AI crew) call EjectAll() or EjectSeat() there.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSeats` | `string` |  | *Seats.* Ejection seats (CompartmentUniqueName, or the slot's name), separated by spaces, in the order they leave; empty: every pilot seat |
| `m_vStartOffset` | `vector` | 0 0 0 | *Seats.* Where the parachute starts against its occupant, in the aircraft's frame |
| `m_fSeatInterval` | `float` | 0.5 | *Seats.* Seconds between two seats leaving |
| `m_bOnGround` | `bool` | 1 | *Seats.* Ejecting also works while the aircraft is on the ground |
| `m_sCanopyBones` | `string` |  | *Cockpit canopy.* Bones of the cockpit canopy, separated by spaces: gone once someone has ejected (empty: the canopy stays) |
| `m_fCanopyDelay` | `float` | 0.3 | *Cockpit canopy.* Seconds from the canopy going to the first seat leaving |
| `m_sCanopyEffect` | `ResourceName` |  | *Cockpit canopy.* Particles once where the canopy was, as it goes |
| `m_vCanopyEffectOffset` | `vector` | 0 0 0 | *Cockpit canopy.* Where those particles start, in the aircraft's frame |
| `m_sSeatModel` | `ResourceName` |  | *Seat model.* The aircraft's own ejection seat: it goes up under the occupant and falls away when the parachute opens. A model, or a prefab with Hierarchy and without RplComponent and RigidBody (empty: no seat is shown) |
| `m_vSeatModelOffset` | `vector` | 0 0 0 | *Seat model.* Where the seat model sits against the origin (feet) of the occupant under the packed parachute: right, up, forward |
| `m_vSeatModelAngles` | `vector` | 0 0 0 | *Seat model.* How the seat model is turned against the aircraft (yaw pitch roll, degrees) |
| `m_sSeatBones` | `string` |  | *Seat model.* Bones of the seats in the cockpit, separated by spaces, in the order the seats leave: each is gone once its seat has left (empty: they stay) |
| `m_fLaunchAcceleration` | `float` | 110 | *Launch.* Acceleration of the launch along the aircraft's up axis, m/s2 |
| `m_fLaunchTime` | `float` | 0.4 | *Launch.* Seconds the launch lasts (110 m/s2 for 0.4 s: about 60 m up from standing still) |
| `m_sLaunchEffect` | `ResourceName` | {0F364F4CD1D72350}Particles/Weapon/Trail_PG7VL.ptc | *Launch.* Particles trailing from the seat during the launch |
| `m_sBlastEffect` | `ResourceName` | {3D36027A37FD85EC}Particles/Weapon/Muzzle_Rocket_Pod_UB1657_Back.ptc | *Launch.* Particles once at the seat as it leaves |
| `m_vLaunchEffectOffset` | `vector` | 0 0 0 | *Launch.* Where both launch particles start, against the occupant (right, up, forward): the bottom of the seat |
| `m_sLaunchSound` | `ResourceName` | {4623A5BCFEA997F1}Sounds/Weapons/AircraftWeapons/RocketPods/Weapons_RocketPods_Generic_Shot.acp | *Launch.* Audio project with the launch sound |
| `m_sLaunchSoundEvent` | `string` | SOUND_SHOT | *Launch.* Sound event of the launch in that audio project |
| `m_sParachute` | `ResourceName` | {9B197C3BB5E6B3D9}Prefabs/ZEL_Parachutes/ZEL_Parachute_Personnel.et | *Parachute.* Parachute for an occupant whose faction has no entry in R3D_ParachuteCatalog |
| `m_fOpenDelay` | `float` | 1.2 | *Parachute.* Shortest time from launch to the parachute opening, s |
| `m_fOpenMaxSpeed` | `float` | 100 | *Parachute.* The parachute waits until the airspeed is below this, m/s |
| `m_fOpenAnywayBelow` | `float` | 150 | *Parachute.* ... but opens at any speed when coming down below this height above ground, m |
| `m_fOpenTime` | `float` | 1.5 | *Parachute.* Seconds the parachute takes to fill |
| `m_fSeatDragArea` | `float` | 0.7 | *Parachute.* Drag area of seat and occupant before the parachute opens, m2 |
| `m_fHoldTime` | `float` | 1 | *Controls.* Seconds the eject key is held |

<details><summary>Script functions</summary>

- `R3D_EjectionSeatComponent Find(IEntity aircraft)`
- `void GetSeats(notnull array<BaseCompartmentSlot> seats)`: The ejection seats, in the order they leave (the same on every machine)
- `int SeatOf(IEntity character)`: Index in GetSeats of the seat this character sits in, -1 when it is not an ejection seat of this aircraft
- `bool IsSeatUsed(int seat)`
- `bool IsEjecting()`: Someone has ejected, or is about to
- `string WhyNoEject(IEntity character)`: Why this character cannot eject now ("" when they can)
- `void RequestEject()`: The aircraft's simulating machine or the server: the pilot ejects, and everyone else in an ejection seat with them
- `int EjectAll()`: Server: every occupied ejection seat leaves, in order. Occupants who are unconscious go too, the dead stay. Returns how many will leave.
- `bool EjectSeat(int seat)`: Server: one seat leaves (its index in GetSeats), after any that are already on their way out

</details>

## R3D_EjectAction

`class R3D_EjectAction` : `ScriptedUserAction` · [scripts/Game/Parachutes/R3D_EjectionSeatComponent.c:591](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/R3D_EjectionSeatComponent.c#L591)

"Eject" in the cockpit (an ejection handle): everyone in an ejection seat leaves. For any occupant of one, so also for crew who are not flying. Set a Duration of about 1 s on it in the prefab, against pressing it by mistake.

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool CanBeShownScript(IEntity user)`
- `bool CanBePerformedScript(IEntity user)`
- `bool GetActionNameScript(out string outName)`
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`

</details>

## R3D_CanopyLaunch

`class R3D_CanopyLaunch` · [scripts/Game/Parachutes/ZEL_ParachuteComponent.c:23](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Parachutes/ZEL_ParachuteComponent.c#L23)

How a jumper is launched out of an aircraft instead of stepping out of it (an ejection seat, see R3D_EjectionSeatComponent). Given to ZEL_ParachuteComponent.DeployAt; it starts once the jumper is aboard.

## R3D_RainLayerComponent

`class R3D_RainLayerComponent` : `ScriptComponent` · [scripts/Game/Rain/R3D_RainLayerComponent.c:10](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Rain/R3D_RainLayerComponent.c#L10)

Sits on each local rain overlay entity spawned by R3D_WindshieldRainComponent. The R3D rain materials (Assets/Rain/*.emat) read these fields every frame through their Refs blocks: AlphaMul, and the TCModShift U/V that slides the drop textures (flow-back). Drop density is the entity's ParametricMaterialInstanceComponent alpha test bias. Holds no logic: the aircraft component writes the fields.

## R3D_RainSurface

`class R3D_RainSurface` · [scripts/Game/Rain/R3D_WindshieldRainComponent.c:21](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Rain/R3D_WindshieldRainComponent.c#L21)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sMesh` | `ResourceName` |  | Overlay mesh (.xob), modelled in the space of the aircraft (or of m_sBone) |
| `m_sMaterial` | `ResourceName` |  | Optional material to use instead of the mesh's (e.g. a streak material on the same mesh) |
| `m_sMaterialSlot` | `string` | R3D_RainDrops | Material name in the mesh that m_sMaterial replaces |
| `m_sBone` | `string` |  | Bone the overlay moves with (e.g. a canopy bone); empty = the aircraft itself. The mesh is modelled relative to the bone's rest position. |
| `m_eLayer` | `R3D_ERainLayer` | 0 | Layer type |
| `m_iWiper` | `int` | -1 | Index in m_aWipers of the wiper that sweeps this strip; -1 = glass no blade reaches |
| `m_fStrokeFrom` | `float` | 0 | Start of the strip along the wiper's stroke (0 = park, 1 = end of stroke) |
| `m_fStrokeTo` | `float` | 1 | End of the strip along the wiper's stroke |
| `m_fFlowScale` | `float` | 1 | Streak layers: texture shift along V per metre of airflow (texture tiles per metre); negative runs the other way |
| `m_fOpacity` | `float` | 1 | Opacity of this layer at full effect |
| `m_fCoverage` | `float` | 1 | Share of the texture's drops shown when fully wet (lower = lighter rain) |
| `m_fCycle` | `float` | 0 | Drop life cycle (s): drops land one by one, then fade, then a new set lands elsewhere. Pair two layers with phases 0 and 0.5 for steady rain. 0 = drops stay until wiped or dried |
| `m_fCyclePhase` | `float` | 0 | Where in its life cycle this layer starts (0..1) |

## R3D_WindshieldWiper

`class R3D_WindshieldWiper` · [scripts/Game/Rain/R3D_WindshieldRainComponent.c:75](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Rain/R3D_WindshieldRainComponent.c#L75)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sBone` | `string` |  | Bone of the vehicle model's own wiper arm, turned in place (preferred). Empty: spawn m_sMesh instead |
| `m_sMesh` | `ResourceName` |  | Wiper arm and blade mesh (.xob), modelled around its pivot at the origin, in the park position |
| `m_vPivot` | `vector` | 0 0 0 | Pivot on the glass, aircraft space (m) |
| `m_vAxis` | `vector` | 0 1 0 | Rotation axis, aircraft space: the glass normal at the pivot |
| `m_vParkDir` | `vector` | 1 0 0 | Blade direction when parked, aircraft space; the stroke turns it toward m_vSweepToward |
| `m_vBoneArmDir` | `vector` | 0 0 0 | Bone mode: direction the model's own arm points in its rest pose, aircraft space (pivot to tip). The arm is turned from there to m_vParkDir first. Zero: the rest pose is the park pose |
| `m_vSweepToward` | `vector` | 0 1 0 | A direction the stroke turns toward (e.g. up the glass); sets which way it turns |
| `m_fSweep` | `float` | 98 | Stroke angle (deg) |
| `m_fPhaseOffset` | `float` | 0 | Delay at the start of each cycle, as a share of the cycle (the blade rests in park a moment) |

## R3D_WindshieldRainComponent

`class R3D_WindshieldRainComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Rain/R3D_WindshieldRainComponent.c:124](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Rain/R3D_WindshieldRainComponent.c#L124)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sLayerPrefab` | `ResourceName` | {4A6F2B7C9D1E3F50}Prefabs/Rain/R3D_RainLayer.et | Local entity for each overlay and wiper (mesh set at run time; needs ParametricMaterialInstanceComponent and R3D_RainLayerComponent) |
| `m_aSurfaces` | `array<ref R3D_RainSurface>` |  | Overlay meshes on the glass |
| `m_aWipers` | `array<ref R3D_WindshieldWiper>` |  | Windshield wipers (none on aircraft without them) |
| `m_fSlowCycle` | `float` | 1.9 | Wiper cycle (park, stroke, back to park) on Slow (s) |
| `m_fFastCycle` | `float` | 1.05 | Wiper cycle on Fast (s) |
| `m_fWetRate` | `float` | 0.06 | How fast dry glass gets wet in full rain (wetness per second) |
| `m_fDryRate` | `float` | 0.012 | How fast wet glass dries when it stops raining (per second) |
| `m_fBlowOff` | `float` | 0.06 | Extra drying of sitting beads per m/s of airspeed (they blow away) |
| `m_fFlowStart` | `float` | 12 | Airspeed (m/s) where drops start to run aft |
| `m_fFlowFull` | `float` | 24 | Airspeed (m/s) where beads have all turned into streaks |
| `m_fFlowSpeedFactor` | `float` | 0.35 | How fast streaks run aft compared with the airspeed (drops lag the air) |
| `m_fFlowMax` | `float` | 1.5 | Cap on how fast streaks run (m/s on the glass); much faster aliases on the repeating texture |
| `m_fRunoffSpeed` | `float` | 0.1 | How fast runoff drops run down the glass (m/s) |
| `m_fLightRainDrops` | `float` | 0.15 | Share of the drops shown in the lightest rain (sprinkle); heavy rain shows them all |
| `m_fShiftSign` | `float` | 1 | Sign of the UV shift that moves the drop textures along +V (texture rows downward); +1 measured in the game test |
| `m_fWipeResidue` | `float` | 0.03 | Wetness left right behind the blade (a thin film) |
| `m_sModeSignal` | `string` | WiperMode | Signal with the wiper switch position (0 off, 1 slow, 2 fast) |
| `m_fDrawDistance` | `float` | 80 | Camera distance beyond which the overlays are hidden and not updated (m) |

<details><summary>Script functions</summary>

- `vector RotateAbout(vector v, vector axis, float deg)`: v turned by deg degrees about the unit axis (Rodrigues)
- `vector R3D_GetWiperBoneTurnAxis(int i)`: Test and debug hooks Angle (deg) the wiper's bone is turned from rest, read back from the animated pose; -1 without a bone Axis (model space) of the wiper bone's turn from rest, read back from the animated pose
- `float R3D_GetWiperBoneAngle(int i)`
- `void R3D_SetForcedRain(float rain)`
- `void R3D_SetForcedSpeed(float speed)`
- `void R3D_SetWetAll(float wet)`
- `string R3D_Describe()`
- `string R3D_DescribeSurfaces()`
- `array<ref R3D_RainSurface> R3D_GetSurfaces()`
- `array<ref R3D_WindshieldWiper> R3D_GetWipers()`

</details>

## R3D_AircraftPresentationSystem

`class R3D_AircraftPresentationSystem` : `GameSystem` · [scripts/Game/Systems/R3D_AircraftPresentationSystem.c:6](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Systems/R3D_AircraftPresentationSystem.c#L6)

Puts what players see of an aircraft in the right order in each frame, on machines that do not simulate it: physics -> the aircraft placed where it is drawn (AfterPhysics) -> cameras (their EOnPostFrame) -> HUDs (PostFrame). Placed in its own EOnFrame, a received aircraft was moved before the camera, which still had last frame's place: seen from the cockpit everything was a frame (more than a metre at 300 km/h) off, so the HUD found no eye point near the camera and drew nothing, and a camera following close outside saw it jitter.

<details><summary>Script functions</summary>

- `void InitInfo(WorldSystemInfo outInfo)`
- `R3D_AircraftPresentationSystem Get(BaseWorld world)`
- `void RegisterMovement(R3D_NwkPlaneMovementComponent c)`: removal only clears the slot (it may happen during an update); cleared slots are dropped after each update
- `void UnregisterMovement(R3D_NwkPlaneMovementComponent c)`
- `void RegisterHUD(R3D_HUDComponent c)`
- `void UnregisterHUD(R3D_HUDComponent c)`
- `void OnUpdatePoint(WorldUpdatePointArgs args)`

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
