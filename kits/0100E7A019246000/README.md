# Library Of Ruina (`0100E7A019246000`)

## Status

- Unity 2021.3.19f1 IL2CPP, Nintendo SDK 15.3.2, NVN.
- Builds: 1.03 (`v262144`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Patches

- start-up order: the option data is stored without waiting for the splash screen: the title's callback reads the option data that EntryScene.Update stores only once the splash screen ended; on a phone the callback comes first, the method throws and the game stays on the opening movie's last picture.

## From the source profile (another app)

### Game version

- Update 1.03 (v262144). Other updates are not tested.

### Frame rate

- 60 fps (the movie, the story, the hub and the battles), as on the Switch.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 1.03 | `v0.5.1` | plays: the opening movie, the title, New Game and Continue, the prologue story, the Invitation hub, the first reception battle; 19 minutes with no crash |

### Quirks and known issues

- The opening movie plays at each start. Press A after a few seconds to skip it.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
