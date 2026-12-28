<!-- PEANUTS: Android profile and bring-up note for Rune Factory: Guardians of Azuma. -->
# Rune Factory: Guardians of Azuma

The base title ID is `01003AF0200B0000`. The profile targets update 1.1.4 (`v589824`), using Unreal Engine 5.4.4 (`SDK MW+EpicGames+UnrealEngine-5_4_4` in `main`; mobile renderer, `SF_GLSL_SWITCH_MOBILE` shaders), Nintendo SDK 18.3.1, NVN, and CRIWARE audio. It loads `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`.

## Status

Playable on an **AYN Thor** (Snapdragon 8 Gen 2 / Adreno 740, 12 GB RAM, Android 13) with **Turnip T30** (`PurpleVK 26.3.0-devel`, `git-62ac221a33`, driver ID 18, Vulkan 1.4.359) at **30 fps** (default) and **60 fps** (selectable in Game settings): 41,132 combined frames (~18+ minutes) from boot through the opening and Primaveria village with zero crashes, zero `[RED]` lines, crisp `1920x1080` visuals, and zero audio underruns after startup. Re-verified on the rebased `0.2.1-dev` (`5acca05b`, `ce54afff`, `v-cbe3ef255d8a` shaders, `baseline 2`, `address_space 39`) build with **Turnip Gen8 V39** (`Mesa 27.0.0-devel`, `git-2648b2059f`, driver ID 18, Vulkan 1.4.367): `device_smoke.py` (`smoke.tsv`, `--order AB`) **PASS**ed on current defaults (`30 fps`, `1/1 -> 1/1` reach at frame `2,585` / `2,588`, `29.9 fps`, `0` crashes, `0 [RED]`, `0` missing shaders), alongside a 15-DLC `40 fps` gameplay run (`3,004` frames, `0` crashes, `0 [RED]`). Qualcomm's system driver (`69e13475cb`, driver ID 8, version `0x802a4035`) booted and rendered at `29.9 fps` in Run 1 but crashed in both runs on this device, so `game.tsv` recommends Turnip (`driver=18`) on that driver version.

| Driver & Cap | Scope | FPS (median / max) | Frame Time (`p50` / `p95`) | GPU Busy (`p50` / `p90`) | Peak Memory (Process / GPU) | Outcome |
|---|---|---|---|---|---|---|
| Turnip T30, 30 fps (default) | Cold cache -> title -> intro -> Primaveria (`19,909` frames, ~11 min) | `29.9` / `29.9` | `33.49` / `33.55-33.64 ms` | `8.0` / `9.5 ms` (max `14.6` / `15.7 ms`) | `2,781` / `1,241 MiB` (`1.02 GB` UE heap) | Playable, `0` crashes, `0 [RED]` (`DM_UE_FREE_CHECK=1`), `592` pipelines cached |
| Turnip T30, 60 fps | Warm cache -> title -> Primaveria (`21,223` frames, ~7.3 min) | `51.8` / `59.9` (`49.3-56.1` in village, `58.8` lighter) | `18.76` / `20.81 ms` (`p50 16.74` / `p99 16.75 ms` light) | `9.9-10.8 ms` in village | `2,617` / `1,157 MiB` (`1.00 GB` UE heap) | Playable at `1x` speed, crisp `1920x1080`, `0` crashes, `0 [RED]`, `605` pipelines cached; `75-80 °C` sustained device temps |
| Turnip Gen8 V39 (`0.2.1-dev` default `30 fps`, `device_smoke.py` `AB`) | Fresh save -> logos -> title (`2,585` / `2,588` frames in `90 s` x2, `1500@75` reached `1/1 -> 1/1`, 15 DLCs) | `29.9` / `29.9` | `33.49` / `33.68 ms` (`33.50` / `33.67 ms` run 2) | `22.0` / `22.4 ms` | `2,281` / `710 MiB` (`+0.50 GB` / `64.00 GB` alias) | `PASS`, `0` crashes, `0 [RED]`, `0` missing shaders, `Settings changed from defaults: none` |
| Turnip Gen8 V39 (`0.2.1-dev`), 40 fps | Warm cache -> boot -> in-game (`3,004` frames, `87 s`, 15 DLCs mounted) | `39.9` / `40.2` | `25.0` / `25.04-27.37 ms` | `11.2-22.7` / `18.2-23.4 ms` | `2,833` / `1,253 MiB` (`+1.00 GB` / `64.00 GB` alias) | Flawless `1920x1080` visuals, `0` crashes, `0 [RED]`, `address_space 39` verified live |
| System Qualcomm `0x802a4035`, 30 fps | Run 1 (before `tex_dyn_slots on`, `2,738` frames, 99.6 s); Run 2 (`83` frames, 8.7 s) | `29.9` / `29.9` (Run 1) | `33.49` / `33.61-36.39 ms` | `8.0-25.8 ms` | `2,084` / `919 MiB` (Run 1); UE heap `2.98 GB` spike (Run 2) | Run 1: 3 `[RED]` dynamic texture handles, then `nn::diag` abort in `AnimNode_SaveCachedPose`; Run 2: `SIGSEGV` in `FAsyncLoadingThread` (`main+0x1a9c74`) |

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), 12 GB RAM, Android 13.
- Drivers: Turnip T30 (`PurpleVK 26.3.0-devel`, `git-62ac221a33`, driver ID 18, Vulkan 1.4.359), Turnip Gen8 V39 (`Mesa 27.0.0-devel`, `git-2648b2059f`, driver ID 18, Vulkan 1.4.367), and Qualcomm system driver (`69e13475cb`, driver ID 8, version `0x802a4035`).
- Peanuts test app (`dev.nxnative.android.peanutstest`), pack built on Windows from `.nup` (`v589824` + 15 DLCs), re-tested on `0.2.1-dev` (`5acca05b`, `v-cbe3ef255d8a`).
- Played: boot, title, intro cutscene, Primaveria village (30 fps cap, 40 fps cap on `0.2.1-dev`, 60 fps cap, and 15 DLC unlock verification).

## Builds

| Version | Build | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| 1.1.4 (`v589824`) | update | `a91a871f86de1a9355dd19f61c7ba74a` | `98be7d979f987d444eed189dee9c3b4e` | `ad9ee4518b1d8ca811fbdf35fc4f26d5` |

## Code, memory, and settings

- `main` imports `subsdk0` (`NintendoSDK_movie`) and `sdk` (`nnSdk-18_3_1-Release`). Both `subsdk0` and `sdk` match [Double Dragon Revive](../01006AE02236C000/README.md)'s builds.
- The NPDM declares 32 MiB of system resource (`sys_resource 0x2000000`) and 39-bit address space (`address_space 39`, matching `main.npdm` META `+0x0c` flags `0x37`, giving the 64 GiB alias region; verified on `0.2.1-dev` with `alias region mapped up to +1.00 GB (alias region 64.00 GB)`). The profile sets `baseline 2` (checked at default-gate epoch 2).
- `dm/tools/ue_malloc.py` detects `FMallocBinned3` (`0x9f750`, called at `0x12e40`, vtable `0x6a2b3d0` slot 22) and `dm/tools/ue_region.py` detects the 62 GiB engine region (`0x12e24` from `nninitStartup` at `0x12a50`, given 4.06 GB in the alias region). The profile uses `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` (with the 64 GB alias region from `address_space 39`); across Turnip gameplay runs, Unreal heap in use peaked at `1.02 GB` and alias mapping at `+1.00 GB`.
- Dynamic texture/sampler slots: 52 vertex shaders pick texture/sampler handles dynamically at run time (enabled via `tex_dyn_slots on` during initial 0.1.11 bring-up; now enabled by default in the host after `#2349`, so no profile key is needed; without it, Run 1 skipped draws on `3aa42c18c9fe6f94`, `494ab2ed0faf1ec3`, and `573c72397170ecd8`).
- `depth_mode zero` records NVN's `depth mode near=0`.
- `local_play 0` hides Peanuts Local's Play together prompt (single-player title whose `main` imports `nn::ldn` without local wireless multiplayer).
- Async pipeline compilation (`DM_VK_PSO_ASYNC=2`) on an empty Turnip cache skipped some draws during the opening cutscene until background compiles finished (`132` pipelines compiled in the first 300 frames); warm launches with the cached 592-605 pipelines do not skip them.

## Shaders and Fast Prepare

- The engine's global and game material shader libraries are stored in the IoStore containers `Game/Content/Paks/global.utoc`/`.ucas` and `Game/Content/Paks/Game-Switch.utoc`/`.ucas` (`ShaderArchive-Global-SF_GLSL_SWITCH_MOBILE-SP_GLSL_SWITCH_MOBILE.ushaderbytecode` with 1,190 records and `ShaderArchive-Game-SF_GLSL_SWITCH_MOBILE-SP_GLSL_SWITCH_MOBILE.ushaderbytecode` with 21,764 records).
- Decoded with `unoodle` (`DM_OODLE_OOZ`) in 5.3-5.6 s; the full split contains 21,434 unique shaders (2,134 compute, 16,770 pixel, 2,530 vertex; 20,252 game, 1,182 global), 2,134 compute answers, and 5,060 variation pairs. All 24,298 Vulkan 1.3 SPIR-V modules (`328.8 MB`) passed `spirv-val`.
- **Fast Prepare:** `shader_files.tsv` has only its header because all shader sources come from the decoded IoStore `/ue_shaders/` archives rather than uncompressed RomFS files. On a PC from the `.nup`, the full split took `89.59 s` (scanning all 15 RomFS files after decoding IoStore) and the targeted split took `7.27 s` (`0 of 15 RomFS files` scanned), producing identical tables (`targeted split: its tables are the profile's, byte for byte`).

## Frame rate caps

- `dm/tools/ue_cvar.py` detects `t.MaxFPS` (`0x8f9e460`), `r.VSync` (`0x7f7d6d8`), `r.DynamicRes.FrameTimeBudget` (`0x8f64d30`), and `rhi.SyncInterval` (`0x8e5ec68`) by name in `main`.
- Configured with `fps_target 60`, `present_interval display`, `fps_limit 30`, and `fps_limit_max 60`.
- Default `fps_limit 30` keeps locked `29.9 fps` with `8.0 ms` median GPU busy time. Setting `60` in Game settings runs at `1x` gameplay speed (`51.8` median / `59.9` max fps on Turnip T30, `49.3-56.1 fps` in open village scenes) while pushing sustained AYN Thor SoC temperatures to `75-80 °C`.

## Add-on content

- All 15 DLC packages (`01003AF0200B1001`-`01003AF0200B100F`, add-on indices `1`-`15`, all requiring game version `0` in their CNMT records) contain only small unlock marker files (`DLC/DLC00.txt`-`DLC19.txt`, `MONOLOGUE`, and base64 title markers) with no shader archives, IoStore containers, or code modules, so the profile's shader tables are unchanged.
- Tested packed in the `.nup` (`15` `aoc` entries in `pack.tsv`) on the AYN Thor with Turnip T30 at the 60 fps cap: the launcher linked `1.nup`-`15.nup`, the host reported `aoc: reporting 15 add-on contents {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15}`, all 15 `fs NUP` add-on mounts succeeded, and DLC content unlocked and worked in-game (`10,787` frames counted, `57.6` median / `59.8` max fps, `p50 16.75` / `p95 18.75 ms`, `2,781 MiB` peak process / `1,364 MiB` peak GPU memory, `612` pipelines cached, `0` crashes, `0 [RED]` runtime lines, stopped by user).

## Open

- Progression past early Primaveria (later villages, dungeons, bosses) and newer Qualcomm Adreno system drivers.
