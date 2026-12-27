# Tales of Berseria Remastered (`0100C2801F22C000`)

## Status

- Unity 2022.3.62f1 IL2CPP, Nintendo SDK 19.3.11, NVN.
- Builds: 1.0.5 (`v262144`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Patches

- Unity 2022 render queue: 127 wait-flag loads become load-acquires: the reader and the writer of Unity's threaded command stream each publish with a store-release and then read the other's wait flag with a plain load, which can run before the store on ARMv8: the wake is missed and the opening stops on a white screen; the same handshake as Unity 2018's, which the rewriter's own rule covers.

## From the source profile (another app)

### Game version

- Update 1.0.5 (`v262144`). Its main module is the same build as the Asia release's (`01003FD01F22E000`), so the Asia profile's `patches.py` fix for the opening white-screen freeze applies to it too (patches go by module build). Other updates were not tested.

### Frame rate

- 60 fps on AYN Odin 3; 30 fps on AYN Odin 2 Mini and AYN Thor.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Thor (Snapdragon 8 Gen 2, Android 13) | Adreno 740 | Turnip (StevenMX V39, patched) | 1.0.5 | `v0.5.1` | plays: the title, a new save, the first area (about 1 hour in all) |
| AYN Odin 2 Mini (Snapdragon 8 Gen 2) | Adreno 740 | Turnip (StevenMX V39, patched) | 1.0.5 | `v0.5.1` | plays: the title, a new save, the first area |
| AYN Odin 3 (Snapdragon 8 Elite) | Adreno 830 | Turnip (StevenMX V39, patched) | 1.0.5 | `v0.5.1` | plays: the title, a new save, the first area |

### Quirks and known issues

- None known.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
