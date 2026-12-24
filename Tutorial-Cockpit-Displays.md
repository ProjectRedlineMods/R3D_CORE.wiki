# Tutorial: Cockpit Displays

Three components put live flight data in the cockpit:

- **`R3D_MFDComponent`**: text, needles and tapes drawn onto cockpit screen meshes (multi-function displays).
- **`R3D_HUDComponent`**: a collimated head-up display that sits on the outside world.
- **`R3D_TerrainAwarenessComponent`**: terrain warnings (TERRAIN, PULL UP, SINK RATE) and an automatic fly-up, which the HUD and MFDs can show.

The HUD and MFDs are visual and local: they read replicated state and draw on each player's own machine, and do nothing on a dedicated server (except that the server sets a HUD's stow signal at spawn when `m_bStartStowed` is on). Terrain awareness computes its warnings on each machine with a player aboard, and also where the aircraft is simulated (which can be the server), because that is where the automatic fly-up flies. Displays need electrical power (`AircraftIsPowerOn`, see `R3D_ToggleAircraftPower`), except while testing with `m_bIgnorePower`.

Every setting: [[Reference: Cockpit Displays|Reference-Cockpit-Displays]].

## Flight data fields

MFD lines and HUD readouts take these fields from `R3D_AircraftFlightData`, written in braces in their text. An MFD gauge takes the bare field name in `m_sField` (`HDG`, not `{HDG}`; with braces it silently does nothing).

| Field | Shows |
| --- | --- |
| `{TIME}` | hh:mm:ss |
| `{IAS}` `{GS}` | speed and ground speed, knots. `{IAS}` is not a true indicated airspeed: it is the aircraft's speed through the world, climb and descent included, with no wind or air density correction; `{GS}` is the horizontal part |
| `{ALT}` `{RALT}` | altitude, radar altitude, feet (`{RALT}` uses the terrain awareness down ray when the aircraft has one) |
| `{VS}` | vertical speed, ft/min |
| `{HDG}` `{PITCH}` `{ROLL}` | heading 000–359, pitch and roll in degrees |
| `{G}` | load factor |
| `{RPMn}` `{NPn}` `{BLADEn}` `{LOADn}` `{ENGn}` | engine *n*: % of max RPM, prop RPM, blade angle, prop load %, RUN/OFF |
| `{GEAR}` `{FLAPS}` `{PWR}` `{APU}` | DOWN/UP, flap angle (read from the signal `FlapDeflection`: name your flaps' signal that, or use `{SIG_YourName}`), ON/OFF |
| `{TAWS}` | PULL UP, TERRAIN, SINK RATE, FLY UP or empty |
| `{SIG_Name}` | any vehicle signal, e.g. `{SIG_RampMain}` |

Formatting: a number of decimals after a colon (`{VS:1}`); a tape label rounded down to a step plus an offset (`{IAS@10+20}`: IAS 137 shows 150); an MFD line starting with `!` blinks.

## MFD screens

![The C-130J-30's screens: flight display, engine and system pages](images/Displays_C130.png)

*The C-130J-30's screens: flight display, engine and system pages*

### 1. The screen part

Each screen is a cockpit part in a slot of the aircraft's `SlotManagerComponent`. Its screen material's colour map (BCRMap) is **`$rendertarget`**: the component draws a UI layout into it.

### 2. The layout

A UI layout per screen type, with:

- an `RTTextureWidget` (default name `RTTexture0`): its size is the texture's resolution;
- a `Content` widget holding everything shown with power on (hidden with power off, so the screen goes black);
- optionally a black `Dimmer` widget on top, which brightness fades out (`R3D_MFDBrightnessAction` steps it);
- text widgets for each line (e.g. `L1`, `R1`, `C0`), and image widgets for needles, tapes and horizons.

### 3. The component

Add `R3D_MFDComponent` to the aircraft. For each screen (`R3D_MFDScreen`): the slot name, the layout, and its **pages**. A page (`R3D_MFDPage`) lists:

- **lines** (`R3D_MFDLine`): a text widget and its text with fields, e.g. widget `L1`, text `IAS {IAS} KT`;
- **gauges** (`R3D_MFDGauge`): a widget moved or turned by a field every frame (a needle turned by `HDG`, a tape moved by `ALT`, a horizon by pitch), with scale, offset, wrap and limits;
- widgets shown only on that page.

The first page shows at start.

### Performance

Screens only draw while the camera is within `m_fDrawDistance` (4 m) of them, text refreshes `m_fUpdateRate` times a second with the screens staggered, and gauges at most `m_fGaugeRate` times a second. Keep those defaults unless you have a reason to change them.

## HUD

The HUD draws symbols as directions at infinity, projected from the player's camera every frame, so they stay on the horizon when the head moves and are clipped to the glass as seen from the eye.

| C-130J-30 | Su-25 |
| --- | --- |
| ![C-130J-30 head-up display in flight](images/HUD_C130.png) | ![Su-25 head-up display in flight](images/HUD_SU25.png) |

### 1. A unit per seat

`R3D_HUDUnit`, one per pilot seat that has a HUD:

- `m_vEye`: the **design eye point** (model space), where the pilot's camera sits. The HUD shows when the camera is within `m_fViewRange` of it.
- `m_aCombiner`: the corners of the glass, model space, in order round its edge (a convex outline).
- `m_vEyebox`: how far the head may move before the display fades out.
- `m_vFieldOfView`: how wide and tall the symbology is, degrees.
- `m_fSymbolYaw` / `m_fSymbolPitch`: turn the symbology when the seat's eye is not straight behind the glass (the C-130 pilot −17°, co-pilot +10° and −5°).
- Stowable glass: `m_sStowSignal` (0 deployed, 1 stowed), `m_sGlassBone` (the hinge bone: the display turns with it and switches off past `m_fGlassHideAngle`), `m_bStartStowed`. Stow and deploy with an `R3D_SignalToggleAction` on that signal.

Set `m_bDebugOutline` to see the visible window while placing the corners.

### 2. Symbols

`m_aSymbols`, drawn in order. Each has its own size and position settings:

| Symbol | Is |
| --- | --- |
| `R3D_HUDBoresight` | where the nose points |
| `R3D_HUDHorizon` | the horizon line, on the real horizon |
| `R3D_HUDPitchLadder` | pitch bars every few degrees |
| `R3D_HUDFlightPath` | flight path marker: where the aircraft is going |
| `R3D_HUDHeadingTape` | heading tape |
| `R3D_HUDDial` | round dial (airspeed, altitude) |
| `R3D_HUDVerticalSpeedArc` | vertical speed arc beside a dial |
| `R3D_HUDReadout` | one line of text with a field, e.g. `G {GS}` |
| `R3D_HUDTerrainWarning` | PULL UP / TERRAIN from terrain awareness |
| `R3D_HUDWind` | wind arrow and speed |

Colour, line width and brightness are on the component. New symbols: subclass `R3D_HUDSymbol` and draw with the `R3D_HUDDraw` context it is given.

## Terrain awareness

Add `R3D_TerrainAwarenessComponent`. It casts a ray down (radar altitude, signal `RadarAltitude`) and a fan of rays ahead along the ground track, predicts the flight path and an escape pull-up, and sets signal `TAWSState`:

- **TERRAIN** caution when the flight path will come within `m_fClearance` in `m_fCautionTime`;
- **PULL UP** when the escape manoeuvre is about to stop clearing the ground;
- **SINK RATE** for a fast descent near the ground;
- **automatic fly-up** (`m_bAutoFlyUp`) takes the stick when it is nearly too late, and gives it back once climbing. It never acts with the gear down (then only a hard impact warns), or while the vehicle signal `TAWSAutoOff` is above 0.5 (a cockpit switch can set it).

Check `m_iPullSign` and `m_iRollRightSign` match your controls (the elevator input that raises the nose). Give it warning and caution sound events from the aircraft's sound component. Set `m_bDebugDraw` (diag builds) to see the rays and predicted paths.
