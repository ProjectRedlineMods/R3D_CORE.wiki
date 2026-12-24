# Tutorial: Paratroops and Airdrop

![Paratroopers leaving a C-130J-30 over the ramp](images/Paratroops_jump.png)

*Paratroopers leaving a C-130J-30 over the ramp*

`R3D_ParatroopDropComponent` lets passengers parachute out of an aircraft, and lets the loadmaster airdrop the loaded cargo over the ramp. The C-130 is the example: two paratroop doors and the ramp.

How it plays:

- Passengers sit in cargo seats. Crew seats (loadmasters, the cockpit jump seat) never jump.
- The loadmaster opens the doors or the ramp and works the **jump light**: RED is stand by, GREEN is jump, OFF.
- **Jump mode** (set by the loadmaster):
  - **LOADMASTER**: green sends the whole stick out, one after another through each open exit;
  - **FREE**: on green, each passenger jumps when they choose, with the Jump action at their seat.
- Each jumper leaves their seat straight into a packed canopy just outside the exit; the static line opens it after `m_fStaticLineDelay`.
- Nobody jumps with no open exit, below `m_fMinHeight` or above `m_fMaxSpeed`; the actions say why.
- With the ramp open in flight, the loadmaster can **airdrop the cargo** (a vehicle or a pallet in the cargo slot) under one cargo canopy whose size grows with the load: its drag area is scaled by the mass over `m_fMassPerCanopy` kilograms.
- Wind is heard at each open exit in flight.

Everything is decided on the server; the actions ask it. It works in single player and multiplayer.

The parachutes themselves are Zelik's, merged into Core with his `ZEL_` prefix kept as credit: `ZEL_ParachuteComponent` and the `ZEL_Parachute_Personnel` and `ZEL_Parachute_Cargo` prefabs.

Every setting: [[Reference: Paratroops and Cargo|Reference-Paratroops-and-Cargo]].

## 1. Exits

Add `R3D_ParatroopDropComponent` to the aircraft and list its exits (`m_aExits`) in the order they are used. For each `R3D_ParachuteExit`:

| Setting | Door example | Ramp example |
| --- | --- | --- |
| `m_sName` | `Door L` | `Ramp` |
| `m_vOffset` | just outside the door, clear of the hull (aircraft frame) | just past the ramp |
| `m_fYaw` | 90 or −90: the jumper faces outboard | 180 |
| `m_iDoorIndex` | the compartment door that must be open | −1 |
| `m_sSignal`, `m_fSignalMin`, `m_fSignalMax` | | `RampMain`, 0, 20: open while the ramp signal is in range |
| `m_bPersonnel` / `m_bCargo` | yes / no | yes or no / yes |
| `m_vCargoOffset` | | where cargo leaves, past the ramp lip below the tail |
| `m_vWindSound` | where the wind is heard | |

An exit counts as open when its door is open (door index) and its signal is in range (signal); set one or both.

## 2. Seats

- Passengers use your normal cargo seats.
- Put the crew seats' `CompartmentUniqueName`s in `m_sCrewSeats` (C-130: `JumpSeat JumpmasterL JumpmasterR`).
- Add an `R3D_ParachuteJumpAction` with the passenger seats' contexts (`cargo01_l`, `cargo01_r`, …). It only shows in FREE mode.

## 3. Jump lights

- `m_RedLamp` and `m_GreenLamp`: LightEntity prefabs for the lamps.
- `m_aJumpLights`: one `R3D_JumpLightFixture` per light, with its red and green lamp positions (aircraft frame). The C-130 has one by each door, green above red.
- `m_bNeedsGreenLight`: passengers may only jump on green.

| Red: wait | Green: jump |
| --- | --- |
| ![Red jump light by the door](images/Jump_light_red.png) | ![Green jump light by the door](images/Jump_light_green.png) |

## 4. Loadmaster actions

Give the loadmaster's seats an action context (C-130: `JumpmasterActions`) and add:

- three `R3D_JumpLightAction`s, `m_eSetTo` OFF, RED and GREEN (each shows only when it would change the light);
- two `R3D_JumpModeAction`s, LOADMASTER and FREE;
- an `R3D_AirdropCargoAction`;
- your ramp action (`R3D_ToggleAircraftRampAction`), if the loadmaster works the ramp.

## 5. Wind sound

`m_sWindEvent`: a looping sound event in the aircraft's sound component (the C-130 uses vanilla's door wind loop), heard at each open exit above `m_fWindMinSpeed`.

## 6. Cargo for airdrop

Airdrop takes whatever is in the aircraft's cargo slot (`R3D_LoadableCargoSlot`), loaded with `R3D_LoadAircraftCargoAction`: any vehicle, or anything with an `R3D_LoadableCargoComponent` (Core's 463L pallet, `Prefabs/ZEL_Parachutes/ZEL_463L_Pallet.et`). See [[Tutorial: Cargo Bay, Ramp and Seats|Tutorial-Cargo-Bay-Ramp-and-Seats]].

![A vehicle dropped from the C-130J-30 under its cargo parachute](images/Vehicle_airdrop.png)

*A vehicle dropped from the C-130J-30 under its cargo parachute*

## Scripting a drop

On the server:

```c
R3D_ParatroopDropComponent drop = R3D_ParatroopDropComponent.Cast(aircraft.FindComponent(R3D_ParatroopDropComponent));
if (drop.WhyNoJump() == "")              // an exit is open, high and slow enough
    drop.SetJumpLight(R3D_EJumpLight.GREEN); // LOADMASTER mode: the whole stick goes
if (drop.WhyNoAirdrop() == "")
    drop.DropCargo();
```

`Jump(character)` sends one passenger, `JumpAll()` the whole stick, `SetJumpMode()` picks the mode, and `CountPassengers()` / `LoadedCargo()` tell you what is aboard.

## Tips

- Release point: the stick drifts with the wind. Fly into the wind or allow for it, or the stick lands short or in the sea.
- A round canopy needs about 100 m to open and slow; keep `m_fMinHeight` above that.
- In multiplayer the aircraft stays streamed to every player seated in it, however far it flies, and a canopy handed to a jumper's machine is woken so it starts falling at once.
