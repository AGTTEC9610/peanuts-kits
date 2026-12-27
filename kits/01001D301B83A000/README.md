# Neva (`01001D301B83A000`)

Build kit for **Neva** (Nomada Studio / Devolver Digital, Unity `2022.3.50f1` IL2CPP, Nintendo SDK `18_3_2`, NVN).

## Supported builds

| Display version | Update | `main` build ID | `subsdk0` (`NintendoSDK_movie`) | `sdk` build ID |
|---|---|---|---|---|
| `1.3.4` | `v589824` (`01001D301B83A800`) | `30fb969874ac4a7c645261c4188dd01d` | `ca1378cdd05a63438ef12ee7fbd5ca9c` | `f118ae1c2e7728471aaf1a0d58484968` |

## Profile notes

- **Modules:** `main subsdk0 sdk` (`subsdk0` is `NintendoSDK_movie-18_3_2`).
- **Memory:** `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`, `sys_resource 0x1000000` (16 MiB), `address_space 39`.
- **Graphics:** `depth_mode zero` (confirmed from `[dm] [nvn] depth mode near=0 (as D3D / Metal)`).
- **Add-on content:** Prologue DLC (`01001D301B83B001`) mounts cleanly (`aoc: reporting 1 add-on contents {1}`).
- **Shaders:** 766 shaders (37 compute, 1 geometry, 366 pixel, 362 vertex; 755 from `Data` + 11 from `main`; 362 variation pairs). Targeted split scans 24 of 691 RomFS files and matches the full split byte-for-byte. All 807 SPIR-V modules pass `spirv-val --target-env vulkan1.3`.

## Tested on

- **Device:** AYN Thor Max (Snapdragon 8 Gen 2 / QCS8550, Adreno 740, 16 GB RAM, Android 13 / SDK 33)
- **Driver:** `Turnip_A6xx_A7xx_P1-Fix` (Mesa `27.0.0-devel git-2648b2059f`, Vulkan 1.4.367)
- **App:** Local generic-host bring-up build (`dev.nxnative.android.devnuts`, `0.1-bringup` at `igawa6/peanuts-native` `dev` `3194b7cdfab9`), built on-device from the unsigned `.pnk` via **Settings › App › Build kits › Import a file**
- **Duration & frames:** 12.84 min total measured run (`770.2 s` across 154 pace windows: 153 × 5.0 s + 1 × 5.2 s; ~12.5 min active gameplay past ~21 s startup/menus; `46,186` frames counted on screen, `17` dropped) from a cold pipeline cache
- **Performance (60 fps default cap):**
  - FPS: `59.8` median (`log_digest` range `44.4–63.0` across 52 readings; 5 s pace window range `53.2–60.3`)
  - Frame time (154 windows of 300 frames): median of window `p50` `16.74 ms` (`16.67–16.87 ms`), median of window `p95` `18.20 ms` (`17.60–23.69 ms`), worst cold-start/unload frame `199.17 ms` (frame `45927` at `771.07 s` during scene unload `BatchDelete`, GPU busy `0.9 ms`)
  - GPU busy (whole-run median across 5 s pace windows): `p50` `2.50 ms` (`0.9–3.5 ms`), `p90` `2.60 ms` (`0.9–3.6 ms`)
- **Memory & thermals:** Footprint `822 / 1492 / 1539 MiB` (min / median / peak), GPU memory `470 / 613 / 817 MiB`, alias region mapped up to `1.25 GB`, thermal status `0 / 0 / 0`
- **Pipelines:** `56` graphics + `37` compute pipelines (`0` failed, `4` on frame path, `28` prewarm keys in `vk_pipelines.keys`), `0` `[RED]` lines
- **Not checked:** Qualcomm system driver, non-60 fps caps (none offered in profile), external stopwatch game-speed verification, `profile/smoke.tsv`
