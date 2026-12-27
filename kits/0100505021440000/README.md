# DRAGON QUEST VII Reimagined (Asian version) (`0100505021440000`)

## Status

- Unreal Engine 4.27, Nintendo SDK 19.3.1, NVN.
- Builds: 1.1.0 (`v65536`), 1.2.0 (`v131072`). The preparation takes these versions only.
- Reported there as **experimental**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `fps_target 60` and its frame-limit rows: left out, the game keeps its own frame rate.
- `patches.py` and `ue_malloc.tsv`: not needed; the rewriter finds Unreal's allocator by itself.

## From the source profile (another app)

### Game version

- Updates 1.1.0 (v65536) and 1.2.0 (v131072), the Asian (Korean / Chinese) release. The JP/WW release has its own profile for the Mac (`0100A9D01C446000`), which the shader split, the allocator cut and the memory layout here follow: its SDK and movie module builds are the same.

### Frame rate

- Up to 60 fps, with the frame-rate governor stepping between 60, 40 and 30. On the tested device handheld (1280x720) reaches 60 fps on the overworld and 40 in the village; docked (1920x1080) holds 30, at a higher SoC temperature. The game itself caps Unreal at 30 and asks for present interval 2; the profile lifts both (`fps_locks.tsv`). The operation mode is the pause menu's own setting, and it decides the render resolution.
- The GPU is asked for its high clocks while it is the limit (`DM_GPU_TURBO=auto`). Without that, a held frame rate lets the GPU governor lower the clock until the work fills the longer frame: measured at ~22 fps with a cool SoC, against 30 fps held once the clocks were asked for. A low temperature alongside a low frame rate is that downclocking, not headroom.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 TB321FU (Snapdragon 8 Gen 3, Android 16) | Adreno 750 | Turnip 26.2.3 | 1.1.0 (v65536) | `v0.5.0` | experimental: the title, a new game, the opening, the first village and its surroundings (walking, dialogue, battles), village transitions, the pause menu, an autosave and Continue from it |
| OPPO Find X9 Ultra PMA110 (Android 17) | Adreno 840 | Turnip Mesa 27.0.0-devel (git-2648b2059f) | 1.2.0 (v131072) | `6382410` | title, new adventure book, save writes, and the opening island scene |

### Quirks and known issues

- None known.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- Its shaders are the same 62,902 as those of the Japanese and western edition 1.2.0 (`0100A9D01C446000`), so the tables serve both versions here.
