# Multiplayer

R3D aircraft work the same in single player and on a dedicated server. This page explains who decides what, so that your own components and scripts stay correct in multiplayer.

## Who owns the aircraft

- **Parked, or flown by AI or the autopilot:** the server simulates it.
- **Flown by a player:** the pilot's machine simulates it (like any vanilla vehicle), and the server and the other clients follow.
- `R3D_NwkPlaneMovementComponent` sends the aircraft's position and motion from whoever simulates it. A parked aircraft sends a slow heartbeat instead of 20 updates a second. Each update is 56 bytes (rotation as a quaternion); parachutes and cargo use the same component.
- An aircraft spawned in flight has its engines running on every machine from the start, so a client that takes over flying it has thrust at once.

## Who decides

| Kind of state | Where it is decided | How others see it |
| --- | --- | --- |
| Engines on/off, power, APU, gear, ramp, seats, jump lights, signals from actions | the **server** (actions call `Rpc_Server_*` on the controller, or act in `PerformAction` on the server) | replicated signals and properties |
| Flying: controls, thrust, wings, engines spooling | the machine that **simulates** the aircraft | movement sync; engines follow the pilot's shared throttle |
| Autopilot commands | the **authority** (server, or the single-player game) | replicated; the simulating machine flies them |
| Weight | every machine, from replicated state (supplies, fuel, cargo, seats) | nothing extra is sent |
| HUD, MFDs, prop blur, pilot hand animation | **each player's own machine**, from replicated state | not replicated; nothing runs on a dedicated server |
| Terrain warnings and automatic fly-up | each machine with a player aboard, and the machine that **simulates** the aircraft (the fly-up flies there, which can be the server) | warning signals are local, not replicated |
| Weapon rack slots (racks with more than 8 slots) | the **server**; `R3D_RackSlotSyncComponent` sends the slot layout | clients correct a wrong slot within about 2 s |
| Ejection, parachute cut-away | the **server** decides; the occupant's machine flies the parachute | replicated |
| Supply flights, air drops, air missions | the **server** only | the aircraft replicates like any other; mission entities replicate nothing |
| Paratroop jumps, airdrops, cargo loading | the **server** | the server spawns or moves the entities; what is in the cargo slot reaches every machine through `R3D_AircraftCargoComponent` (a slot attachment alone stays on the machine that made it) |

## Rules for your own code

- **Authority checks:** use `!rplComponent.IsProxy()` (or `Replication.IsServer()` for server-only work), not `IsMaster()`. Once a client flies the aircraft the server is no longer its master, but it is still the authority for commands.
- **Change state on the server, read it everywhere.** An action that changes something should do it on the server and let it replicate; drawing and sound should read replicated state locally.
- **Visual-only components** should do nothing on a dedicated server: it has no screen.
- **Physics on another machine:** a body handed to another machine (e.g. a canopy given to the jumper's machine) can arrive asleep, and `EOnSimulate` doesn't run for a sleeping body. Wake it from `EOnFrame`.

## Streaming

The server only sends each client the entities near that player. An aircraft flown by the server (AI, autopilot) can move far from where its passengers' cameras were, and would stream out of their game, taking their seat with it. Core keeps an aircraft **always streamed to every player seated in it** (`R3D_NwkPlaneMovementComponent`), and lets go when they leave.

Streaming follows where the server's replication scheduler thinks an entity is. The engine updates that position itself only for its own movement components. Core's flight model is a script component, so on the server `R3D_NwkPlaneMovementComponent` reports every 20 m the aircraft moves (`RplComponent.ForceNodeMovement`). Without that report, a flying aircraft stayed "at" its spawn point, and players on the ground never saw it pass. An aircraft streams in to a player about 1.1 km away and out again about 1.1 km past.

The first aircraft to stream in to a player loads its meshes and materials in one frame. Register yours with `R3D_Preload` so this happens on the loading screen instead; see [[Aircraft Setup: Preloading|Aircraft-Setup#preloading-no-hitch-when-the-aircraft-first-appears]].

## Testing

Test on a local dedicated server with a client on the same PC:

1. Start the dedicated server with your scenario.
2. Connect a client.
3. Check as the pilot, as a passenger while the AI or the autopilot flies, and as a jumper.

Watch both machines' logs. Things that only show up in multiplayer:
- a seat or an entity disappearing on the client;
- a state change made on the client that never reaches the server;
- an effect that plays on the server but not on the clients.
