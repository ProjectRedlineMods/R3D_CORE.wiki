# Tutorial: Cargo Bay, Ramp and Seats

Everything for an aircraft with a hold: a ramp with named positions, loading vehicles and pallets, folding seats, standing up and walking around in flight, and light and sound coming in through the open ramp. The C-130 is the example.

Every setting: [[Reference: Vehicle Parts and Actions|Reference-Vehicle-Parts-and-Actions]] and [[Reference: Paratroops and Cargo|Reference-Paratroops-and-Cargo]].

## Walking around inside

Soldiers can stand, walk and ride in the hold of a moving aircraft without sliding out. Core turns it on for every vehicle built on vanilla `Wheeled_Base` whose floor colliders use these names:

| Collider | Use |
| --- | --- |
| `UBX_Vehicle_Hull_Floor` | the cargo floor |
| `UBX_Ramp_Main`, `UCX_Ramp_Main`, `UCX_Ramp_Rear`, `UCX_RampPart`, `UCX_IT_Ramp` | ramp parts |
| `UCX_Ramp_Level`, `UCX_Ramp_Closed`, `UCX_RampRear_Closed` | the ramp in its level and closed positions |

Nothing to add to your prefab, and **don't override `Character_Base`** to do it yourself: overrides from several aircraft mods would switch each other off. The limits (how hard the aircraft may accelerate or tilt before someone is thrown) are Core's `Configs/CharacterLinking/R3D_AircraftCargo.conf`.

Tips for a walkable bay:

- Keep the floor and ramp colliders thin and flat. A thick, blunt convex ramp stops soldiers at its toe: a thin box (about 8 cm) running a little past the ramp end works. Give it one of the names above (the C-130's is the box `UBX_Ramp_Main`); other names don't get Core's aircraft limits, and soldiers on them can slide out of a moving aircraft.
- Moving parts (ramp, doors) need their colliders **bone-parented**, and the anim nodes that move them tagged `TagItemUpdateColliders`, so the collider moves with the part. A closed door at head height blocks people even when you can't see it.

## Standing up from a seat

`R3D_StandUpAction` puts a seated passenger on their feet in front of their seat, inside the aircraft, instead of out through a door. Add it to each cargo seat slot's `AdditionalActions` with the seat's context, next to its Get Out.

## Ramp

![The C-130J-30 with its ramp down](images/C130_ramp.png)

*The C-130J-30 with its ramp down*

`R3D_ToggleAircraftRampAction` steps a ramp (or any door driven by a signal) through named states:

| Setting | C-130 |
| --- | --- |
| `m_sSignal` | `RampMain` (the anim graph turns it into the ramp angle) |
| `m_RampName` | `Ramp` (action text "Set Ramp: Level") |
| `m_RampStates` | `Down` 0 · `Level` 15, can set in flight · `Closed` 35, can set in flight ("in flight" means moving faster than 1 m/s, so taxiing counts too) |
| `m_DefaultState` | the state it spawns in |

Each `R3D_RampState` can also set a second signal (`LinkedSignal` / `LinkedValue`): the C-130's upper cargo door (`RampRear`) opens when the ramp goes down or level, and closes with it.

List the action in every context that should work the ramp: the C-130 has it for the loadmaster inside and at the tail outside (`JumpmasterActions`, `RampOutsideL`, `RampOutsideR`). The ramp's state comes from the replicated signal, so all of them agree.

**Light and sound through the ramp:** a ramp isn't a compartment door, so vanilla's door portals don't open for it. `R3D_SignalPortalComponent` maps signals onto the model's portals: for portal `PRT_Ramp`, signal `RampMain` closed at 35 and open at 0. Your model needs the portals (BSP) for this.

## Loading cargo

The aircraft holds one load in a slot of its `SlotManagerComponent` of type **`R3D_LoadableCargoSlot`** (C-130: `MainCargo`, offset 0 1.23 0, `DisablePhysicsInteraction 1`).

Add **`R3D_AircraftCargoComponent`** to the aircraft too (no settings). Putting an entity in a slot only happens on the machine that does it, so the server loads and releases through this component and it passes the load to every machine, players who join later included. Without it the load action is off (an error in the log says so). In your own code, read the load with `R3D_AircraftCargoComponent.Find(aircraft).GetCargo()` and change it on the server only, with `SetCargo` and `ReleaseCargo`, never with the slot's `AttachEntity` / `DetachEntity`.

`R3D_LoadAircraftCargoAction` loads the nearest vehicle, or anything with an `R3D_LoadableCargoComponent` (such as Core's 463L pallet), found within `MaxLoadDist` of `LoadingPos` (C-130: 0 0.5 −14, behind the ramp). Loading needs the ramp **down** on the ground; unloading needs it open (down or level). C-130 settings: `RampBoneName v_ramp_main`, `RampOpenAngle -16`, `RampDownAngle -5`, `Duration 5`, in the `JumpmasterActions` context.

The action tells where the ramp is from the ramp bone, which follows the animation. Set the two angles to your ramp's bone angle (the second value of `Math3D.MatrixToAngles` of the bone matrix): `RampDownAngle` where it counts as down on the ground, for loading, and `RampOpenAngle` where it counts as open, for unloading. The C-130's bone reads −35° closed, −15° level and 0° fully down. With no `RampBoneName` the action works whatever the ramp does.

Make your own loadable object (a crate, a pallet): give it physics (a rigid body with a mass) and add `R3D_LoadableCargoComponent` with a display name. Loaded cargo counts toward the aircraft's weight with `R3D_AircraftMassComponent`, and can be airdropped ([[Tutorial: Paratroops and Airdrop|Tutorial-Paratroops-and-Airdrop]]).

## Folding seats

Side-wall seats that fold up when not in use:

![The C-130J-30's hold with the troop seats down on both sides](images/C130_bay_aft.png)

*The C-130J-30's hold with the troop seats down on both sides*

1. Put the seats' compartments on a seat part, and add `R3D_FoldingSeatComponent` to it with a signal (one per part; C-130: `CargoSeatsDown09`) and the lowered seats' mesh.
2. Add an `R3D_FoldSeatAction` with the same signal, in the seats' contexts, to lower and raise them by hand.

Getting into a seat lowers its part automatically, and the seats stay down after the passenger leaves. They can't be raised while someone sits in them. The signal is replicated, so everyone sees the same mesh.

Passenger pose: inject a passenger animation into the seat part's `VehicleAnimationComponent` (the C-130 uses vanilla's M923A1 truck bench), or passengers lean back like pilots.
