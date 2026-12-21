# Cockpit displays

Multi-function displays (MFD), head-up displays (HUD), the terrain warning system and the flight data they show. See [[Tutorial: Cockpit Displays|Tutorial-Cockpit-Displays]].

_Generated from the code by `tools/make_reference.py`: edit the comments and `[Attribute]` descriptions in Core, then re-run it, rather than editing this page._

**On this page:** [R3D_AircraftFlightData](#r3d_aircraftflightdata), [R3D_FlightText](#r3d_flighttext), [R3D_MFDBrightnessAction](#r3d_mfdbrightnessaction), [R3D_MFDLine](#r3d_mfdline), [R3D_MFDGauge](#r3d_mfdgauge), [R3D_MFDPage](#r3d_mfdpage), [R3D_MFDScreen](#r3d_mfdscreen), [R3D_MFDComponent](#r3d_mfdcomponent), [R3D_SignalToggleAction](#r3d_signaltoggleaction), [R3D_TerrainAwarenessComponent](#r3d_terrainawarenesscomponent), [R3D_HUDUnit](#r3d_hudunit), [R3D_HUDComponent](#r3d_hudcomponent), [R3D_HUDDraw](#r3d_huddraw), [R3D_HUDGunPipper](#r3d_hudgunpipper), [R3D_HUDAccelCaret](#r3d_hudaccelcaret), [R3D_HUDClimbArc](#r3d_hudclimbarc), [R3D_HUDPitchSpine](#r3d_hudpitchspine), [R3D_HUDVerticalScale](#r3d_hudverticalscale), [R3D_HUDAltitudeM](#r3d_hudaltitudem), [R3D_HUDLaserMark](#r3d_hudlasermark), [R3D_HUDSymbol](#r3d_hudsymbol), [R3D_HUDBoresight](#r3d_hudboresight), [R3D_HUDHorizon](#r3d_hudhorizon), [R3D_HUDPitchLadder](#r3d_hudpitchladder), [R3D_HUDFlightPath](#r3d_hudflightpath), [R3D_HUDHeadingTape](#r3d_hudheadingtape), [R3D_HUDDial](#r3d_huddial), [R3D_HUDVerticalSpeedArc](#r3d_hudverticalspeedarc), [R3D_HUDReadout](#r3d_hudreadout), [R3D_HUDTerrainWarning](#r3d_hudterrainwarning), [R3D_HUDWind](#r3d_hudwind)

## R3D_AircraftFlightData

`class R3D_AircraftFlightData` · [scripts/Game/Cockpit/R3D_AircraftFlightData.c:15](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_AircraftFlightData.c#L15)

Live flight data of an ADM aircraft for cockpit displays (MFD screens, HUD): speeds, altitudes, attitude, flight path, g, engines and signals, as numbers or as text fields. Text may hold fields in braces, filled by Fill(): {TIME} hh:mm:ss  {IAS} {GS} kt  {ALT} {RALT} ft  {VS} ft/min  {HDG} 000-359  {PITCH} {ROLL} deg  {G} load factor {RPMn} % of max RPM  {NPn} prop RPM  {BLADEn} blade angle deg  {LOADn} prop load %  {ENGn} RUN/OFF  (n = engine 1..) {GEAR} DOWN/UP  {FLAPS} flap deflection deg  {PWR} {APU} ON/OFF  {SIG_Name} any vehicle signal {KMH} km/h  {ALTM} {RALTM} m  {VSMS} m/s  {ACC} acceleration along the nose, m/s2 {AIMRNG} m  {AIMRNG_KM} km  {AIMRNG_HM} hundreds of metres: range to the gun pipper's impact point (R3D_HUDGunPipper; no value while it has none) {TAWS} terrain warning text (PULL UP, TERRAIN, SINK RATE, FLY UP or empty; R3D_TerrainAwarenessComponent) {RALT} uses the terrain awareness system's down ray when the aircraft has one A field takes a decimal count after a colon, e.g. {VS:1}. A tape label rounds down to a step and adds an offset, e.g. {IAS@10+20} (IAS 137: 150) or {ALT@100-200}. Call Update() once a frame for the values that need history (G).

<details><summary>Script functions</summary>

- `void R3D_AircraftFlightData(notnull IEntity owner)`
- `void Update(float timeSlice)`: Updates the values that need history; call once a frame
- `void ResetHistory()`: Call when Update() resumes after a pause: the velocity kept from before the pause would otherwise be read as one frame's change (a spike in G and acceleration)
- `vector GetVelocity()`: World velocity, m/s
- `void SetAimRange(float metres)`: Range to the gun pipper's impact point, metres (R3D_HUDGunPipper sets it each frame; -1: none)
- `float GetG()`: Load factor, g (1 in level flight)
- `SignalsManagerComponent GetSignals()`
- `ADM_AirplaneControllerComponent GetController()`
- `bool HasPower()`
- `string Fill(string text)`: The text with every {FIELD} or {FIELD:decimals} replaced by its live value. Parses the text on every call: for text filled repeatedly, parse it once with R3D_FlightText.Parse and fill that instead
- `string FillParsed(R3D_FlightText t)`: A parsed text (R3D_FlightText.Parse) with its fields replaced by their live values
- `string Tape(string f, float step, float add, int decimals)`: Tape label: the field's value rounded down to a step, plus an offset
- `string Num(float v, int decimals, int defDecimals)`
- `string Pad(int v, int width)`
- `string Field(string f, int decimals)`
- `int EngineIndex(string f, out int kind)`: Engine index (0-based) of a per engine field such as RPM2, -1 if that engine is missing, -2 if not an engine field
- `float FieldValue(string f, out bool ok)`: Numeric value of a field (see R3D_MFDLine); ok false for unknown or text only fields
- `float SignalValue(string name)`: Value of a vehicle signal by name, 0 while it does not exist. Found signals are remembered by name, so the name lookup runs once per signal (missing ones are looked up again, as they may be created later)
- `bool HasSignal(string name)`: True when the vehicle has this signal now

</details>

## R3D_FlightText

`class R3D_FlightText` · [scripts/Game/Cockpit/R3D_AircraftFlightData.c:398](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_AircraftFlightData.c#L398)

A display text split into its literal parts and its {fields} once (see R3D_AircraftFlightData), so filling it with live values does no parsing: R3D_AircraftFlightData.FillParsed. A leading "!" marks a blinking line.

<details><summary>Script functions</summary>

- `R3D_FlightText Parse(string text)`
- `string SplitTape(string f, int at, out float step, out float add)`: Splits a tape field "IAS@10+20" at its "@" (index at) into the field name, step (at least 0.001) and offset

</details>

## R3D_MFDBrightnessAction

`class R3D_MFDBrightnessAction` : `ScriptedUserAction` · [scripts/Game/Cockpit/R3D_MFDBrightnessAction.c:4](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_MFDBrightnessAction.c#L4)

Cockpit control that steps the MFD brightness up or down (one action per direction on the panel lighting control). The level is the replicated signal "MFDBrightness" (0..1), set on the server through the airplane controller; R3D_MFDComponent dims every screen's text, and with it the screens' glow, by that level.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fStep` | `float` | 0.1 | Brightness change per use; negative dims |
| `m_fMin` | `float` | 0.1 | Lowest brightness |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `float GetBrightness(SignalsManagerComponent signals)`: Current brightness, DEFAULT until the control has been used
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`
- `bool CanBePerformedScript(IEntity user)`

</details>

## R3D_MFDLine

`class R3D_MFDLine` · [scripts/Game/Cockpit/R3D_MFDComponent.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_MFDComponent.c#L9)

One line of an MFD page: the text widget it goes in and what it shows. Text may hold live fields in braces, replaced several times a second: {TIME} hh:mm:ss  {IAS} {GS} kt  {ALT} {RALT} ft  {VS} ft/min  {HDG} 000-359  {PITCH} {ROLL} deg {RPMn} % of max RPM  {NPn} prop RPM  {BLADEn} blade angle deg  {LOADn} prop load %  {ENGn} RUN/OFF  (n = engine 1..) {GEAR} DOWN/UP  {FLAPS} flap deflection deg  {PWR} {APU} ON/OFF  {SIG_Name} any vehicle signal A field takes a decimal count after a colon, e.g. {VS:1}. A line starting with "!" blinks. A tape label rounds down to a step and adds an offset, e.g. {IAS@10+20} (IAS 137: 150) or {ALT@100-200}.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sWidget` | `string` |  | Text widget name in the screen's layout, e.g. L1, R1, C0 |
| `m_sText` | `string` |  | Text, with live fields such as {IAS} or {RPM1:0}; a leading ! blinks the line |

## R3D_MFDGauge

`class R3D_MFDGauge` · [scripts/Game/Cockpit/R3D_MFDComponent.c:29](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_MFDComponent.c#L29)

A widget of an MFD page moved or turned by a live value every frame: needles, tapes, compass cards, horizons. Fields are those of R3D_MFDLine (numeric ones). With a modulo the value wraps first, which scrolls a repeating tape.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sWidget` | `string` |  | Widget name in the screen's layout |
| `m_eMode` | `R3D_EMFDGaugeMode` | 0 | How the value drives the widget |
| `m_sField` | `string` |  | Field driving the widget, e.g. HDG, IAS, RPM1 |
| `m_fScale` | `float` | 1 | Degrees or pixels per unit of the value (HORIZON: pixels per degree of pitch) |
| `m_fOffset` | `float` | 0 | Added degrees or pixels |
| `m_fModulo` | `float` | 0 | Value wraps to 0..modulo before scaling (0: no wrap) |
| `m_fMin` | `float` | 0 | Value clamped to at least this (when min < max) |
| `m_fMax` | `float` | 0 | Value clamped to at most this (when min < max) |

## R3D_MFDPage

`class R3D_MFDPage` · [scripts/Game/Cockpit/R3D_MFDComponent.c:63](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_MFDComponent.c#L63)

One page of an MFD screen: the text of each widget, and the gauges. Widgets of the layout not listed are left empty.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` |  | Page name (for page switching) |
| `m_aLines` | `array<ref R3D_MFDLine>` |  | Lines of the page |
| `m_aGauges` | `array<ref R3D_MFDGauge>` |  | Gauges of the page, updated every frame |
| `m_sShow` | `string` |  | Widgets shown only on this page (comma separated), hidden on the screen's other pages |

## R3D_MFDScreen

`class R3D_MFDScreen` · [scripts/Game/Cockpit/R3D_MFDComponent.c:82](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_MFDComponent.c#L82)

One MFD screen: a cockpit part in a slot whose material draws a render target ($rendertarget), and the layout drawn onto it. The layout's RTTextureWidget (m_sRTWidget) sets the texture size; its text widgets are filled from the current page.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSlot` | `string` |  | SlotManagerComponent slot holding the screen part, e.g. MFD_GS_1 |
| `m_sLayout` | `ResourceName` |  | Layout drawn onto the screen |
| `m_sRTWidget` | `string` | RTTexture0 | RTTextureWidget in the layout |
| `m_sContentWidget` | `string` | Content | Widget holding everything shown with power on (hidden with power off, leaving the black background) |
| `m_sDimmerWidget` | `string` | Dimmer | Black widget over everything, made opaque by 1 - brightness. Without it the content's opacity dims instead, which shows layered widgets through each other |
| `m_aPages` | `array<ref R3D_MFDPage>` |  | Pages; the first one is shown at start |

## R3D_MFDComponent

`class R3D_MFDComponent` : `R3D_AircraftFrameComponent` · [scripts/Game/Cockpit/R3D_MFDComponent.c:125](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_MFDComponent.c#L125)

Draws a UI layout onto each MFD screen part of the aircraft (screen material BCRMap "$rendertarget") and keeps its text current from the aircraft's flight data, engines and signals. Visual only: nothing runs on a dedicated server. Screens draw while the aircraft has electrical power (signal AircraftIsPowerOn) and the camera is within m_fDrawDistance of the screens (RTTextureWidget.SetRenderTarget / RemoveRenderTarget); with power off they show black. Each screen's text updates m_fUpdateRate times a second, the screens staggered so that no one frame refills them all.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aScreens` | `array<ref R3D_MFDScreen>` |  | Screens |
| `m_fUpdateRate` | `float` | 8 | Text updates per second, per screen |
| `m_fDrawDistance` | `float` | 4 | Screens draw only while the camera is this close to the middle of the screens (m): in or at the cockpit |
| `m_fGaugeRate` | `float` | 30 | Gauge (needle, tape, horizon) updates per second; each move redraws the screen |
| `m_bIgnorePower` | `bool` | 0 | Draw without electrical power (for testing) |

<details><summary>Script functions</summary>

- `void SetPage(int screen, int page)`: Shows page `page` (index into the screen's pages) on screen `screen`
- `void NextPage(int screen)`: Shows the next page of screen `screen`, wrapping round
- `string DebugState()`: One line describing the component and each screen (for tests and debugging)
- `int FindScreen(string slot)`: Index of the screen in slot `slot`, -1 if none

</details>

## R3D_SignalToggleAction

`class R3D_SignalToggleAction` : `ScriptedUserAction` · [scripts/Game/Cockpit/R3D_SignalToggleAction.c:4](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_SignalToggleAction.c#L4)

Cockpit control that switches a vehicle signal between 0 and 1, e.g. stowing and deploying a head-up display. The signal is set on the server through the airplane controller and replicated; the vehicle's anim graph can read it (AnimVariables in the vehicle animation) and components such as R3D_HUDComponent react to it.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sSignal` | `string` | HUDStowL | Vehicle signal: 0 off, 1 on |
| `m_sOnName` | `string` | Stow HUD | Action name when the signal is 0 (performing sets it to 1) |
| `m_sOffName` | `string` | Deploy HUD | Action name when the signal is 1 (performing sets it to 0) |

<details><summary>Script functions</summary>

- `void Init(IEntity pOwnerEntity, GenericComponent pManagerComponent)`
- `bool IsOn(SignalsManagerComponent signals, string signal)`: True when the signal is on (above one half); false when it does not exist yet
- `void PerformAction(IEntity pOwnerEntity, IEntity pUserEntity)`
- `bool GetActionNameScript(out string outName)`

</details>

## R3D_TerrainAwarenessComponent

`class R3D_TerrainAwarenessComponent` : `ScriptComponent` · [scripts/Game/Cockpit/R3D_TerrainAwarenessComponent.c:38](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/R3D_TerrainAwarenessComponent.c#L38)

Terrain awareness and warning system (TAWS) with an automatic ground collision avoidance fly-up for ADM aircraft. Sensing, a few times a second: one ray straight down gives the height above whatever is below (ground, trees, buildings; vehicle signal RadarAltitude, metres), and a fan of rays ahead along the ground track, at several angles from above the horizon to steeply below it and a few degrees either side, finds points of the landscape ahead. Each hit is a terrain point at a distance along the track and a height. Prediction, against those points: - the present flight path, straight on (TERRAIN caution when it comes within the clearance in m_fCautionTime), - the escape manoeuvre: after a reaction time, roll wings level, then pull at m_fRecoveryG until climbing at m_fClimbAngle. PULL UP when, with the pilot's reaction time, it would no longer clear the ground by m_fClearance; the automatic fly-up takes the controls when, with the system's own short reaction time, it would no longer clear it by m_fFlyUpBuffer, and gives them back once the aircraft climbs clear. - descent rate against height (SINK RATE caution), with the gear up. With the gear down the warnings only cover a hard impact (landing is not a terrain conflict). Every machine with a player computes the warnings from its own view of the aircraft (local signals TAWSState, TAWSTime, RadarAltitude; nothing is replicated); the fly-up acts where the aircraft is simulated (the pilot's machine). The fly-up is switched off while the vehicle signal TAWSAutoOff is 1 (e.g. R3D_SignalToggleAction in the cockpit).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_bAutoFlyUp` | `bool` | 1 | Automatic fly-up: take the controls when the escape manoeuvre is about to stop clearing the ground |
| `m_fUpdateRate` | `float` | 5 | Sensor and prediction updates per second |
| `m_fLookAheadTime` | `float` | 30 | Look-ahead time along the flight path, seconds |
| `m_fMinRange` | `float` | 1000 | Shortest forward ray length, metres |
| `m_fMaxRange` | `float` | 6000 | Longest forward ray length, metres |
| `m_fDownRange` | `float` | 3000 | Down ray length (radar altimeter range), metres |
| `m_aRayElevations` | `array<float>` |  | Forward ray angles above (+) and below (-) the horizon, degrees (empty: 15 8 3 0 -2 -4 -7 -11 -16 -24 -35 -50) |
| `m_iSweepRays` | `int` | 4 | Rays swept per update: the rays close to the flight path are cast on every update, the rest of the fan (higher, lower, the sides) this many at a time in turn, their last hits kept for m_fHitKeepTime. 0: every ray on every update |
| `m_fHitKeepTime` | `float` | 1.2 | Seconds a swept ray's last hit is kept (the terrain stays where it was found) |
| `m_fSideAzimuth` | `float` | 12 | Side rays: degrees either side of the ground track (0: none) |
| `m_aSideElevations` | `array<float>` |  | Side ray angles above (+) and below (-) the horizon, degrees (empty: 3 0 -4 -11 -24) |
| `m_fClearance` | `float` | 45 | Clearance the escape manoeuvre must keep over the ground (PULL UP below it) and the flight path must keep (TERRAIN), metres |
| `m_fFlyUpBuffer` | `float` | 20 | Clearance under which the automatic fly-up takes the controls, metres |
| `m_fCautionTime` | `float` | 25 | TERRAIN caution when the flight path straight on comes within the clearance in this time, seconds |
| `m_fPilotDelay` | `float` | 2 | Pilot reaction time assumed for the PULL UP warning, seconds |
| `m_fAutoDelay` | `float` | 0.3 | Fly-up reaction time, seconds |
| `m_fRecoveryG` | `float` | 2 | Load factor of the escape pull-up, g |
| `m_fRollRate` | `float` | 30 | Roll rate to wings level in the escape manoeuvre, degrees a second |
| `m_fClimbAngle` | `float` | 8 | Climb angle the escape pull-up ends at, degrees |
| `m_fMinSpeed` | `float` | 35 | Inhibited below this speed, m/s |
| `m_fGearDownSink` | `float` | 6 | Gear down: warn only for an impact faster than this descent rate, m/s |
| `m_iPullSign` | `int` | 1 | Elevator input that raises the nose: 1 or -1 |
| `m_iRollRightSign` | `int` | 1 | Aileron input that rolls right: 1 or -1 |
| `m_fTakeoffInhibit` | `float` | 10 | No automatic fly-up for this long after leaving the ground, seconds |
| `m_fFlyUpGain` | `float` | 0.5 | Fly-up: elevator per g of load factor error |
| `m_fFlyUpStallMargin` | `float` | 3 | Fly-up: angle of attack margin to the stall, degrees, under which the pull eases (none: a push) |
| `m_sWarningSound` | `string` |  | SoundComponent event played (repeatedly) for the PULL UP warning and the fly-up; empty for none |
| `m_sCautionSound` | `string` |  | SoundComponent event played (repeatedly) for the TERRAIN and SINK RATE cautions; empty for none |
| `m_fSoundRepeat` | `float` | 1.5 | Seconds between repeats of the warning or caution sound |
| `m_bDebugDraw` | `bool` | 0 | Draw the rays, hits and predicted paths (diag builds) |

<details><summary>Script functions</summary>

- `R3D_ETAWSState GetState()`: Present warning state
- `float GetRadarAltitude()`: Height above whatever is below (ground, trees, buildings), metres; -1 beyond the down ray
- `float GetTimeToConflict()`: Seconds until the flight path straight on reaches the clearance; -1 when it does not within the look-ahead
- `float GetEscapeClearance()`: Lowest clearance the escape manoeuvre keeps with the pilot's reaction time, metres
- `bool IsFlyingUp()`: The automatic fly-up has the controls
- `float GetFlyUpInput(ADM_InputType type)`: Control input the fly-up commands for this input type (only while IsFlyingUp)
- `bool OverridesInput(ADM_InputType type)`: True while the fly-up overrides this input type
- `string StateText(R3D_ETAWSState state)`: Short text of the state for displays: "PULL UP", "TERRAIN", "SINK RATE", "FLY UP" or empty
- `void SetDebugDraw(bool on)`: Switches the debug drawing of rays (for tests)
- `string DebugState()`: One line about the state (for tests and debugging)

</details>

## R3D_HUDUnit

`class R3D_HUDUnit` · [scripts/Game/Cockpit/HUD/R3D_HUDComponent.c:4](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDComponent.c#L4)

One head-up display: the seat's design eye point, the combiner glass outline and the eyebox

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sName` | `string` | Pilot | Name, for logs and tests |
| `m_vEye` | `vector` | 0 0 0 | Design eye point, model space: the HUD shows when the camera is near it |
| `m_aCombiner` | `array<vector>` |  | Combiner glass outline, model space: corners of a convex polygon in order round its edge |
| `m_vEyebox` | `vector` | 0.13 0.08 0.3 | Eyebox size, metres: width, height, depth (fore-aft) around the design eye. Outside it the display fades out |
| `m_fEyeboxFade` | `float` | 0.025 | Distance outside the eyebox over which the display fades to nothing, metres |
| `m_vFieldOfView` | `vector` | 15 12 0 | Total field of view, degrees either side of the boresight: horizontal, vertical (third value unused) |
| `m_fFieldOfViewShift` | `float` | 0 | Vertical shift of the field of view, degrees (negative: more of it below the boresight) |
| `m_fSymbolYaw` | `float` | 0 | Yaw of the symbology and its field of view from the aircraft's nose, degrees (negative: left). For a seat whose eye is not in line with the glass: turns the boresight onto the glass centre, so the symbols are no longer conformal by this angle |
| `m_fSymbolPitch` | `float` | 0 | Pitch of the symbology and its field of view from the aircraft's nose, degrees (negative: down). For a seat whose eye sits high or low on the glass: moves the whole display up or down on it, so the symbols are no longer conformal by this angle |
| `m_sStowSignal` | `string` |  | Vehicle signal that stows the combiner (0 deployed, 1 stowed; see R3D_SignalToggleAction). The display is off unless it is 0 |
| `m_sGlassBone` | `string` |  | Bone the combiner glass is skinned to (its stow hinge). The visible window and the symbols turn with it, so the display swings with the glass. Its deployed orientation must be the model axes; m_aCombiner and m_vEye are for the deployed glass |
| `m_fGlassHideAngle` | `float` | 30 | With m_sGlassBone: the display is off while the glass is turned further than this from deployed, degrees |
| `m_bStartStowed` | `bool` | 0 | The vehicle spawns with this combiner stowed (sets the stow signal to 1 on the server). Default the anim graph's stow variables to 1 too, so it does not swing up on spawn |

## R3D_HUDComponent

`class R3D_HUDComponent` : `ScriptComponent` · [scripts/Game/Cockpit/HUD/R3D_HUDComponent.c:58](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDComponent.c#L58)

Head-up displays of an ADM aircraft. A HUD shows to the local player when their camera is at one of the units' design eye points (sitting in that seat, first person). Its symbols (R3D_HUDSymbol) are directions at infinity, projected from the camera each frame, so they stay on the outside world when the head moves, keep their angular size when leaning in, and are clipped to the combiner glass as seen from the eye (a porthole). Moving the eye out of the eyebox fades the display out. Drawn locally on a full screen canvas; nothing is replicated and nothing runs on a dedicated server.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_aUnits` | `array<ref R3D_HUDUnit>` |  | Head-up displays, one per seat |
| `m_aSymbols` | `array<ref R3D_HUDSymbol>` |  | Symbols, drawn in order |
| `m_sLayout` | `ResourceName` | {B0B6B29B4C7A9F3E}UI/layouts/HUD/R3D_HUD.layout | Layout with a full screen CanvasWidget |
| `m_sCanvasWidget` | `string` | HUDCanvas | CanvasWidget in the layout |
| `m_Color` | `Color` | 0.2 1 0.3 1 | Symbol colour |
| `m_fLineWidth` | `float` | 2 | Line width, pixels at 1080p |
| `m_fBrightness` | `float` | 0.9 | Brightness |
| `m_fViewRange` | `float` | 0.35 | The HUD is considered only while the camera is this close to a design eye point, metres |
| `m_bIgnorePower` | `bool` | 0 | Draw without electrical power (for testing) |
| `m_bDebugOutline` | `bool` | 0 | Outline the visible window (for setting up the combiner) |

<details><summary>Script functions</summary>

- `void SetDebug(bool ignorePower, bool outline)`: Draws without power and outlines the visible window, for tests and setting up a combiner
- `R3D_HUDSymbol FindSymbol(typename type)`: First symbol of a type (null when none), for tests: e.g. the gun pipper's computed impact
- `R3D_HUDUnit GetActiveUnit()`: Unit shown now (null when none), for tests
- `string DebugState()`: One line about the HUD state (for tests and debugging)
- `bool ProjectForTest(vector dir, out vector p)`: Screen position (canvas units) of a world direction as the HUD projects it, for tests
- `bool InsideForTest(vector p)`: True when a screen point (canvas units) is inside the visible window, for tests
- `void UpdateHUD(float timeSlice)`: R3D_AircraftPresentationSystem, once a frame after the cameras
- `bool GetGlassPose(R3D_HUDUnit u, IEntity owner, out vector rot[4])`: Turn of the unit's glass bone from deployed (model space rotation, columns = turned model axes) and its pivot; false when the unit has no glass bone or the bone is not found
- `float GlassAngle(vector rot[4])`: Degrees the glass is turned from deployed (rotation matrix angle)
- `bool IsStowed(R3D_HUDUnit u, IEntity owner = null)`: True when the unit's display is off for stowing: with a glass bone, while the glass is turned past m_fGlassHideAngle (so it swings in and out with the glass); otherwise while the stow signal is not 0

</details>

## R3D_HUDDraw

`class R3D_HUDDraw` · [scripts/Game/Cockpit/HUD/R3D_HUDDraw.c:9](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDDraw.c#L9)

Drawing context of one HUD frame, handed to every R3D_HUDSymbol. The HUD is collimated: symbols are placed as directions, not as points on the glass, and projected from the camera onto the screen, so they stay on the outside world when the head moves. Two kinds of direction: Glass(az, el)     fixed to the aircraft: az right, el up, degrees from the boresight (tapes, dials, text) World(dAz, el)    conformal: az from the aircraft's horizontal heading, el above the true horizon (horizon, ladder) Sizes are in degrees too: Off() moves a screen point along the glass axes by degrees, Deg() converts to units. Everything drawn is clipped to the HUD's visible window (combiner as seen from the eye, inside the total field).

<details><summary>Script functions</summary>

- `vector BodyDir(float az, float el)`: World direction fixed to the aircraft: az degrees right, el degrees up from the boresight
- `vector WorldDir(float dAz, float el)`: Conformal world direction: dAz degrees right of the aircraft's horizontal heading, el degrees above the horizon
- `bool Proj(vector dir, out vector p)`: Screen position (units) of a world direction seen at infinity; false when it is behind the camera
- `vector Yawed(vector dir)`: World direction turned m_fYaw degrees right about the aircraft's vertical axis
- `vector Pitched(vector dir)`: World direction turned m_fPitch degrees up about the aircraft's lateral axis
- `vector GlassVector(vector v)`: Model-space direction turned with the glass (identity when it is deployed)
- `vector GlassPoint(vector p)`: Model-space point of the deployed glass moved with it, about the bone's pivot
- `vector Glass(float az, float el)`: Screen position of a direction fixed to the aircraft (see BodyDir)
- `vector Off(vector p, float dx, float dy)`: Screen point moved dx degrees along the glass's right and dy degrees along its up
- `float Deg(float degrees)`: Degrees to units
- `void SetClip(array<float> poly)`: Sets the visible window (convex polygon, any winding)
- `bool Inside(vector p)`: True when the point is inside the visible window
- `bool ClipSegment(vector a, vector b, out vector ca, out vector cb, out float t0, out float t1)`: Clips segment a-b to the visible window (Cyrus-Beck); false when nothing is left. t0/t1: kept part
- `void Line(array<vector> pts, bool closed = false)`: Polyline through screen points (units), clipped to the window
- `void Seg(vector a, vector b)`: One straight line between two screen points
- `void Circle(vector c, float radiusDeg, int segments = 20)`: Circle around a screen point, radius in degrees
- `void Text(string text, vector p, float sizeDeg, int align = 1)`: Text centred vertically on p; align 0 left, 1 centre, 2 right of p; size is the letter height in degrees. Drawn only when the whole text box is inside the window. Cyrillic capitals (which the canvas font lacks) are drawn as strokes (see Glyph); other characters with the canvas font.
- `int Byte(string s, int i)`: Byte i of a string, 0-255
- `void ClipPolygon(array<float> poly, array<float> by)`: Clips convex polygon `poly` (x,y pairs) by convex polygon `by` (Sutherland-Hodgman); result in `poly`

</details>

## R3D_HUDGunPipper

`class R3D_HUDGunPipper` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c:10](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c#L10)

Gun pipper: where the rounds fired now will hit. Each frame a round is flown from the muzzle (the aircraft's velocity plus the muzzle speed along the gun line, gravity, air drag) until it meets the ground or an object; the pipper sits on that point as seen from the eye, so it shows the impact itself, parallax and drop included. The range to it goes to the flight data (AIMRNG fields) for range scales and dials, and an arc round the pipper shows it (full sweep at m_fArcRange, unwinding anticlockwise as the range closes). With no impact within m_fMaxTime the pipper sits on the round's path at m_fFreeRange, without the arc. Calibrate m_fDrag and m_fInherit against the game's own rounds (see the Su-25 test -r3dGunSight).

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vMuzzle` | `vector` | 0 0 5 | Muzzle, model space (where the rounds appear) |
| `m_vGunLine` | `vector` | 0 0 0 | Gun line from the nose, degrees: right, up (third value unused) |
| `m_fMuzzleSpeed` | `float` | 870 | Muzzle speed, m/s |
| `m_fInherit` | `float` | 1 | Share of the aircraft's velocity the round starts with |
| `m_fDrag` | `float` | 0 | Air drag: deceleration = drag x speed squared, per metre |
| `m_fGravity` | `float` | 9.81 | Gravity, m/s2 |
| `m_fMaxTime` | `float` | 4 | Longest flight looked at, seconds |
| `m_fStep` | `float` | 0.04 | Integration step, seconds |
| `m_fMaxRange` | `float` | 4000 | The round is not followed past this range, metres |
| `m_fFreeRange` | `float` | 1000 | With no impact: the pipper sits on the round's path at this range, metres |
| `m_fArcRange` | `float` | 4000 | Range of the arc's full sweep, metres |
| `m_fArcSweep` | `float` | 270 | Full sweep of the range arc, degrees |
| `m_fRadius` | `float` | 1.1 | Range arc radius, degrees |
| `m_fGap` | `float` | 0.25 | Gap round the centre dot, degrees |
| `m_fDash` | `float` | 0.3 | Dash length of the cross, degrees |

<details><summary>Script functions</summary>

- `bool GetImpact(out vector impact)`: Last computed impact point (world) and whether there was one, for tests
- `vector GunDir(IEntity owner)`: World direction of the gun line
- `bool Solve(IEntity owner, vector velocity, out vector point)`: Flies a round from the muzzle; true with the impact point when it meets the ground or an object in time, otherwise false with the point on its path at m_fFreeRange (or its last point)
- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDAccelCaret

`class R3D_HUDAccelCaret` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c:196](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c#L196)

Acceleration caret (Su-25): a short line fixed to the glass with a tick at its middle and a small triangle on it, right of the tick when the aircraft speeds up along its nose, left when it slows down

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vPos` | `vector` | -6.8 4.7 0 | Left end of the line on the glass: degrees right of and above the boresight |
| `m_fLength` | `float` | 2.3 | Line length, degrees |
| `m_fFullScale` | `float` | 5 | Acceleration at either end, m/s2 |
| `m_fSize` | `float` | 0.3 | Triangle size, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDClimbArc

`class R3D_HUDClimbArc` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c:231](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c#L231)

Climb arc (Su-25): an arc right of a centre, climb rates in m/s along it (level at its middle, climbs above), a caret at the present rate and the rate boxed beside it

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vCentre` | `vector` | 4.3 2.5 0 | Centre of the arc: degrees right of and above the boresight |
| `m_fRadius` | `float` | 2.7 | Arc radius, degrees |
| `m_fRange` | `float` | 30 | Climb rate at either end of the arc, m/s |
| `m_fSweep` | `float` | 55 | Arc half sweep from level, degrees of angle |
| `m_fTickStep` | `float` | 5 | Rate between ticks, m/s |
| `m_vBox` | `vector` | 8.6 2.4 0 | Centre of the boxed readout: degrees right of and above the boresight |
| `m_fTextSize` | `float` | 0.9 | Text height, degrees |
| `m_fSize` | `float` | 1 | Scale of the symbol's own marks (ticks, carets, bars, box margins) |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDPitchSpine

`class R3D_HUDPitchSpine` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c:311](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c#L311)

Pitch scale on a spine (Su-25): pitch compressed onto a vertical spine fixed to the glass, labelled every m_fLabelStep degrees on its left; the horizon a dashed line from the spine, and rungs (two short bars with a notch, pointing to the horizon) at the labelled angles. The horizon and the rungs turn with the bank about the spine.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fSpineX` | `float` | -2.4 | Spine, degrees right of the boresight |
| `m_fTop` | `float` | 5.7 | Top of the spine, degrees above the boresight |
| `m_fBottom` | `float` | -2.5 | Bottom of the spine, degrees above the boresight |
| `m_fDatum` | `float` | 2.2 | Where the present pitch sits on the spine, degrees above the boresight |
| `m_fScale` | `float` | 0.215 | Degrees of glass per degree of pitch |
| `m_fLabelStep` | `float` | 10 | Degrees of pitch between labels and rungs |
| `m_fHorizon` | `float` | 6 | Length of the dashed horizon from the spine, degrees |
| `m_fTextSize` | `float` | 0.9 | Text height, degrees |
| `m_fSize` | `float` | 1 | Scale of the symbol's own marks (ticks, carets, bars, box margins) |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDVerticalScale

`class R3D_HUDVerticalScale` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c:403](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c#L403)

Vertical scale fixed to the glass (Su-25 range scale): numbered ticks on the left of a line, a hollow arrow on its right pointing at the present value of a flight data field; nothing while the field has no value

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sField` | `string` | AIMRNG_KM | Flight data field |
| `m_fMin` | `float` | 0 | Value at the bottom |
| `m_fMax` | `float` | 8 | Value at the top |
| `m_vBottom` | `vector` | -4.8 -8.2 0 | Bottom of the line: degrees right of and above the boresight |
| `m_fLength` | `float` | 7.3 | Line length, degrees |
| `m_fTickStep` | `float` | 1 | Value between ticks |
| `m_fLabelStep` | `float` | 2 | Value between labels |
| `m_fTextSize` | `float` | 0.8 | Text height, degrees |
| `m_bAlways` | `bool` | 1 | Draw the scale while the field has no value (the arrow only then hidden) |
| `m_fSize` | `float` | 1 | Scale of the symbol's own marks (ticks, carets, bars, box margins) |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDAltitudeM

`class R3D_HUDAltitudeM` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c:473](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDGunPipper.c#L473)

Altitude in metres (Su-25): radar altitude with a suffix (Cyrillic Р) while it is below m_fRadarBelow, barometric altitude above

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vPos` | `vector` | 8.2 5.9 0 | Position on the glass: degrees right of and above the boresight |
| `m_fRadarBelow` | `float` | 1500 | Radar altitude is shown below this height above the ground, metres (0: never) |
| `m_sRadarSuffix` | `string` | Р | Suffix of the radar altitude |
| `m_iAlign` | `int` | 1 | Alignment on the position |
| `m_fTextSize` | `float` | 1.1 | Text height, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDLaserMark

`class R3D_HUDLaserMark` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDLaserMark.c:7](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDLaserMark.c#L7)

Aiming mark of the aircraft's laser designator (R3D_LaserDesignatorComponent). Laser off: a small open diamond where the designator's boresight line meets the world, the point a laser-homing missile fired now would be sent to (drawn with its corners only while nothing is in range). Laser on: the diamond with a dot rides the held spot, with the range to it and m_sLabel beneath; it flashes when the spot nears the gimbal limits.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fSize` | `float` | 0.35 | Half size of the diamond, degrees |
| `m_fTextSize` | `float` | 0.5 | Text size, degrees |
| `m_sLabel` | `string` | ЛД | Label shown while the laser is on |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDSymbol

`class R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:5](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L5)

One HUD symbol. Subclasses draw themselves with the R3D_HUDDraw context; sizes and positions are in degrees (see R3D_HUDDraw), so a symbol keeps its angular size wherever the head is.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_bEnabled` | `bool` | 1 | Drawn |

## R3D_HUDBoresight

`class R3D_HUDBoresight` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:16](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L16)

Boresight (waterline): where the aircraft's nose points, fixed to the glass

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fHalfWidth` | `float` | 1.4 | Half width, degrees |
| `m_fDepth` | `float` | 0.5 | Depth of the W, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDHorizon

`class R3D_HUDHorizon` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:37](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L37)

Horizon line, conformal: lies on the true horizon, with a gap in the middle

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fHalfLength` | `float` | 13 | Half length, degrees of heading either side (by default to just past the speed and altitude dials, as on the C-130J) |
| `m_fGap` | `float` | 2.5 | Half gap in the middle, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDPitchLadder

`class R3D_HUDPitchLadder` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:70](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L70)

Pitch ladder, conformal: a bar every step degrees above (solid) and below (dashed) the horizon, end ticks pointing to the horizon and the angle at each end

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fStep` | `float` | 5 | Degrees between bars |
| `m_fRange` | `float` | 25 | Bars drawn this many degrees either side of the current pitch |
| `m_fGap` | `float` | 2.5 | Half gap in the middle of a bar, degrees |
| `m_fHalfLength` | `float` | 6 | Half length of a bar, degrees |
| `m_fTick` | `float` | 0.8 | End tick, degrees |
| `m_fTextSize` | `float` | 1 | Text height, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDFlightPath

`class R3D_HUDFlightPath` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:142](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L142)

Flight path vector: where the aircraft is going (its velocity), conformal; at the boresight when slow

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fRadius` | `float` | 0.6 | Circle radius, degrees |
| `m_fWing` | `float` | 1.2 | Wing length, degrees |
| `m_fTail` | `float` | 0.7 | Tail length, degrees |
| `m_fMinSpeed` | `float` | 5 | Below this speed (m/s) the symbol sits on the boresight |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDHeadingTape

`class R3D_HUDHeadingTape` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:173](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L173)

Heading tape fixed to the glass above the boresight: ticks every 5 degrees of heading, two digit labels every 10 (30 = 300), and the current heading boxed above the middle with a pointer

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_fElevation` | `float` | 9 | Height of the tape above the boresight, degrees |
| `m_fHalfWidth` | `float` | 7 | Half width of the tape, degrees |
| `m_fScale` | `float` | 0.25 | Degrees of glass per degree of heading |
| `m_fMajorTick` | `float` | 0.5 | Major tick (every 10 degrees), degrees |
| `m_fMinorTick` | `float` | 0.25 | Minor tick (every 5 degrees), degrees |
| `m_fTextSize` | `float` | 0.9 | Text height, degrees |
| `m_bBox` | `bool` | 1 | The current heading boxed above the tape (C-130J); off: only the pointer under it |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDDial

`class R3D_HUDDial` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:241](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L241)

Round dial fixed to the glass (C-130J style airspeed and altitude): a ring of ten dots, a needle that goes once round per m_fPerRev of the value (from the top, clockwise), the value in the middle

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sField` | `string` | ALT | Flight data field (see R3D_AircraftFlightData.FieldValue): ALT feet, IAS knots, ... |
| `m_fPerRev` | `float` | 1000 | Value for one turn of the needle |
| `m_fRound` | `float` | 10 | The middle readout is rounded to this step (altitude 10 ft); 1 for whole numbers |
| `m_vCentre` | `vector` | 12 3.2 0 | Centre on the glass: degrees right of and above the boresight |
| `m_fRadius` | `float` | 1.9 | Radius of the ring of dots, degrees |
| `m_fTextSize` | `float` | 1 | Text height of the readout, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDVerticalSpeedArc

`class R3D_HUDVerticalSpeedArc` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:288](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L288)

Vertical speed arc beside a dial (C-130J: left of the altimeter): marks for 0 and 1, 2, 3 thousand feet a minute up and down, and a caret at the present vertical speed

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vCentre` | `vector` | 12 3.2 0 | Centre of the arc (the dial's centre): degrees right of and above the boresight |
| `m_fRadius` | `float` | 2.9 | Arc radius, degrees |
| `m_fRange` | `float` | 3000 | Feet a minute at either end of the arc |
| `m_fSweep` | `float` | 70 | Arc half sweep from level (left of the centre), degrees of angle |
| `m_fTextSize` | `float` | 0.7 | Text height, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDReadout

`class R3D_HUDReadout` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:345](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L345)

One line of text fixed to the glass: a prefix, a flight data field and a suffix ("G 279", "1.0g")

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_sField` | `string` | GS | Flight data field (see R3D_AircraftFlightData.FieldValue); empty: the prefix and suffix only (a fixed label) |
| `m_iDecimals` | `int` | 0 | Decimals |
| `m_sPrefix` | `string` |  | Text before the value |
| `m_sSuffix` | `string` |  | Text after the value |
| `m_vPos` | `vector` | -12 -5 0 | Position on the glass: degrees right of and above the boresight |
| `m_iAlign` | `int` | 0 | Alignment on the position |
| `m_fTextSize` | `float` | 1 | Text height, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDTerrainWarning

`class R3D_HUDTerrainWarning` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:382](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L382)

Terrain warning from R3D_TerrainAwarenessComponent (vehicle signal TAWSState): PULL UP blinking under a large X across the boresight (the break-away cue), FLY UP the same while the automatic fly-up flies, TERRAIN or SINK RATE as a steady caution. Nothing when the aircraft has no terrain awareness system.

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vPos` | `vector` | 0 -3.5 0 | Position of the text on the glass: degrees right of and above the boresight |
| `m_fTextSize` | `float` | 1.6 | Warning text height, degrees |
| `m_fCautionSize` | `float` | 1.1 | Caution text height, degrees |
| `m_fCross` | `float` | 5 | Half size of the break-away X, degrees (0: none) |
| `m_fBlinkRate` | `float` | 2 | Blinks a second |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>

## R3D_HUDWind

`class R3D_HUDWind` : `R3D_HUDSymbol` · [scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c:437](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/scripts/Game/Cockpit/HUD/R3D_HUDSymbols.c#L437)

Wind: an arrow showing which way the wind blows relative to the nose (up: tailwind, right: from the left) and its speed in knots under it

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `m_vPos` | `vector` | -12 -2.6 0 | Centre of the arrow on the glass: degrees right of and above the boresight |
| `m_fHalfLength` | `float` | 0.8 | Arrow half length, degrees |
| `m_fTextSize` | `float` | 0.9 | Text height, degrees |

<details><summary>Script functions</summary>

- `void Draw(R3D_HUDDraw d)`

</details>
