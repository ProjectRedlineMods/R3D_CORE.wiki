# Aircraft equipment

Optional components an aircraft mod adds to its prefab in Arma Reforger (Enfusion) to get these R3D Core features. Each one does nothing until it is on the prefab. Full settings are in [[Reference: Aircraft Systems|Reference-Aircraft-Systems]].

**On this page:** [Ejection seats](#ejection-seats) · [Parachute cut-away](#parachute-cut-away) · [Windshield rain and wipers](#windshield-rain-and-wipers) · [Exhaust heat haze](#exhaust-heat-haze) · [Weight counter panel](#weight-counter-panel) · [Store weights](#store-weights) · [g limit (overstress)](#g-limit-overstress) · [Weapon rack slots in multiplayer](#weapon-rack-slots-in-multiplayer)

## Ejection seats

`R3D_EjectionSeatComponent` on the aircraft. Used by the A-10 and Su-25.

**In game:** hold **Backspace** for 1 s (`R3D_AirplaneEject`), or use the **Eject** action at the seat. The canopy goes, then each occupied ejection seat leaves in turn under the occupant's faction parachute. It works parked as well; at speed the parachute waits until the airflow has slowed the occupant. Inverted, the seat launches downwards.

| Leaving the aircraft | Under the parachute |
| --- | --- |
| ![The pilot leaves a Su-25](images/Ejection.png) | ![The pilot under the parachute](images/Ejection_chute.png) |

**Setup:**

```
R3D_EjectionSeatComponent "{...}" {
 m_sCanopyBones "v_canopy"
}
R3D_EjectAction "{...}" {
 ParentContextList { "eject_handle" }
 UIInfo UIInfo "{...}" { }
 Duration 1
}
```

| Setting | What it does |
| --- | --- |
| `m_sSeats` | Seats that eject, in order (only needed when not every pilot seat ejects) |
| `m_fCanopyDelay`, `m_fSeatInterval` | Time before the first seat leaves and between seats |
| `m_fOpenDelay`, `m_fOpenMaxSpeed`, `m_fOpenAnywayBelow` | When the parachute opens |
| `m_sSeatModel`, `m_vSeatModelOffset`, `m_vSeatModelAngles` | The aircraft's own seat model, which rides up with the occupant and falls away when the parachute opens (optional) |
| `m_sSeatBones` | Cockpit seat bones hidden once each seat has gone |
| `m_sCanopyEffect`, `m_sBlastEffect`, `m_sLaunchEffect` | Particles (none by default) |
| `m_sLaunchSound`, `m_sLaunchSoundEvent` | Launch sound (the game's rocket pod shot by default) |

More in `docs/EJECTION_SEATS.md` in the Core repository.

## Parachute cut-away

Any player under an open parachute (T-10, D-1 or the plain one) can **hold Backspace or gamepad Y for 1 s** (`R3D_ParachuteCutAway`), or use the **Cut away** action, to drop free with the game's normal fall damage. A key still held from ejecting does not count.

A player who comes down into a tree hangs there, with a hint on screen, until they cut away. AI jumpers are not caught by trees.

![Hanging in a tree: the hint and the Cut away action](images/Cut_away.png)

*Hanging in a tree: the hint and the Cut away action*

Each canopy (T-10, D-1, G-12, PGS-500) has its own area, drag, weight and load limit, and a jumper's weight is 85 kg plus what they carry. See `docs/PARACHUTES.md`.

## Windshield rain and wipers

`R3D_WindshieldRainComponent` puts rain on the aircraft glass: bead layers that land and fade in cycles, runoff that runs down, and streaks that blow back with airspeed. Their number follows the weather's rain strength. Used by the C-130 (with wipers) and the A-10 (no wipers).

![Rain on the C-130J-30 windshield with the wipers on](images/Rain_wipers.png)

*Rain on the C-130J-30 windshield with the wipers on*

| Setting | What it does |
| --- | --- |
| `m_aSurfaces` | Overlay meshes on the glass. A surface can follow a bone (the A-10 canopy follows `v_canopy`) |
| `m_aWipers` (`R3D_WindshieldWiper`) | Each wiper: the model's own arm bone (`m_sBone`, preferred) or a spawned mesh, pivot, axis, park direction and sweep angle (default 98°) |
| `m_fSlowCycle`, `m_fFastCycle` | Wiper cycle times |
| `m_fWetRate`, `m_fDryRate`, `m_fBlowOff` | How fast glass gets wet, dries and blows clear |
| `m_fFlowStart`, `m_fFlowFull` | Airspeed where drops start to run aft, and where all are streaks |

`R3D_WiperModeAction` on a cockpit panel sets the wiper mode (off, slow, fast). For rain to show from inside, the inner cockpit glass has to be translucent without depth writes. Materials and the layer prefab are in `Assets/Rain` and `Prefabs/Rain`.

## Exhaust heat haze

`R3D_ExhaustHeatComponent` gives each engine nozzle a nearly transparent, camera-facing glass plume that ripples aft and grows with thrust and RPM. All four R3D aircraft have it. It replaces the old `R3D_Aircraft_Exhaust_01` smoke modules (keep the damaged-engine smoke).

![Heat haze behind the A-10 at full power](images/Heat_haze.gif)

*Heat haze behind the A-10 at full power (shown on the right engine)*

**How it works**

- **Bending the view.** Each nozzle gets a flat strip of almost fully transparent glass that always turns towards the camera. A ripple texture on the glass shifts what you see through it, so the background wobbles while the strip itself stays invisible. The game's own particles can't bend the view, which is why this isn't a smoke effect.
- **Movement.** The ripple texture slides away from the nozzle, faster with more thrust. Each engine starts at a random point, so they don't shimmer in step.
- **Length.** The plume grows from `m_fLengthIdle` to `m_fLengthFull` with thrust, and gets slightly wider.
- **Strength.** The shimmer goes from `m_fIdleLevel` at idle to 1 at full thrust or power, and is lower while the engine is still spinning up. That value times `m_fStrengthScale` picks one of three glass materials: weak, medium or strong. Reverse thrust counts like forward thrust.
- **Delay.** The plume follows a thrust change over about `m_fResponse` seconds, and fades out the same way when the engine stops.
- **When you see less of it.** The shimmer is weaker when you look almost straight along the exhaust. The plume is hidden once it has faded out after the engine stops, and beyond `m_fMaxDistance` from the camera.
- **Multiplayer.** Every player's game draws its own plumes from the engine state. A dedicated server draws nothing, and the effect sends no network traffic of its own.

| Setting | What it does | Default |
| --- | --- | --- |
| `m_aPlumes` (`R3D_ExhaustHeatEntry`) | One per nozzle: engine index, nozzle point (+Z aft), radius, optional plume prefab and length multiplier | |
| `m_fLengthIdle`, `m_fLengthFull` | Plume length in nozzle diameters | 6, 16 |
| `m_fIdleLevel`, `m_fStrengthScale` | Shimmer at idle, and overall strength | 0.12, 1 |
| `m_fResponse` | Seconds for the plume to follow a thrust change | 0.8 |
| `m_fMaxDistance` | Hidden beyond this distance from the camera | 400 m |

The default plume is `Prefabs/Effects/R3D_ExhaustHeat/R3D_HeatPlume.et`.

**Setup:** add the component to the aircraft, with one entry per nozzle. This is the Su-25's:

```
R3D_ExhaustHeatComponent "{...}" {
 m_aPlumes {
  R3D_ExhaustHeatEntry "{...}" {
   m_iEngineIndex 1
   m_Nozzle PointInfo "{...}" {
    PivotID "exhaust_l"
    Angles 0 180 0
   }
   m_fRadius 0.36
  }
  R3D_ExhaustHeatEntry "{...}" {
   m_iEngineIndex 2
   m_Nozzle PointInfo "{...}" {
    PivotID "exhaust_r"
    Angles 0 180 0
   }
   m_fRadius 0.36
  }
 }
 m_fLengthIdle 7
 m_fLengthFull 18
}
```

1. `m_iEngineIndex` is the engine's index in its `ADM_EngineComponent`.
2. Put `m_Nozzle` at the centre of the exhaust opening: a bone or empty in `PivotID`, or just an `Offset` from the aircraft's origin, as on the A-10. `Angles 0 180 0` points it backwards.
3. Set `m_fRadius` to the radius of the opening in metres. The plume's length and width scale with it.
4. Look at it from the side at full power, against a runway line or trees. If a large nozzle shimmers too much, lower `m_fStrengthScale` (the A-10 uses 0.45).

## Weight counter panel

`R3D_WeightCounterComponent` shows the pilot a small panel while on the ground: **WEIGHT**, **MAX TAKEOFF** for the airfield (and runway, once lined up) and the **margin**. Values turn amber within 3 % of the limit and red when over. Client only.

| Setting | What it does |
| --- | --- |
| `m_aLimits` (`R3D_TakeoffWeightLimit`) | Airfield name, optional runway, max kg |
| `m_fDefaultMaxKg` | Limit anywhere else |
| `m_fAirfieldRange` | Distance from a runway at which its limits apply (3 km) |
| `m_bShowInAir` | Keep the panel in flight |

Weight comes from `R3D_AircraftMassComponent.GetTotalMass()`: empty mass plus fuel, supplies, cargo, people and (with `m_bCountStores`) stores. The limits the R3D aircraft use are on their own pages: [[A-10|Aircraft-A-10]] and [[C-130|Aircraft-C-130]].

![The weight panel in the C-130J-30: weight now, the limit here, and what is left](images/Weight_panel.png)

*The weight panel in the C-130J-30: weight now, the limit here, and what is left*

## Store weights

`R3D_StoreWeightComponent` on a hardpoint item (rack, pod or gun) gives it an empty weight (`m_fEmptyKg`) and a weight per round left in its gun (`m_fKgPerRound`). The aircraft counts it when `R3D_AircraftMassComponent.m_bCountStores` is on. Core sets it on the FAB racks (35 kg), the B-8M1 pod (160 kg) and the GSh-30-2 (0.8 kg a round).

## g limit (overstress)

`R3D_AircraftOverstressComponent` reads the load factor each physics step. Past `m_fWarnFraction` of the limit the pilot sees an **OVERSTRESS** hint; past the limit the airframe loses health per g-second; at `m_fUltimateFactor` times the limit it breaks at once. It drives the signals `LoadFactor`, `OverstressWarning` and `Overstress`.

| Aircraft | `m_fGLimit` | `m_fNegativeGLimit` |
| --- | --- | --- |
| A-10 | 7.3 | −3 |
| C-130, An-12B | 2.5 | half of it (default) |

## Weapon rack slots in multiplayer

`R3D_RackSlotSyncComponent` on the aircraft prefab keeps launchers in the right rack slot on joining players when a rack has more than 8 slots. The server sends which launcher is in which slot; clients check once a second and correct a slot that is wrong twice in a row. Aircraft without it are unchanged. The A-10 and Su-25 use it.
