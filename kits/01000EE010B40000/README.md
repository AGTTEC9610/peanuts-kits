# Piczle Cross Adventure (`01000EE010B40000`)

## Status

- Unreal Engine 4, Nintendo SDK 8, NVN.
- Builds: 1.0.1 (`v65536`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.0.1.

### Frame rate

- 30 fps: the game presents every second vsync (its own present interval); frame times stay near 2 ms of GPU work, so the device is not the limit.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | 1.0.1 (v65536) | `v0.5.1` | plays: the title, a puzzle solved with buttons, the save loaded after a restart |

### Quirks and known issues

- None known.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
