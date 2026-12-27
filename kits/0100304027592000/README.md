# Urban Jungle (`0100304027592000`)

## Status

- Unity 6000.0.59f2 IL2CPP, Nintendo SDK 20.5.19, NVN.
- Builds: 1.0.1 (`v65536`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.0.1 (v65536) with the Brother's Wedding Story DLC. The base game alone was not tested.

### Frame rate

- 60 fps on the AYN Thor. The GPU needs about 8 ms a frame and the game takes about one CPU core.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Thor (Android 13) | Adreno 740 | Mesa Turnip Gen8 V39-patched (`--vulkan-driver`) | 1.0.1 | `v0.5.1` | plays: the opening, the whole first chapter, the start of the second, save and load |

### Quirks and known issues

- The DLC is in the game's menu from the start and opens after chapter 3, as the game itself says.
- The symbols with an L or R below a small arrow mean pressing the stick (L3: new plants, R3: next chapter).
- The game saves by itself at certain points. A coin earned just before the app was killed was gone after the restart.
- Not tested: the second chapter past its start, the later ones, the DLC's story, the creative mode, docked mode and the on-screen gamepad.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
