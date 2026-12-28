# The Planet of Lana

The files are from a base + update dump of this title (`base/`, `updates/65536/`, each with `exefs/` and `romfs/`). The dump is not in the repository.

## Status

| Status | What works / what does not | Evidence |
|---|---|---|
| boots and plays (Turnip + system driver) | Played through the first couple of chapters and puzzles, until we meet our little friend (long Turnip run); a separate system-driver run also booted and played. No prewarm seed committed. | AYANEO Pocket FIT (Qualcomm G3 Gen 3, 12 GB RAM, Adreno 750, Android 14), v65536 build ID `4DF0F8F3A3133A3F` (host `71fdc318c7f2`). Turnip: PurpleVK 26.3.0-devel (`Turnip_Adreno_Driver_T30_Mr_Purple_666_`, driver ID 18, Vulkan 1.4.359), 1h 57m, 59.8 fps avg, 1% low 43 fps, 48 stutters, SoC peak 70 C. System: Qualcomm Adreno Vulkan driver (43c70540de, Vulkan 1.3.128), ~15 min log, 60 fps median (29.5/60/60.6), 53265 frames / 412 dropped, p50 16.66 ms p95 18.71 ms. |

## Tested on

- AYANEO Pocket FIT, Qualcomm G3 Gen 3, 12 GB RAM, Android 14 (SDK 34), arm64-v8a, Adreno (TM) 750.
- Build: `dev.nxnative.android.peanutstest` (Peanuts test), host commit `71fdc318c7f2`, shader chain `077302b21a05`.
- Game: Planet of Lana `01003AD01D316000` v65536 (1.2.3.0), main build ID `4DF0F8F3A3133A3F`.
- GPU driver (Turnip/custom): PurpleVK 26.3.0-devel (git-62ac221a33) / Turnip (`DM_VK_DRIVER=Turnip_Adreno_Driver_T30_Mr_Purple_666_`), driver ID 18, Vulkan 1.4.359. Play: through the first couple of chapters and puzzles, until we meet our little friend. 1h 57m, 59.8 fps avg, 1% low 43 fps, 48 stutters, 182177 frames counted / 1379 dropped; frame time p50 ~16.64 ms, p95 ~19.61 ms; memory footprint 1325/2410/2810 MiB, GPU mem 433/1263/1788 MiB; thermal 0. Closed by user.
- GPU driver (system): Qualcomm Technologies Inc. Adreno Vulkan driver (Driver Build: 43c70540de, Vulkan 1.3.128). Booted and played (system-driver run). ~15 min, 53265 frames counted / 412 dropped; fps 29.5/60/60.6 (min/median/max), frame time p50 ~16.66 ms, p95 ~18.71 ms; memory footprint 1101/1550/1635 MiB, GPU mem 451/1251/1827 MiB; thermal 0. Closed by user.
- Logs/session report/`vk_pipelines.keys` collected locally for both runs (work dir); not committed.

## Builds

| ROM | Version | Notes |
|---|---|---|
| 01003AD01D316000 (USA) | v0 (base) + v65536 update (1.2.3.0) | Surveyed/provisional profile from this dump; `package`/shader tables are for v65536. Tested on v65536. |

## Open

- Memory values in `game.tsv` are the survey/profile_guess values (`# guess`); no heap check. Device runs observed footprint 1325/2410/2810 MiB (Turnip) and 1101/1550/1635 MiB (system), not dedicated memory-peak measurements.
- `smoke.tsv` included (Android, fresh save, DM_REC-recorded inputs, reach 5400@120); `device_smoke.py` gives PASS on it (two runs, AB, Turnip 27.0.0-R2: 8382 / 8384 frames at 140 s, no new [RED] kinds, no shaders missing from the library).
- No prewarm seed / `vk_prewarm.bin` committed (Turnip and system `vk_pipelines.keys` collected locally).
- Companion status not checked (no companion known/matched by this change).
- Frame rates/caps not measured beyond the default run; no per-cap game-speed measurement.
- Only tested on one device (AYANEO Pocket FIT, Qualcomm G3 Gen 3, 12 GB RAM, Adreno 750).

## Shaders

- Unity 2021.3.29f1 IL2CPP, NVN, FMOD, NintendoSDK_movie (`subsdk0`). SDK 16.2.6.
- `shader_split.py` (v65536 update romfs + main): 5624 shaders (compute 91, geometry 1, pixel 2768, vertex 2764); sources data 5613, main 11; 2767 variation pairs. 11 GLSLC compiler output magics in main (taken by the split as whole outputs). Shader tables are as the current `shader_split.py` wrote them.
- `shader_files.tsv` recorded from a full split with `DM_SPLIT_FILES`; the targeted split read the same files and produced matching shader counts (5624). (Local split timing not captured as a benchmark.)

## Memory

- NPDM: 16 MB system resource, 39-bit address space. Survey/profile_guess: `mem_reserve 0x140000000`, `mem_alias 0x118000000` (guess, heap check not run). Observed on-device footprint: Turnip 1325/2410/2810 MiB (GPU 433/1263/1788 MiB), system 1101/1550/1635 MiB (GPU 451/1251/1827 MiB), not dedicated peak measurements. The Turnip run mapped the alias region up to +7.26 GB, past `mem_alias`: on Android the 64 GB alias region of `address_space 39` is what holds it, and where that does not apply (iOS keeps `mem_alias`) the value is too small.

## What was found on this game

- Single-program Switch 1 title (base `01003AD01D316000`, update `01003AD01D316800` v65536). `nximport_cli probe` confirms base/update names and versions.
- Modules: `main` + `subsdk0` (NintendoSDK_movie) + `sdk` (nnSdk 16.2.6). Build IDs (v65536): main `4df0f8f3a3133a3fade2fef83f42fd68`, subsdk0 `220d36873cbb6d5dc39a9a37127ea80d`, sdk `a5cb2175cad2ca2afdd4c13577dbd079`.
- Engine markers: Unity IL2CPP (Unity 2021.3.29f1), NVN, FMOD. RomFS has UnityFS bundles/assets plus RIFF banks and StreamingAssets.
- Survey reported 0 `.nro`/`.nrr` files in RomFS despite nn::ro imports (no registered NROs collected).
- Provisional profile generated; `build_ipa_from_nsp.py --platform mac` stopped at the Mac heap-check stage (no `host_msl` make target in this environment), but the profile/tables were already written.
- Android bring-up (this draft): boots to gameplay on AYANEO Pocket FIT (Adreno 750, Android 14). Turnip/PurpleVK 26.3.0-devel: played through the first couple of chapters and puzzles, until we meet our little friend (1h 57m, 59.8 fps avg, 1% low 43 fps). System Qualcomm driver: booted and played (~15 min, 60 fps median, 53265 frames / 412 dropped).
