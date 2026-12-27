# HARVESTELLA (`0100521017B2A000`)

## Status

- Unreal Engine, Nintendo SDK 13, NVN.
- Builds: 1.0.2 (`v131072`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `alias_writable`: here the switch `DM_ALIAS_WRITABLE`, an option of this profile that is recommended (on).

## From the source profile (another app)

### Game version

- Update 1.0.2 (`v131072`). Other updates were not tested.

### Frame rate

- 30 fps and 60 fps in all areas played so far, with dips in some scenes.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Thor (Snapdragon 8 Gen 2, Android 13) | Adreno 740 | Turnip (StevenMX V39, patched) | 1.0.2 | `v0.5.1` | plays: about 3 to 4 hours from a new save; the map sometimes misses its outlines |
| AYN Odin 2 Mini (Snapdragon 8 Gen 2) | Adreno 740 | Turnip (StevenMX V39, patched) | 1.0.2 | `v0.5.1` | plays: the title, a new save, the first area |
| AYN Odin 3 (Snapdragon 8 Elite) | Adreno 830 | Turnip (StevenMX V39, patched) | 1.0.2 | `v0.5.1` | plays: the title, a new save, the first area |

### Quirks and known issues

- The map sometimes renders incompletely: its markers show, but the outlines of the land are missing. Not fixed yet.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
