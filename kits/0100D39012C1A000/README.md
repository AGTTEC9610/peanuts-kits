# Disney Dreamlight Valley (`0100D39012C1A000`)
<!-- games table row: build=1.25.3 | sdk=20.5.21 | engine=Unity 6000.0.62f1 IL2CPP, Wwise, FMOD | comment=PEANUTS: Peanuts-only profile -->

Update 1.25.3 (v4259840) over the base game, with 4 DLC packages (`0100D39012C1B001` to `…B004`). SDK 20.5.21, Unity 6000.0.62f1 (IL2CPP) on NVN, Wwise and FMOD for the sound. Modules `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Plays on Turnip in the valley at the game's own 30 fps, with no `[RED]` line. The run (log `…-200447`, 2026-12-19) used a test app built from this branch's commit `22ecde58be09`, on Turnip 27.0.0-R2 from a fresh pipeline cache (`temp/0100D39012C1A000` deleted first; 371 pipelines made in the run).

- **Played:** an existing save of this version, at night: the title, Continue, a one-time notice ("Now synced to real time!", OK), then 11 minutes of walking and sprinting with the left stick around the Plaza and Scrooge's store, from player control about 1 min 50 s into the log. The screen was recorded through the run, and the log was taken with the game still running, so it has no exit line.
- **Frame rate:** median 29.7 fps over the 144 five-second windows of play (lowest 20.9); frame time p50 33.62 ms and p95 38.17 ms (medians over 74 windows of 300 frames; the worst window's p95 80.87 ms); 1,705 of 22,186 frames dropped; 15 frames over 100 ms. 28 of the 144 windows are under 27 fps, all at 2,400 to 3,650 draws a frame (Open).
- **Memory and heat:** peak footprint 2,526 MiB, GPU memory 645 MiB, thermal status 0 throughout (the session report's SoC peak 96 °C).
- **DLC:** the launcher gives the game all 4 packages from the `.nup` (`DLC files: 4, 4 given to the game`). The game made no add-on content query in the run (no `aoc: reporting` line): its DLC content was not reached.
- **Depth mode:** the game sets near = 0 at startup (`[nvn] depth mode near=0` in the bring-up logs), so the profile has `depth_mode zero`, and the first start prepares the shader parts for it (`shader parts: prepared for depth mode near = 0`).

## Frame rate

The game paces itself at 30 fps (present interval 2, held through the run), and the profile offers no cap. Caps were not measured (Open).

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), 16 GB, Android 13.
- Turnip 27.0.0-R2 (StevenMXZ A7xx build: Mesa 27.0.0-devel `git-2648b2059f`, Vulkan 1.4.367, driver ID 18), from the app's GPU driver setting (`DM_VK_DRIVER`).

## Builds

| Module | Build ID |
|---|---|
| `main` | `9a239d3db569756d9eaaabd79771c522` |
| `subsdk0` | `a870a783a09f57256d3630b73485398e` |
| `sdk` | `c668ae02ea221e429677aa61d3dab7c6` |

The update carries the whole game (exefs and the full RomFS, 20,211 files, 9.73 GB), so the `.nup` holds the update and the DLC, not the base package.

## Files and shaders

`shader_split.py` reads the `.nup` in place and finds 21,507 shaders (196 compute, 3 geometry, 10,656 pixel, 10,652 vertex), 10,650 variation pairs and no `[RED]` line: 21,496 from Unity's Shader and ComputeShader objects (`Data/globalgamemanagers.assets` and the 18,372 Addressables bundles in `Data/StreamingAssets/aa/switch`), 11 from the player's GLSLC outputs in `main`. The pack's translation took 2 min 30 s, with every module valid for `spirv-val`.

Fast Prepare: `shader_files.tsv` names the 32 RomFS files that hold shaders. A full split with `DM_SPLIT_FILES` took 14 s on an M-series Mac, the targeted split (`32 of 20,211 RomFS files`) 3 s, and their tables are the same byte for byte.

## Memory

The NPDM declares 32 MB of system resource (`sys_resource 0x2000000`) and a 39-bit address space, and `main` never sets a heap: the game maps its memory itself in the alias region. The profile gives it a 5 GB block (`mem_reserve 0x140000000`) with a 4.375 GB alias reservation (`mem_alias 0x118000000`), `mem_stack 0x10000000` and `app_pool 0xCD500000` (3.21 GB). No map was refused in the run. The game walks its addresses through the 64 GB alias region (`alias region mapped up to +44.00 GB` after 13 minutes), unmapping behind itself.

In the valley the game makes and finalizes NVN memory pools of about 2.3 MiB all the time: 5,888 placed and 5,824 given back in the 13 minutes of the run. Given back where the frame is recorded (the default), each give-back waits for the GPU. In a 12-minute session on the bring-up build (the same profile without `pool_giveback`, log `…-191446`), the game gave back 6,720 of them, up to 25 to 38 a second; the give-backs waited 167 s for the GPU in all, 628 of its 765 long frames spent 20 ms or more in one (median 44 ms; those frames took 58 to 133 ms, p10 to p90), and scenes whose frames otherwise took 33 ms ran at 20 fps. `pool_giveback async` gives them back on a worker: in the run they waited 108 s for the GPU there, and the 748 long frames held 0.02 s of give-back in all.

## Open

- Tier B: the game speed (10 game seconds in 10 s), and frame caps of 30 and 60 with their frame times.
- Scenes with 2,400 to 3,650 draws a frame: 21 to 27 fps (in front of Scrooge's store, 3,540 draws, the replay records for 30 to 31 ms of the 33.3 ms frame). The replay takes about 8.4 µs a draw, more than half of it writing descriptors (`pace cost` lines), and each pool placement still costs about 13 ms in a frame, most of it reading `/proc/self/maps` for the range's protections (47 s over the 5,888 placements of the run). Both are engine costs, not the profile's.
- `DM_VK_DEFER_FREE=1`, which is not a profile key: in a played session with it and `DM_VK_GIVEBACK_ASYNC=1` (log `…-193125`), the game gave back 96 pools in 4 minutes. Whether the switch or what was played made the difference is not known.
- The Qualcomm system driver: not run on this profile.
- The DLC content in play (needs a save far enough into the game).
- A session longer than 13 minutes.
- The smoke route: the run's video and its log are attached to the pull request.
