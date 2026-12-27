# Tales of Berseria Remastered (Asian version) (`01003FD01F22E000`)

## Status

- Unity 2022.3.62f1 IL2CPP, Nintendo SDK 19.3.11, NVN.
- Builds: 1.0.5 (`v262144`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Patches

- Unity 2022 render queue: 127 wait-flag loads become load-acquires: the reader and the writer of Unity's threaded command stream each publish with a store-release and then read the other's wait flag with a plain load, which can run before the store on ARMv8: the wake is missed and the opening stops on a white screen; the same handshake as Unity 2018's, which the rewriter's own rule covers.

## From the source profile (another app)

### Game version

- Tested with the Asia release and update 1.0.5 (`v262144`). The opening-transition fix applies only to this build; other versions were not tested.

### Frame rate

- About 30 fps at 1920×1080 in the opening area on Xperia 1 V. No 60 fps override was used. Frame rate on OnePlus 15 was not measured.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Sony Xperia 1 V (XQ-DQ72, Android 13) | Adreno 740 | System | 1.0.5 (`v262144`) | `v0.5.0` | Passed the former white-screen transition; movement, camera and pause menu worked. The player reported about one hour without issues. |
| OnePlus 15 (Snapdragon 8 Elite Gen 5) | Adreno 840 | System | 1.0.5 (`v262144`) | `v0.5.0` | The player reported three hours of gameplay without issues. |

### Quirks and known issues

- Without the 1.0.5 patch, the opening can freeze on a white screen. The profile applies the fix automatically to the matching build.
- Full completion, cutscene skipping and other GPU families were not verified.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
