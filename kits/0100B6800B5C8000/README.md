# Graveyard Keeper (`0100B6800B5C8000`)

## Status

- Unity 2018.3.6f1 IL2CPP, Nintendo SDK 7.3.2, NVN.
- Builds: 1.0.0.4633 (`v393216`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.3.10 (shown in game as ver. 1.310).

### Frame rate

- 60 fps (30 on Switch), at the right game speed. Steady in the village, docked and handheld.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 1.3.10 (v393216) | `v0.5.1` | plays: the title, a new game, the intro, the house, the village, the first tutorial tasks |

### Quirks and known issues

- Black bars above and below the picture are normal: the game is 16:9, and its cutscenes add wider bars of their own.
- Rooms are drawn on black, as on the Switch.
- The HUD comes in step by step during the tutorial; an empty screen corner at the start is not a bug.
- The game saves when you sleep in your bed. In the first tutorial steps the bed answers "Can't do that right now.", so there is no save slot yet; a save slot was not tested.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
