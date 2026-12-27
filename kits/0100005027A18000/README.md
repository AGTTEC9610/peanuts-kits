# Graveyard Keeper 2 (`0100005027A18000`)

## Status

- Unity 6000.3.9f1 IL2CPP, Nintendo SDK 21.4.4, NVN.
- Builds: 1.0.4 (`v262144`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `fps_target 60` and its frame-limit rows: left out, the game keeps its own frame rate.

## From the source profile (another app)

### Game version

- Update 1.0.4.

### Frame rate

- 60 fps (30 on Switch).

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 TB322FC (Snapdragon 8 Elite, Adreno 830, Android 16) | Adreno 830 | not recorded | 1.0.4 (v262144) | `v0.1.2` | playable |

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
