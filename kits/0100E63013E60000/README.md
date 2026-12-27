# ASTRONEER (`0100E63013E60000`)

## Status

- Unreal Engine 4, Nintendo SDK 11.4.3, NVN.
- Builds: 1.45.1.0 (`v2359296`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.45.1 (`v2359296`). The base game alone was not tried.

### Frame rate

- 30 fps (as on Switch) handheld and docked, with the GPU at about 21–28 ms of work a frame handheld and 20–31 ms docked.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| POCO F8 Pro (2510DPC44G) | Adreno 830 | system (0800.75.1) | 1.45.1 | `v0.5.0` | plays: the title, a new game, the landing and the first planet with sound; one 44-minute session, half handheld and half docked, no crash |

### Quirks and known issues

- The log shows `audren: a second renderer (the host drives only one)`; the game's music and sounds play.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
