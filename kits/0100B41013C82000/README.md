# Cruis'n Blast (`0100B41013C82000`)

Switch update `1.07` (`v131072`) uses **Unity 2019.4.18f1** (IL2CPP), Nintendo SDK 10.4.1, **NVN**, and FMOD. The profile loads `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`.

## Status

Plays at a 60 Hz target (59.8 fps median) on Android with `pso_async=off`. In a 10m 46.6s (`646.6 s`) cold-cache session on an AYN Thor Max with PurpleVK (`Turnip_Adreno_Driver_T31v2_Mr_Purple_666_`), the game ran through menus, car selection, and races with 0 skipped draws, 0 failed pipelines, 7 clean save commits, and `dm stubs=0`.

| Driver | Session | Frames | Frame rate | Window frame-time median p50 / p95 (startup max) | Dropped | Pace-window GPU busy median p50 / p90 | Peak footprint / GPU mem | Thermals |
|---|---|---|---|---|---|---|---|---|
| PurpleVK T31v2 (Turnip) | 10m 46.6s (128 pace windows: 11.6 s startup + 127 × 5.0 s) | 37,188 on-screen (37,427 game) | 59.8 fps median | 16.73 / 18.17 ms (124 windows; 7,047.21 ms cold-start max) | 66 | 5.6 / 6.0 ms (max p90 8.1 ms) | 2,965 MiB / 1,392 MiB | 0 / 0 / 0 |

Pipeline count at the end of the run: 1,560 total (1,531 graphics + 29 compute, 0 failed), with 939 keys in `vk_pipelines.keys`. Alias memory mapped reached +3.25 GB.

## Tested on

- AYN Thor Max (Adreno 740, Snapdragon 8 Gen 2, 16 GB, Android 13).
- PurpleVK public driver (`PurpleVK 27.0.0-devel git-4679de8e41`, driver version `0x6863063`, `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_`, Vulkan 1.4.368).
- Devnuts (`dev.nxnative.android.devnuts`) at commit `3194b7cdfab9`.

## Builds

- `1.07` (`v131072`): `main=9346d69abd4cc24ba10e47c580400244`, `subsdk0=84e50460493a12f26100e5150fbff271`, `sdk=d9add76fc264863d85fbbd1d70076c76` (base `1.02`).

## Found on this game

- **Background pipelines (`pso_async=off`).** On a cold-cache first launch with `pso_async=on`, 3,317 skipped draws left the 5 car-selection carousel icons solid black. A warm relaunch drew them normally, and a cold-cache launch with `pso_async=off` rendered all car icons cleanly from frame 1 with 0 skipped draws.
- **Depth mode.** `depth_mode zero` matches the runtime log (`[dm] [nvn] depth mode near=0 (as D3D / Metal)`).
- **Memory.** The NPDM declares a 39-bit address space (`address_space 39`) and 16 MiB of system resources (`sys_resource 0x1000000`). With `mem_reserve 0x140000000` and `mem_alias 0x118000000`, alias mapping reached +3.25 GB during the 10m 46.6s run.
- **Shader split.** The full split found 61,548 shaders (30,815 VS, 30,703 FS, 1 GS, 29 CS; 61,537 from 9 RomFS files + 11 from `main`), 33,864 PSO pairs, 29 shader facts, and 6 shader pairs. `DM_SPLIT_TARGETED=1` matches the full split byte for byte with 0 conflicts. Host `pack_android.py` rewrote all 3 modules cleanly (`sdk.cuts.tsv` matched `AddressRegionManager` impl 2/9), translated 61,548/61,548 shaders, and validated 62,423/62,423 SPIR-V modules with `spirv-val --target-env vulkan1.3`.

## Open

- Other GPU drivers (e.g., Qualcomm system driver, mainline Turnip) and other devices have not been tested yet.
- Base version `1.02` without update `1.07` has not been tested.
- Automated `profile/smoke.tsv` route has not been recorded yet.
