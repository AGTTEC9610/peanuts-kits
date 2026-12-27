# BLAZBLUE CENTRALFICTION Special Edition (`0100EE800C93E000`)

## Status

- Engine not recorded, Nintendo SDK 5.5.0, NVN.
- Builds: 1.0.1 (`v65536`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.0.1 (`v65536`), the base game with its update NSP. Other updates were not tested.

### Frame rate

- 60 fps, as on the Switch: menus, movies and battles hold 60 fps with no dropped frames on the tested device.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 1.0.1 | `v0.5.0` | plays: the opening movie, the title, the menus, Tutorial Mode, Training Mode, 30 minutes of Arcade Mode and its story scenes |

### Quirks and known issues

- The game draws at 1280x720 in docked and handheld mode, as on the Switch; the app scales it to the screen.
- Online play (Network) was not tested.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
