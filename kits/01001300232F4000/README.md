# OCTOPATH TRAVELER 0 (Asian version) (`01001300232F4000`)

## Status

- Unreal Engine 5, Nintendo SDK 19.0.0, NVN.
- Builds: 1.0.4 (`v262144`), 1.0.5 (`v327680`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `fps_target 60` and its frame-limit rows: left out, the game keeps its own frame rate.
- `tex_dyn_slots`: the translation here handles dynamically indexed texture slots without a profile row.
- `patches.py` and `ue_malloc.tsv`: not needed; the rewriter finds Unreal's allocator by itself.

## From the source profile (another app)

### Game version

- Updates 1.0.4 (v262144) and 1.0.5 (v327680).
- The Chinese and Korean release.

### Frame rate

- 60 fps.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Xiaomi 23117RK66C (Android 16) | not recorded | not recorded | 1.0.5 (v327680) | `v0.4.0` | playable |
| OPPO Find X9 Ultra PMA110 (Android 17) | Adreno 840 | Turnip Mesa 27.0.0-devel (git-2648b2059f) | 1.0.4 (v262144) | `242fed9` | character creation and the opening village and cathedral scenes in Simplified Chinese |

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
