# Phoenotopia: Awakening (`01005E100A4F0000`)
<!-- games table row: sdk=3.8.0 | engine=Unity 5.6.5p2 IL2CPP, FMOD -->

Update 1.3.3 (v524288), the newest; the `.nup` carries the whole game in the update. SDK 3.8.0, Unity 5.6.5p2 (IL2CPP) on NVN, FMOD for sound. Modules `main`, `subsdk0` (the movie module) and `sdk`. The same Unity and SDK era as [INSIDE](../0100D2D009028000/README.md).

## Status

Current: plays on Turnip at 60 fps, the game's own pace (present interval 1). The profile offers no cap.

## Tested on

2026-12-12, Retroid Pocket 5 (Snapdragon 865, Adreno 650, 7.5 GiB, Android 13), 1.3.3 (`game build ID: 49FD30A3B6B16544`), firmware fonts in the app, started from the library on a new save:

| Driver | Result |
|---|---|
| Turnip R28 A650 Compat (Mesa 27.0.0-devel `22c08cc53b`) | 60 fps (frame p50 16.67 ms, p95 at most 18 ms a 300-frame window), 7 of 5,682 frames dropped, no crash in 102 s. Loads hold the game's main thread for 1.7 s at 3.4 s, 0.34 s at 15 s and 0.44 s at 58 s. Footprint peak 889 MiB, GPU memory 465 MiB, thermal status 0, no audio underrun |

## Builds

| Version | `main` | `subsdk0` | `sdk` |
|---|---|---|---|
| 1.3.3 (`v524288`) | `49fd30a3b6b16544a1e7244aee3a13a7` | `2d719facf18c89952daacc8e2c3a7980` | `0a9eabf878d3d81ce2e16458ffdc9a20` |

## What it needs

The survey's guess (`games/profile_guess.py`, on Linux), as INSIDE's. No code is cut and no run-time key is set.

| Setting | Why |
|---|---|
| `mem_reserve 0x100000000`, `mem_alias 0x10000000` | the survey's heap guess; not measured |
| `sys_resource 0x0`, `address_space 39` | from the NPDM |
| no `mem_used` | the rewritten modules take 54 MB, under the default 64 MB |
| no `depth_mode` | the game keeps near = −w, the default |

## Shaders

452 shaders (215 pixel, 225 vertex, 12 compute): Unity `Shader` objects in four serialized files under `Data/` (`shader_files.tsv`), read with `unityfs.py`'s Unity 5.6 layout, and 16 GLSLC outputs in `main`. All translate, and every module is valid for `spirv-val`. A full split took 2.2 s and a targeted one 0.8 s, with identical tables.

## Open

- The system driver (Vulkan 1.1 on this phone, so the readiness check stops it) and other phones.
- Tier B (10 minutes), later areas, the base game 1.0.0 and the updates between.
- Memory not measured.
