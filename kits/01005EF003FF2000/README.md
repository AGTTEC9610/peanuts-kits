# Kingdom Two Crowns (`01005EF003FF2000`)

## Status

- Unity 6000.0.66f2 IL2CPP, Nintendo SDK 21.4.11, NVN.
- Builds: 2.4.3 (`v2359296`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 2.4.3 (shown in game as 2.4.3 (R23531)), with the DLC.

### Frame rate

- 60 fps, as on Switch. Steady by day and at night, docked and handheld.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 2.4.3 (v2359296) | `v0.5.1` | plays: the menus, the campaign selector with the DLC, a new campaign, the ride to the camp, day and night, saving and resuming after a restart |

### Quirks and known issues

- At each start the game shows a PlayFab cross-platform save prompt. Choose SKIP (move with the left stick). The online save login was not tested.
- After the prompt the game may show an advert for a DLC: press B to close it.
- Black bars above and below the picture are normal: the game is 16:9.
- The forest is very dark at night: this is the game's own lighting, as on the Switch.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
