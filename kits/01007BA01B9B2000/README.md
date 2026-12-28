<!-- PEANUTS: new profile (not in Banana Native), added 2026-12-16 -->
# Pummel Party (`01007BA01B9B2000`)
<!-- games table row: sdk=16.2.4 | engine=Unity 2021.3.30f1 IL2CPP, FMOD -->

Update v65536 (the phone launcher reads the package's display version as 1.14.1i; the dump folder's control data is not in the dump here). SDK 16.2.4, **Unity 2021.3.30f1 IL2CPP**, rendering with **NVN**, FMOD. Modules `main`, `subsdk0` (NintendoSDK_movie, the movie playback module) and `sdk`. The profile started from the NSP script's provisional one, whose survey ran on Linux, so the heap check did not run and the memory keys are still the survey's guess ([Memory](#memory)).

## Status

Surveyed, split, packed and played on the phone. No engine change, no memory write, no rewriter patch: the game needs its profile and nothing else.

- **Plays on Android** (OPPO OPD2409, Adreno 830v1, Android 17, Turnip "Gen8 V39-patched", `Mesa 27.0.0-devel (git-2648b2059f)`, driver ID 18; Qualcomm's driver not run; 2026-12-16, app 1.3.18, one run of 826 s / 60,447 frames): boot to the main menu and gameplay with two Xbox Wireless Controllers and the phone's gyroscope. No `[RED]` line, no missing shader (`runtime shaders: 0 missing`), no crash; sound opens a real 48 kHz stereo AAudio stream (208,000 callbacks, 0 underruns). The 276,367-shader library (1,255.3 MB, 4,026.4 MB of SPIR-V before compression) translated whole and ran.
- **Frame rate**, display pacing with the cap taken from the launcher (`present_interval display`, `fps_limit 60`, `fps_limit_max 120`, `fps_limit_min 30`; the launcher's own setting was 120), every cap offered as experimental (`fps_limit_present 1`). The player switched the cap in the in-game panel on the same scene, without a restart, 120 → 90 → 60 → 45 → 30:
  - **120 cap:** frame time p50 **8.33 ms**, p95 8.42–8.44 ms in its 300-frame windows (`[nvn] timing up to frame N`); 5-second pace reports 119.9 fps median in gameplay (61–120 including the loads). The panel under it measured 143.98 Hz.
  - **90 cap:** p50 **11.11 ms**, p95 11.20–11.22 ms; 90.0 fps.
  - **60 cap:** p50 **16.67 ms**, p95 16.76–16.90 ms; 60.0 fps.
  - **45 cap:** p50 **22.22 ms**, p95 22.46–22.51 ms; 45.0 fps.
  - **30 cap:** p50 **33.33 ms**, p95 33.45–33.48 ms; 30.0 fps.
  - The session report of the 826 s run: **76.3 fps average, 1 % low 29.2 fps, 72 stutters, 7.15 W average, 1.60 Wh used, SoC peak 103 °C**; the average and the low mix the five caps and the loads.
  - **Game speed per cap was not measured** with a clock or an idle animation, which is why every cap is experimental.
  - The cap changes are in the log (`main: frame limit 90 fps`, …) around frames 28,800 (90), 42,300 (60), 52,700 (45) and 57,150 (30).
- **Selected shader set:** `shaders/base/shader_seen.tsv` carries the provisional 703 keys seen in play. The full split's `shader_map.tsv` is 58.1 MB (276,367 shaders), over the repo's 32 MiB per-file policy limit (`scripts/policy.py`), so it is not in this PR; it stays in the fork's split. The run above used the full 276,367-shader library.

## Tested on

| Device | Driver | Result |
|---|---|---|
| OPPO OPD2409 (Adreno 830), Android 17 | Turnip "Gen8 V39-patched", `Mesa 27.0.0-devel (git-2648b2059f)`, driver ID 18 | boots to the menu, played with two controllers and gyro, 120 cap 120 fps, caps 90/60/45/30 switched live hold their rates; no crash, no `[RED]` line, no missing shader, picture right |
| OPPO OPD2409 (Adreno 830), Android 17 | Qualcomm's driver | not run |

## Builds

| Build | Display version | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| v65536 (package) | 1.14.1i | `7fb67aa2…` | `091bc184…` | `12f16103…` |

The base game alone (v0) is listed in the package but was not surveyed.

## Files and shaders

- NPDM: program ID `01007BA01B9B2000`, 64-bit, 16 MB of system resource (virtual address memory), 39-bit address space; `main` sets a 5 GB block with a large alias region. SDK 16.2.4 (NVN 16.2.4, OpenSSL, curl, zlib, movie; NPLN components are linked in but the game has no online account calls in its imports).
- RomFS is 1.63 GB over 4,168 files, all under `Data/`: 3,855 UnityFS `.bundle` files under `Data/StreamingAssets/aa/Switch` (Addressables), plus the player's serialized files (`globalgamemanagers`, `resources.assets`, `sharedassets0.assets`, `level0`) and `Data/Managed/Metadata/global-metadata.dat`.
- The split reads the bundles and the player's serialized files with `unityfs.py` and finds **276,367 stage shaders** (138,129 vertex, 138,133 pixel, 9 geometry, 96 compute; 276,356 in `Data/`, 11 in `main`), with 138,045 vertex–pixel variation pairs, 96 compute answers and 3 single-stage vertex covers (`pso_pairs.tsv`). All 276,367 translated (283,797 modules, 1,255.3 MB library, 4,026.4 MB of SPIR-V before compression); the phone built and ran the full library.
- Fast Prepare: `shader_files.tsv` comes from one full split with `DM_SPLIT_FILES` — **163 of the 4,168 files** hold shaders. The full split took about 2 minutes on this Linux machine; on the phone, 1 min 34 s.
- **Selected shader set:** `shaders/base/shader_seen.tsv` is included (703 provisional keys); the 58.1 MB `shader_map.tsv` cannot be added while the repo `scripts/policy.py` enforces a 32 MiB per-file limit, so the full table stays in the fork's split and the phone run used the full 276,367-shader library. See the PR comment for options.

## Memory

- The NPDM declares 16 MB of system resource, which selects virtual address memory, and a 39-bit address space. `main` sets a 5 GB block with a large alias region, so `mem_reserve 0x140000000` and `mem_alias 0x118000000` are the survey's guess and are **not measured**; the heap check has not run.
- The phone run mapped **1,579 to 2,091 MiB** of footprint (median 1,843 MiB, 201 `[nvn] on-screen` readings) at its heaviest and did not run out: no allocation failure, no low-memory kill. That says the guess is large enough for this run, not that it is the game's own figure. `mem_used` is left at the host default.

## Open

- **The full `shader_map.tsv`** (58.1 MB) is not included because it exceeds the repo's 32 MiB file limit; `shader_seen.tsv` is included, and the profile currently uses the full shader library (see [Status](#status)).
- **Game speed per cap was not measured** (no idle animation or clock compared across caps); every cap is experimental (`fps_limit_present 1`).
- **The default gates** were not taken: the run had `baseline` 0 and logged `DM_VK_IMG_DEAD=0` and `DM_VK_TEX_LINGER_FRESH=0` (their defaults before epoch 2). `baseline` stays unset until a run with the newest epoch is checked.
- **The memory keys** are the survey's guess (`mem_reserve`, `mem_alias`): the heap check has not run, and 2.04 GB is what the run mapped, not what the game asks for.
- **The smoke route** has only the phone rows (`smoke.tsv`); the presses into gameplay were not recorded with `DM_KEYS`, so the route checks the boot and the presentation, not the menus. The full log is not attached; the reach and the frame lines it quotes are above for the maintainers to write the rest from.
- **The prewarm seed** is not attached: no `.keys` file was pulled from the device. The phone's `vk_pipelines.keys` from the run (338 graphics pipelines, 299 vertex + 299 pixel shaders; no compute pipelines) stays in the fork split for a future selected set.
- **Qualcomm's driver** was not run.
- **The display version** 1.14.1i is what the phone launcher reads from the package's control data; the dump folder left for the NSP script here has no `control.nacp`.
