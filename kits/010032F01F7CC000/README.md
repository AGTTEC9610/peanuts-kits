# Five Nights at Freddy's: Help Wanted 2 (`010032F01F7CC000`)

## Status

- Unreal Engine, Nintendo SDK 17, NVN.
- Builds: 0.3 (`v131072`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update v131072.

### Frame rate

- 30 fps, the game's own rate.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | v131072 | `v0.5.1` | plays: the title, a new game, the first task, the hub, the save loaded after a restart |

### Quirks and known issues

- At the first start the game shows the Steel Wool EULA. Read it and press any button to agree; the game keeps your answer in its save.
- Motion controls (flicking a Joy-Con) are not available; the game's button controls work.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
