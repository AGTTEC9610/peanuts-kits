# Kingdom: New Lands (`0100BD9004AB6000`)

## Status

- Unity 2017.1.2p1 IL2CPP, Nintendo SDK 3.5.2, NVN.
- Builds: 1.3.1b (`v262144`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.3.1b.

### Frame rate

- 60 fps, as on Switch. Steady in the forest and at the camp, docked and handheld.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 1.3.1b (v262144) | `v0.5.1` | plays: the intro, the ride to the camp, day and night, rain, autosave and loading the save |

### Quirks and known issues

- Black bars above and below the picture are normal: the game is 16:9.
- The forest is very dark at night: this is the game's own lighting, as on the Switch.
- The game saves by itself (autosave). A port made without this profile crashes at every start after the first autosave: port the game again with nx2android v0.5.1 or later.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
