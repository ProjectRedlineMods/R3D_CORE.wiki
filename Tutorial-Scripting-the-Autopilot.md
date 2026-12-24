# Tutorial: Scripting the Autopilot

`R3D_AutopilotComponent` flies an R3D aircraft the way a pilot would, through the same stick, pedal and throttle inputs. Missions, game modes and AI use it to fly aircraft with nobody at the controls: hold a heading, follow a route, orbit a point, or land on a runway.

It is driven from script; there is no player key for it. Every function and setting: [Reference: Aircraft Systems](Reference-Aircraft-Systems#r3d_autopilotcomponent).

![An An-12B in flight, flown by the autopilot](images/AN12B_air_rear.png)

*An An-12B in flight, flown by the autopilot*

## Setup

Add `R3D_AutopilotComponent` to the aircraft. Its defaults suit a transport aircraft; the settings to check first are the cruise and approach speeds, the largest bank angle, and the landing settings (final approach length, flare, touchdown). Its landing speeds scale with the aircraft's physics mass (heavier lands faster), so a mass that follows the load (`R3D_AircraftMassComponent`) gives better landings.

**Check the control signs first.** The autopilot moves the stick through `ADM_AirplaneInput`, so it must know which way your controls work: `m_iPullSign` (the elevator input that raises the nose), `m_iRollRightSign` and `m_iYawRightSign`, each 1 or −1. The C-130 needs `m_iPullSign −1` (the default is 1); `R3D_TerrainAwarenessComponent` has the same pull sign setting. With a wrong sign it flies into the ground.

## Who flies

- **Commands are given on the authority**: the server in multiplayer, or the game in single player. `IsAuthority()` tells you whether you can give them here. The commands replicate.
- **The machine that simulates the aircraft flies it**: the server for an aircraft with no player pilot, otherwise the pilot's machine.
- **A player in a pilot seat takes over.** While they have the controls the autopilot leaves them alone, and picks up again when they leave.
- **Terrain awareness wins.** If the aircraft has `R3D_TerrainAwarenessComponent`, its automatic fly-up still overrides the stick.

## Modes

| Mode | Call | Flies |
| --- | --- | --- |
| HOLD | `EngageHold(heading, altitude, speedKmh)` | a heading at an altitude above sea level |
| ROUTE | `EngageRoute(points, speedKmh, loop)` | through points (x, altitude, z); then loops, or orbits the last point |
| ORBIT | `EngageOrbit(centre, radius, right, altitude, speedKmh)` | circles a point |
| LAND | `EngageLanding(threshold, heading, length)` | to the final approach, down the glide path, flare, touchdown, stop; then disengages with the parking brake on |

A speed of 0 keeps the speed already set (the cruise speed if none was). `SetTargets(altitude, speedKmh)` changes the altitude and speed of whatever is being flown, except that a route takes its altitude from each point; `Disengage()` lets go.

Over high ground it climbs above the commanded altitude to keep clear of the terrain ahead (`GetWantedAltitude()`, `GetTerrainFloor()`).

## Examples

All on the server (or in single player).

**Start a flight already in the air** (engines running, gear up), then fly a route:

```c
R3D_AutopilotComponent ap = R3D_AutopilotComponent.Cast(aircraft.FindComponent(R3D_AutopilotComponent));
if (!ap || !ap.IsAuthority())
    return;

ap.HotStart(300);                 // 300 km/h, straight ahead, then holds the heading and altitude

array<vector> route = {
    Vector(4000, 600, 6000),      // x, altitude above sea level, z
    Vector(9000, 600, 6500),
    Vector(9500, 400, 2000)
};
ap.EngageRoute(route, 320, false); // orbits the last point when done
```

**Circle a drop zone** clockwise at 400 m:

```c
ap.EngageOrbit(dropZone, 1500, true, 400, 280);
```

**Land:**

```c
// threshold: start of the usable runway on its centreline (y = runway elevation; 0 or less: the ground there)
ap.EngageLanding(threshold, 75, 2400);   // landing heading 75°, 2400 m usable
```

## Landings in detail

The landing works out whether it can stop on the runway (`PredictStop`), from the touchdown speed, the brakes and reverse thrust, and the aircraft's weight.

- It **goes around** and tries again if it is off the centreline, still too high past the threshold, unstable (below the glide path or near the stall), or would not stop on the runway. `GetGoArounds()` counts the attempts and `GetGoAroundReason()` gives the reason for the last one.
- After a set number of attempts it **gives up** and circles the airfield (`IsLandingAborted()`).
- On a short runway it flies an **assault landing** (steeper and slower, `IsAssaultLanding()`).

Follow it with `GetLandPhase()` (ENTRY, FINAL, FLARE, ROLLOUT, STOPPED, or GOAROUND) and `GetRunwayPosition(along, off)`.

> The landing state (`GetLandPhase`, `GetRunwayPosition`, `GetPredictedStop`, `GetGoArounds`) and the terrain getters (`GetWantedAltitude`, `GetTerrainFloor`) are worked out on the machine **flying** the aircraft. Read them there: on the server that is only true while no player is flying it.

## Tips

- Give routes enough room: `TurnRadius(speedKmh)` is the radius of its tightest level turn.
- Altitudes are **above sea level**, not above ground.
- Read the state with `GetMode()`, `IsEngaged()` and `GetRouteIndex()`, for mission logic such as "when it reaches point 2, open the ramp".
