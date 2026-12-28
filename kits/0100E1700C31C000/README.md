# GRIS (`0100E1700C31C000`)

Build kit for **GRIS** `2.0.1` (`v327680`, Unity 2017.4.10f1 IL2CPP + NVN, NintendoSDK 5.5.0).

## Build targets

- `2.0.1` (`v327680`):
  - `main`: `406e9d730fa58c4690d17b31ee773572`
  - `subsdk0` (`NintendoSDK_movie`): `66ce9a2e7c75fc6d0a7fe1b5d6d5baee`
  - `sdk` (`nnSdk-5_5_0-Release`): `5afd9bdf1a579f10081d2ba1c4f9c7ac`

## Profile notes

- `mem_used 0x4800000`: GRIS loads `main + subsdk0 + sdk` totaling `0x4800000` (72 MiB), above the default 64 MiB used-memory estimate. Without `mem_used`, GRIS's one-shot `SetHeapSize` fails and falls back to a 32 MiB heap, aborting during startup `StandardAllocator::Allocate`.
- `depth_mode zero`: matches the game's `near=0` NVN depth mode so cold-start shader parts match from frame 1.
- `pool_giveback async`: offloads finalized placed-memory pool give-backs to the worker thread, reducing long frames from 192 in 50 s (8–13 ms render-thread stalls) to 22 across 11.2 minutes.
- Shaders: 797 total (`cs 12`, `ps 388`, `vs 397`; 793 from 5 RomFS data files + 4 from `main`); 820 SPIR-V modules validated with `spirv-val --target-env vulkan1.3`. Targeted split (`DM_SPLIT_TARGETED=1`) matches full split byte-for-byte.

## Verification (cold-cache gameplay run)

- **Device:** AYN Thor Max (Snapdragon 8 Gen 2, Adreno 740, 16 GB RAM, Android 13)
- **App:** Devnuts `0.1-bringup` (`3194b7cdfab9`, `.pnk` built and played on-device)
- **Driver:** `Turnip_A6xx_A7xx_P1-Fix` (`Mesa 27.0.0-devel (git-2648b2059f)`, Vulkan 1.4.367)
- **Run duration:** 11.17 min (`670.0 s` across 134 × 5.0 s pace windows; 39,873 frames counted, 7 dropped; >10 min active gameplay past intro/menus)
- **FPS:** `59.8` fps median (`log_digest` range `2.4 / 59.8 / 62.8` fps; 5.0 s pace-window range `26.4 / 59.8 / 60.4` fps — the single low window corresponds to a 2.6 s Android background/foreground pause at `290 s`)
- **Frame times (133 windows of 300 frames):** median of window `p50` `16.73 ms` (`16.70–16.76 ms`), median of window `p95` `17.26 ms` (`16.89–18.68 ms`), worst active-gameplay frame `125.2 ms` (frame 9776; overall max `2849.64 ms` on frame 17047 during background/foreground pause)
- **GPU busy (all 134 × 5.0 s pace windows):** whole-run median `p50` `2.20 ms` (`1.00–4.00 ms`), median `p90` `2.50 ms` (`1.00–4.00 ms`)
- **Memory & thermals:** footprint `1377 / 1738 / 1814 MiB` (min/med/peak), GPU memory `477 / 477 / 714 MiB`, thermal status `0 / 0 / 0`, `0` `[RED]` lines
- **Pipelines:** `226` graphics + `12` compute (`0` failed), `126` cold-cache prewarm keys captured in `vk_pipelines.keys`
- **Audio / Video / Saves:** 1080p `NintendoSDK_movie` playback, 48 kHz AAudio (`0` underruns), and transactional save mount/commit verified

## Not checked

- Qualcomm system Vulkan driver (only Turnip tested)
- Alternative FPS caps (only default 60 fps cap tested; no extra caps exposed)
- Stopwatch game-speed measurement
- `profile/smoke.tsv` (not yet authored; no startup input video attached yet)
