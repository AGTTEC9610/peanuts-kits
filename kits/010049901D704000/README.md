# Shin chan: Shiro and the Coal Town (`010049901D704000`)
<!-- games table row: sdk=15.3.2 | engine=Unity 2021.3.18f1 IL2CPP, FMOD -->

Update `v65536`, display version `1.0.1`, SDK 15.3.2, Unity 2021.3.18f1 IL2CPP with FMOD on NVN. Modules `main`, `subsdk0` (NintendoSDK_movie) and `sdk`. The update carries the whole game, so the `.nup` holds only the update's package.

## Status

Two short runs by the agent on a Galaxy Tab S9+ reached the title screen and the opening dialogue: one on the Qualcomm system driver and one on Turnip v26.3.0-R6-OneUI, each from a fresh shader cache. The author then played manually on the same device, on Turnip v26.3.0-R6-OneUI, for 15 minutes, past the tutorial and running around the map, with no issue. All runs used the game's own 30 fps; the profile has no frame-rate keys.

No crash or missing shader line was seen. The manual run logged two audio `[RED]` lines at 81 s, when the author switched to Bluetooth headphones; the host reopened the AAudio streams and the run continued.

| Run | Who | Driver | Played | fps average / 1% low | Frame time p50 / p95 / slowest | Frames / dropped | Memory footprint median / max |
|---|---|---|---|---|---|---|---|
| Short | agent | Qualcomm 676.1 | 1 min: language and voice settings, title, New Game, opening dialogue | 29.9 / 22 | 33.33 / 34.19 / 413.86 ms | 2,076 / 6 | 1,132 / 1,164 MiB |
| Short | agent | Turnip v26.3.0-R6-OneUI | 1 min: title, autosave load, opening dialogue | 29.8 / 26 | 33.34 / 33.98 / 418.82 ms | 2,381 / 10 | 1,748 / 1,801 MiB |
| Manual | author | Turnip v26.3.0-R6-OneUI | 15 min: past the tutorial, around the map | 30.0 / 26 | 33.34 / 34.45 / 370.55 ms | 27,550 / 60 | 1,929 / 2,086 MiB |
| Smoke recording | agent | Turnip v26.3.0-R6-OneUI | 2 min: fresh save, language and voice settings, title, New Game, opening dialogue | 29.9 / 24 | 33.34 / 34.01 / 307.02 ms | 3,881 / 11 | 1,745 / 1,766 MiB |

## Tested on

- Samsung Galaxy Tab S9+ (`SM-X810`, Snapdragon 8 Gen 2 / SM8550, Adreno 740, 12 GB, Android 16 / SDK 36), test app `dev.nxnative.android.peanutstest` (`0.1-bringup`). The short and manual runs used the app built from `dfa15b406144`; the smoke recording used `017c3d18e003`.
- Qualcomm system driver: Qualcomm Technologies Inc. Adreno Vulkan Driver 676.1 (`3df4c357f0`, `I515341007c`, `1769513954`), driver ID 8, Vulkan 1.3.128. Fresh cache; `temp/010049901D704000` was removed before the run. Evidence: `010049901D704000-system-system.log` and `keys-system-system.keys`.
- Turnip v26.3.0-R6-OneUI: Mesa 26.3.0-devel (`git-a995eaeda4`), driver ID 18, Vulkan 1.4.363, conformance 1.4.6.1. Fresh cache; the short run and the manual run used it. Evidence: `010049901D704000-turnip-oneui.log`, `010049901D704000-manual-191528.log`, `010049901D704000-smoke-head.log`, `keys-turnip-oneui.keys`, `keys-manual-turnip.keys`, `keys-smoke-head.keys`. The smoke recording's video is `010049901D704000-smoke-head.mp4`; its Android pointer-location overlay marks the presses.
- Every run logged `PN_BUILD_ID=6DF5E252B072BFCDA7479628C29FEF3300000000000000000000000000000000`, the shared firmware font path and `[nvn]` frame counts. The short runs used `DM_LANG=en-US` (English with Japanese voice); the manual and smoke runs used `DM_LANG=zh-Hans`. The short Turnip run loaded the autosave made by the short system run. The manual run's session report says 15 minutes, 30.0 fps average, 1% low 26 fps, 12 stutters, 6.4 W average, 1.6 Wh used and SoC peak 59 C.

## Builds

| Version | Package | Display version | Main NSO build ID | Other modules |
|---|---|---|---|---|
| `v65536` | `v65536` | 1.0.1 | `6df5e252b072bfcda7479628c29fef33` | `subsdk0=368f01d5cb42f06cd125dc739d036719`, `sdk=8618895246b420329b77746b960a66ab` |

The update carries the whole game; only the update package is in the `.nup`.

## Shaders

7,119 shaders from the split: 3,528 vertex, 3,532 pixel, 56 compute and 3 geometry; 7,108 from Unity's Shader and ComputeShader objects in the UnityFS bundles under `Data/`, 11 are the player's GLSLC outputs in `main`. 3,534 variation pairs. The split reported no `[RED]` line.

`shader_files.tsv` lists the 198 of 9,058 RomFS files that hold shaders. The full split took 24 s and the targeted split 9 s; their `shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv` matched the profile byte for byte. The Android shader library holds all 7,119 shaders (56/56 compute, 3/3 geometry, 3,532/3,532 pixel, 3,528/3,528 vertex); `modules 8398, every one valid for spirv-val --target-env vulkan1.3`. The library is 34.6 MB and the pack 163.0 MiB.

## Memory

The memory keys are still guesses, not measured with a heap check: a 5 GB guest block with a 4.375 GB alias region (`mem_reserve 0x140000000`, `mem_alias 0x118000000`, from the survey), `mem_stack 0x10000000` and a 1 GB application pool (`app_pool 0x40000000`) to leave room in the alias region for the engine's own address regions. The NPDM declares 16 MB of system resource (`sys_resource 0x1000000`) and a 39-bit address space. Both drivers and the manual run booted with these values.

The log footprints (median / max) are 1,132 / 1,164 MiB on the system driver, 1,748 / 1,801 MiB on the short Turnip run, 1,929 / 2,086 MiB on the manual Turnip run and 1,745 / 1,766 MiB on the smoke recording. These are not measured profile values.

## Open

- The profile offers no frame-rate caps and no game speed was measured; all runs used the game's own 30 fps (present interval 2). A 60 fps mode was not tested.
- No `smoke.tsv` yet: the fresh-save smoke recording's video and log are with the PR for the maintainers to write the boot route. The route is missing from this profile.
- The memory keys are guesses; a heap check was not run.
- The manual run was on Turnip v26.3.0-R6-OneUI only. Other Turnip builds, a 10-minute system-driver run and languages other than English and Simplified Chinese were not tested.
- The profile states `baseline 3` and was re-tested by the author manually on the Tab S9+ with a current-dev build (fresh pack build): the game ran well at its native 30 fps. Higher frame rates were not tested.
