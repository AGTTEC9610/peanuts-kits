# Piczle Lines DX 500 More Puzzles! (`01006960121A8002`)

## Status

- Unreal Engine 4.16, Nintendo SDK 9, NVN.
- Builds: 1.0 (`v0`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `tex_sparse_upload`: a sparse texture whose memory the game writes itself is uploaded here without a profile row.

## From the source profile (another app)

### Game version

- Base game 1.0.0 of the Piczle Lines DX Bundle (500 More Puzzles! shows v1.0 in its menu). Other updates are not tested.

### Frame rate

- 60 fps, as on the Switch.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 1.0.0 | `v0.5.1` | plays: the main menu, Play Puzzles, the tutorial puzzles by touch, a restart that keeps the save |

### Quirks and known issues

- None known.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
