# The Witcher 3: Wild Hunt (`0100E67012924000`)
<!-- games table row: sdk=15.3.0 | engine=REDengine 3 (Saber Interactive port), Havok, Wwise | comment=PEANUTS: Peanuts' profile of the US edition, with its three add-ons -->

The US edition: update 4.04b (v262144) over the base game, SDK 15.3.0, on NVN. CD PROJEKT RED's REDengine 3 in Saber Interactive's Switch port; Havok, Wwise. Modules `main` and `sdk`. Unlike the EU Complete Edition ([`01003D100E9C6000`](../01003D100E9C6000/README.md)), whose RomFS holds both expansions, this edition has them as add-ons: Blood and Wine (`0100E67012925001`, `dlc/bob`), Hearts of Stone (`0100E67012925002`, `dlc/ep1`) and the free DLCs (`0100E67012925003`, `dlc/dlc*`). The memory, frame-rate and depth rows are the EU profile's (the same engine and `sdk` build; `main` is built per edition).

## Status

Plays on Turnip in Kaer Morhen at 60 fps (the default cap), with no crash, 2026-12-20. The run (log `…-005209`) used a test app built from `e6a82af04` (this branch's base `6048424` with the Disney Dreamlight Valley profile of #3568, so the app kept that game) with this profile's files as they are here, but for this note, the add-on names in `game.tsv`'s first comment, `.metallib` dropped from its `zip_store` (iOS only; Android does not read the row) and the two empty tables (`pso_manifest.tsv`, `shader_map.tsv.conflicts.tsv`); Turnip 27.0.0-R2, from a fresh pipeline cache (`temp/0100E67012924000` deleted first).

- **Played:** the title, a new game (Fresh Start, Just the Story!, tutorials on, Simulate Witcher 2 save on), the opening movie, the bath scene, then player control in the Kaer Morhen bedroom (walking, the camera, Witcher Senses, the tutorial boxes) from about 6 minutes 20 seconds into the log to its end at 38 minutes; the screen was recorded through the cap pass and the repeated tests. The 60 fps numbers below are the first 11 minutes 20 seconds of it (frames 22,000 to 61,300). From 18 to 23 minutes the log's `frame rate cap <n> fps (DM_CTL fps)` lines are tries through the live control (`nxctl.sh fps`), which sets the frame step and not the display pacing, so the game stayed at 60 fps there; from 26 minutes the caps were set in the game's quick menu (`main: frame limit <n> fps`), and from 28 minutes measured one after another (the table under Frame rate). An earlier run of the same app (log `…-004530`) went through the first-start screens (HUD size, brightness), where the main menu lists Hearts of Stone and Blood and Wine as installed, and New Game offers "Hearts of Stone only" and "Blood and Wine only".
- **Frame rate (60 cap, the 11 minutes of play):** median 59.6 fps over 133 five-second windows (lowest 55.5); frame time p50 16.78 ms and p95 17.36 ms (medians over 131 windows of 300 frames; the worst window's p95 20.88 ms; slowest frame 99 ms); 128 of 39,250 frames dropped. GPU busy p50 12.6 ms at a median of 609 draws a frame (up to 774).
- **Caps:** every cap the quick menu offers was set there during play and measured, in the table under Frame rate: 20, 30, 45 and 60 hold their rate to within 1 %, 40 runs at 39.3 fps (3 refreshes of the 118 Hz panel), and 90 and 120 give 67 to 75 fps.
- **Game speed:** the same 3-second walk (left stick at 40 %, straight ahead) moves the minimap 40 to 42 px at every cap from 20 to 120, as at 60 (41 px), measured by phase correlation of the minimap before and after. One first try at 90 read 36 px, with Geralt stopped by a bench; the same test again read 42 px.
- **Memory and heat:** footprint 2,559 to 2,718 MiB in play; the session report gives an SoC peak of 97 °C; Android's thermal status stayed 0 in every pace line (`thermal 0`), and no thermal cap engaged.
- **DLC:** the launcher gives the game all three add-ons from the `.nup` (`DLC files: 3, 3 given to the game`), and the game mounts them (`fs mount dlc0:` to `dlc2:`).
- **Depth mode:** the game sets near = 0 (`[nvn] depth mode near=0 (as D3D / Metal)`), as the profile's `depth_mode zero` says.

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), 16 GB, Android 13.
- Turnip 27.0.0-R2 (StevenMXZ A7xx build: Mesa 27.0.0-devel `git-2648b2059f`, Vulkan 1.4.367, driver ID 18), from the app's GPU driver setting (`DM_VK_DRIVER`).

## Builds

| Version | main | sdk |
|---|---|---|
| 4.04b (v262144) | `b151a224a429f9a73abb05c5a3de9468` | `d5a1029a57d8cd4fdf4eacad87b0cfd0` |

The `sdk` module is the EU edition's build. The `.nup` holds the update (its RomFS is the whole game: 795 files, 19.95 GB) and the three add-ons; the launcher gives the game all three (`DLC files: 3, 3 given to the game`). The profile has no `patches.py`.

## Files and shaders

`shader_split.py` reads the `.nup` in place, add-ons included, and finds 18,757 shaders (compute 46, domain 9, geometry 22, hull 5, pixel 3,383, vertex 15,292) with the REDengine 3 cache readers the EU profile brought, and no `[RED]` line: 18,194 from the `content` caches (the add-ons' `dlc/*/content/shadernx.cache` among them: 2,642 shaders first seen in Blood and Wine, 1,767 in Hearts of Stone, 752 in the free DLCs), 413 from `main`, 150 loose `.bin` files. The 15,292 variation pairs are each vertex shader with the one pixel-input cover shader (`single-stage programs` in the split's log): the programs the game draws with are learned in play. The EU edition's v458752 has 29,673 shaders.

The pack's translation took 109 s: 18,939 modules, every one valid for `spirv-val` (Vulkan 1.3), a 178.7 MB shader library, a 257.8 MiB pack; the RomFS and the three add-ons stay in the 28.5 GB `.nup`.

Fast Prepare: `shader_files.tsv` names the 159 files that hold shaders (153 in the RomFS, 6 in the add-ons). A full split with `DM_SPLIT_FILES` took 95 s on an M-series Mac, the targeted split (`159 of 1,260 RomFS files`, the add-ons' counted) 4 s, and their four tables and package files are the same byte for byte.

## Memory

The EU profile's rows: a constructor reserves a 48 GB address region at the start of the alias region (`address region 48.00 GB at alias +0.06 GB` in the run, as on the EU edition), so the alias region holds 50 GiB (`mem_alias 0xC80000000`), with `mem_reserve 0xCA8000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` and the NPDM's 4 MB system resource. In the run the game reached `alias region mapped up to +49.00 GB`, as the EU edition does, no map was refused (the allocator's lines all `refused 0`), and the footprint stayed between 2,559 and 2,718 MiB in play.

## Frame rate

Display pacing (FPS-METHODS.md method A), as the EU profile: `present_interval display`, `fps_limit 60`, `fps_limit_max 120`. Each cap below was set in the game's quick menu (`main: frame limit <n> fps` in the log), with about 40 seconds of the same play at each (the walk test, the walk back, the camera, Witcher Senses), in order from 60. The frame times are the medians of the 300-frame windows, the slowest the single slowest frame. The top screen's refresh, which the app picks per cap, is the panel line's measured one.

| Cap | Panel | Game fps | Frame time p50 | p95 | Slowest | Walk |
|---|---|---|---|---|---|---|
| 60 | 59.6 Hz | 59.6 to 59.7 | 16.78 ms | 17.18 ms | 22.97 ms | 41 px |
| 30 | 59.6 Hz | 29.8 | 33.56 ms | 34.18 ms | 35.49 ms | 41 px |
| 20 | 59.6 Hz | 19.8 to 19.9 | 50.35 ms | 50.74 ms | 59.69 ms | 42 px |
| 45 | 59.6 Hz | 45.0 to 45.1 | 22.22 ms | 22.76 ms | 25.13 ms | 41 px |
| 40 | 118.0 Hz | 39.3 to 39.4 | 25.42 ms | 25.45 ms | 25.57 ms | 41 px |
| 90 | 118.0 Hz | 71.7 to 72.5 | 13.90 ms | 16.98 ms | 20.85 ms | 36 px (a bench) |
| 120 | 118.0 Hz | 70.3 to 75.3 | 14.06 ms | 17.98 ms | 30.18 ms | 42 px |
| 60 | 118.0 Hz | 58.9 to 59.0 | 16.94 ms | 16.98 ms | 48.98 ms | 42 px |
| 90, again | 118.0 Hz | 67.3 to 81.5 | 14.55 ms | 19.45 ms | 27.33 ms | 42 px |
| 60, again | 118.0 Hz | 58.6 to 59.2 | 16.94 ms | 16.98 ms | 19.12 ms | 40 px |

- 90 and 120 run at about 70 fps in the bedroom, with the GPU busy 12.6 to 12.9 ms a frame (p50).
- 45 on the 60 Hz panel shows frames for 1 and 2 refreshes in turn (203 and 97 of each 300), so the log counts a third of them as dropped (583 of 1,800); 40 on the 118 Hz panel shows each for 3 refreshes, none dropped.
- 60 on the 118 Hz panel (after the 40, 90 and 120 caps) paces at 2 refreshes, 16.94 ms (59.0 fps), against 16.78 ms (59.6 fps) on the 59.6 Hz panel at the start.
- The session report for the whole run, caps included: 38 minutes played, 55.8 fps on average, 1 % low 28 fps (the 20 and 30 caps), 12 stutters, SoC peak 97 °C, cap 60 at the end.

## Open

- Two `[RED]` lines, both before the first frame and once each: `svc GetInfo: unknown info type 10 (answered 0)` (the idle tick count), and a 1280x720 format-1 texture the GPU rendered into whose storage was not placed (`block-linear texture 1280x720 format 0x1: no placed storage`), so its mips were not written back (`the CPU reads what it held`). Nothing wrong was seen on screen.
- The add-ons' own content in play: the launcher gives the game all three, the main menu lists Hearts of Stone and Blood and Wine as installed, and New Game offers "Hearts of Stone only" and "Blood and Wine only", but neither expansion was started.
- The preparing step at first start: the test app was built with the simulated pack engine (`-PnxPackEngine=fake`), which carries no `tools.zip`, so the launcher had no pairs file (`DM_PROFILE_PAIRS=` empty, `programs: 0 of the profile`): the 440 programs the game set were compiled as it set them, and 281 pipelines were made in the background, with the draws that waited for one skipped (`draws skipped waiting 19571` over the run's 130,000 frames, none after frame 96,900, the longest wait 3.9 s). A release build makes the pairs from this profile's tables, and the attached keys file is for the prewarm seed.
- The Qualcomm system driver: not run on this profile (the EU profile notes wrong shading on it at 38 fps; use Turnip).
- The smoke route: the run's video and its log are attached to the pull request.
