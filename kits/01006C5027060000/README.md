# Magical Girl Witch Trials (`01006C5027060000`)

## Status

- Unity 6000.0.72f1 IL2CPP, Nintendo SDK 21.4.7, NVN.
- Builds: 2.0.1b (`v65536`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update `2.0.1b` (`v65536`), Chinese Traditional release (`01006C5027060000`).
- Checked with `v65536` (`android.tsv`).

### Frame rate

- 60 fps (docked 1080p on Xiaomi Redmi K60 / Adreno 730: steady `frame time p50 16.64–16.65 ms`, `GPU p50 3.54–4.78 ms` after initial loading).

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Xiaomi Redmi K60 (23013PC75G, Snapdragon 8+ Gen 1, Android 15) | Adreno 730 | Qualcomm 512.615.95 | 2.0.1b (`v65536`) | `v0.5.1` (`c92ab56`) | playable: title, New Game, Chapter 1 story, Traditional Chinese text (`--shared-font`), History/Smartphone menus, Slot 1 manual save → cold restart → Load Game back to saved line; 60 fps, 0 underruns, 0 `[RED]` |
| AYN Thor (Snapdragon 8 Gen 2, Android 13) | Adreno 740 | system | 2.0.1b (`v65536`) | earlier | boot, title, early story at 60 fps (21,000 frames, 0 `[RED]`) |

### Quirks and known issues

- Later chapters, witch trials, MP4 video playback through `subsdk0`, touch input, and non-Adreno GPUs have not been tested yet.

### Porting notes

Unity 6000.0.72f1 IL2CPP with FMOD on NVN, SDK 21.4.7; modules `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`.

- **Addressables shaders**: 644 UnityFS bundles under `Data/StreamingAssets/aa/Switch` carry Unity 6 Shader type trees (`2,421` split shaders, `2,425` translated SPIR-V shaders).
- **Memory layout**: NPDM declares 16 MB of system resource (`sys_resource 0x1000000`) with no heap (`mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` in `game.tsv`), matching Unity 6 virtual address memory expectations.
- **Textures**: uses BC1 (`0x42`) and BC3 (`0x44`) packaged textures (`requires bcn` in `android.tsv`).

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
