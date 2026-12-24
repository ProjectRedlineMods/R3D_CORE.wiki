# Joystick, throttle and pedals

R3D airplanes can be flown in Arma Reforger with a joystick, a throttle lever and pedals. They use the game's own joystick system, so all of its settings apply. It works in every aircraft built on R3D Core; an aircraft mod needs nothing extra.

## Setting it up

1. Plug everything in before you start the game.
2. **Settings > Controllers** lists the devices (up to four) and numbers them from 0. If you use a preset, keep the stick on 0 and the throttle on 1.
3. The game's presets for the **Logitech Extreme 3D Pro** and the **Saitek X56** already cover the airplane controls.
4. For any other device, bind the controls in **Settings > Joysticks**, category **Airplane**.
   - Bind both directions of pitch, roll and rudder.
   - **Throttle Lever** is for a lever that stays where you leave it. Bind the whole axis in *Advanced keybinding*, with multiplier 50 % and offset 100 %.
   - **Rudder** and **Steer** (nose wheel) are separate rows. Bind both to the same pedals or twist.

![Settings > Joysticks, category Airplane](images/Joystick_menu.png)

*Settings > Joysticks, category Airplane*

The lever takes the throttle when you move it by 2 %. While the autopilot flies it takes 15 %, and that ends the autopilot. For reverse, set the lever to idle and hold **Thrust Decrease** on the ground.

The preset table, trim and all other details are in Core's [docs/JOYSTICK.md](https://github.com/ProjectRedlineMods/R3D_CORE/blob/update/reforger-latest/docs/JOYSTICK.md).

## What has been tested

Tested on 24 December 2026 with **one virtual joystick** (a driver that acts like a joystick), not with real hardware:

| Works | Not tested yet |
| --- | --- |
| Binding the controls, dead zones, the throttle lever | Any real joystick, throttle or pedals |
| Holding the stick in one position | Two devices at the same time |
| A full A-10 flight: take-off, circuit, landing and stop | Trim on a hat switch |

## If a joystick disconnects in flight

The controls stay at the last stick position, and the keyboard only adds to it. In the test the stick did not work again within 12 seconds of coming back. **Restart the game** to get it back. This looks like the game's own behaviour, not something Core can change.
