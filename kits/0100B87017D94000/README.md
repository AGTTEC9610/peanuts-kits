# SUPER BOMBERMAN R 2 (`0100B87017D94000`)
<!-- games table row: sdk=14.3.0 | engine=Unity 2020.3.36f1 IL2CPP, FMOD -->

Update 1.3.2 (`v393216`) over the base game. SDK 14.3.0 (`NintendoSDK_NVN-14_3_0`, `NintendoSDK_movie-14_3_0`, `NintendoSDK_libcurl-14_3_0`, `NintendoSDK_libz-14_3_0`, `NintendoSdk_nnSdk-14_3_0`). Unity 2020.3.36f1 IL2CPP with FMOD and NVN graphics. Modules `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Playable at native 60 fps on Android (Turnip and Qualcomm system driver) with 0 `[RED]` lines, 0 `UNIMPL` lines and 0 failed pipelines. Requires the `nn::friends` availability hooks in Peanuts Native (`engine/host/hle_friends.c`; without them, `nn::friends::EnsureBlockedUserListAvailable` aborts on `friend:u` with `Result 0xe15` ~29 s after boot).

## Tested on

Tested on **AYN Odin2 Portal** (Snapdragon 8 Gen 2 / Adreno 740, Android 13, 60 Hz panel) with update `1.3.2` (`v393216`, `main` `68878c9e795f000a25d8a6e3d786b484`):

| Run | GPU driver | Duration | FPS (avg / med / 1% low) | Frame time p50 / p95 | Frames counted / dropped | Peak footprint (GPU) | SoC peak | `[RED]` / failed PSOs |
|---|---|---|---|---|---|---|---|---|
| Baseline (`sync`) | Turnip T30 (`PurpleVK 26.3.0-devel`, `git-62ac221a33`, driver ID 18) | 33 min (cold cache) | 59.3 / 59.5 / 45 fps | 16.79 / 19.78 ms | 119,044 / 88 (0.07%) | 2,399 MiB (1,289 MiB) | 78 C | 0 / 0 (`734` gfx + `143` comp) |
| `DM_VK_GIVEBACK_ASYNC=1` | Turnip T30 (`PurpleVK 26.3.0-devel`, `git-62ac221a33`, driver ID 18) | 10 min (warm cache) | 59.2 / 59.4 / 44 fps | 16.83 / 20.00 ms | 37,480 / 36 (0.10%) | 2,243 MiB (1,145 MiB) | 76 C | 0 / 0 (`392` gfx + `143` comp, 0 on frame path) |
| `DM_VK_GIVEBACK_ASYNC=1` | Qualcomm 676.53 (system driver, Vulkan 1.3.128) | 6 min (cold cache) | 59.0 / 59.5 / 43 fps | 16.82 / 20.49 ms | 21,872 / 37 (0.17%) | 1,827 MiB (1,011 MiB) | 77 C | 0 / 0 (`337` gfx + `1` comp, all async) |

- **Frame rate**: the game presents natively at interval 1 (60 fps, 100% of windows); no frame-step or FPS patch is needed. GPU busy is `2.1-2.2 ms` on Turnip T30 (`10.8-10.9 ms` on Qualcomm 676.53) with thermal status `0` throughout.
- **Memory**: StandardAllocator reserves `3.08 GB` at alias `+0.06 GB`. Over 33 min, alias mappings reached `+12.50 GB` inside the 64 GB alias region while live mapped memory peaked at `2.25 GB` of the `3.21 GB` `app_pool`.
- **Pool give-backs**: in the 33-minute sync baseline, finalized pool give-backs stalled `UnityGfx` for `>= 5 ms` 66 times (max `139.7 ms`, sum `1,417.4 ms`, 14 frame drops). With `pool_giveback async`, render-thread give-backs dropped to 1 event (`8.3 ms`, 0 frame drops) on Turnip and 0 events (max `0.2 ms`) on Qualcomm; remaining stalls occur during scene transitions (`pool placement` and guest waits).

## Builds

| Version | Display | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v393216` | `1.3.2` | `68878c9e795f000a25d8a6e3d786b484` | `c781dd63daf0ddcdb9975da50a198f93` | `2aef2cffb104ee7c9e212fd2f4c731e9` |

The base game (`v0`) is not registered; update 1.3.2 (`v393216`) is the package build.

## What it needs

No rewriter cuts or per-game host code ([`profile/game.tsv`](profile/game.tsv)):

| Setting | Where | Why |
|---|---|---|
| `modules main subsdk0 sdk` | `profile/game.tsv` | Every module `main` imports from (`subsdk0` is `NintendoSDK_movie`) |
| `sys_resource 0x1000000`, `address_space 39` | `profile/game.tsv` | From NPDM (16 MB system resource, 39-bit address space); Unity maps alias up to `+12.50 GB` over a session |
| `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_used 0x8000000` | `profile/game.tsv` | Verified on device (0.12 GB heap, 0.25 GB stack, 64 GB alias region, `mem_used` above the ~114.6 MB loaded modules) |
| `pool_giveback async` | `profile/game.tsv` | Removes render-thread give-back stalls (`<= 139.7 ms` sync -> `0` frame drops async) |
| `depth_mode zero` | `profile/game.tsv` | Measured at runtime (`[nvn] depth mode near=0`) |
| `shader_groups /Data/=data` | `profile/game.tsv` | All RomFS shaders are Unity Shader objects under `Data/` |

## Files and shaders

- RomFS: 2,466 files, 4.81 GB (2,372 UnityFS bundles under `Data/StreamingAssets/`, plus `Data/` serialized files and `Data/Resources/`).
- `shader_split.py` found 18,992 shaders (143 compute, 1 geometry, 9,426 pixel, 9,422 vertex; sources: `data` 18,981, `main` 11; 143 compute shader answers; 9,425 variation pairs) with 0 `[RED]` lines.
- Fast Prepare: [`shaders/base/shader_files.tsv`](shaders/base/shader_files.tsv) lists 139 of 2,466 RomFS files. Full split took 16.4 s and targeted split (`DM_SPLIT_TARGETED=1`) took 10.8 s, producing byte-identical `shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv`.

## Open

- Base game (`v0`) has not been registered or tested.
- DLCs, local wireless play (`nn::ldn`) and online play have not been tested.
- Smoke route (`smoke.tsv`) has not been recorded yet.
