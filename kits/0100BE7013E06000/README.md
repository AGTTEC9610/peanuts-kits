# Ni no Kuni II: Revenant Kingdom (`0100BE7013E06000`)
<!-- games table row: sdk=11.4.3 | engine=Level-5's own, CRIWARE -->

The Prince's Edition, update 1.10 (`v65536`) over the base game (`v0`). Nintendo SDK 11.4.3, Level-5's own engine on NVN, with CRIWARE for sound (`.acb`, `.awb`) and movies (`.usm`). Modules `main` and `sdk`; `main` takes nothing from the other two (`subsdk0` NintendoSDK_movie, `subsdk1` GLSLC).

## Status

Plays on Android with Turnip on a Retroid Pocket G2, with sound, at the game's own 60 fps (present interval 1): the introduction, the castle, the first fights and the world map with its encounters. The player saw no wrong picture and heard nothing wrong. Some cutscenes were skipped.

| Mode | Run | Time | Mean | Slowest 5 s | Five-second windows at 58 fps or more |
|---|---|---|---|---|---|
| Handheld (1280x720) | from the `.pnk`, up to the world map | 21.4 min | 59.9 fps, median 60.0 | 57.1 fps | 254 of 257 |
| Handheld (1280x720) | the same run, mostly the world map | 7.9 min | 56.9 fps, median 57.7 | 51.0 fps | 45 of 95 |
| Handheld (1280x720) | profile built into the app, no world map | 9.0 min | 59.9 fps, median 60.0 | 57.1 fps | 107 of 108 |
| Docked (1920x1080) | profile built into the app, no world map | 10.8 min | 58.3 fps, median 60.0 | 47.8 fps | 93 of 129 |

The times are whole sessions, menus and loads included, and the runs did not follow the same route. The slow windows are the GPU's, at its highest clock (950 MHz): 17 to 19 ms a frame, in docked mode in large scenes and in handheld mode on the world map ([World map](#world-map)). The docked mode was not played on the world map.

## Tested on

On a **Retroid Pocket G2** (SG6275P, Adreno 735, 8 GB RAM, Android 15), 2026-12-23, from the kit's own file: `0100BE7013E06000-1.0.0.pnk` (SHA-256 `a9bdc79dd71232842781c2fca1db8cff176a043acace842c5d841c601cf03e49`), picked by hand in a local test build of Peanuts Native `dev` `a046ee3ef` with igawa6/peanuts-native#3132 merged, which this game does not need. The app has no profile of this game; the kit added it, and the pack's `pnk.tsv` names the kit.

- Built on the device in 44 s from the `.nup`.
- **Turnip 27.0.0-R2** (driver ID 18), handheld mode, update 1.10 (`PN_BUILD_ID 14C7986B…`), from a new game: 29.3 minutes to frame 104,175, mean 59.1 fps, then 2.8 minutes at one spot of the world map with diagnostic switches on, left out of the table. Picture and sound right, no crash, no missing shader, 0 audio underruns in 964,000 callbacks, 432 graphics pipelines (0 failed), memory peak 2,457 MiB; 2,719 of 108,654 counted frames dropped.
- One `[RED]` line, once: `indirect draws: outside vertex shaders, the driver segment's base instance (c0 + 0x644) reads the record's, not the GPU's`, at the game's first indirect draw. No vertex shader of the library reads that word; the other stages were not checked. The player saw nothing wrong there.
- Android's thermal status was 0 in every reading. The app's session report gives a peak of 101 °C for the SoC and 6.8 W on average.

Before that, the same day and device, a local test app of Peanuts Native `dev` `23a3e5f38` with this profile built in, a pack made on a PC, **Turnip 27.0.0-R2** (driver ID 18), update 1.10 (`PN_BUILD_ID 14C7986B…`):

- Docked: 37,664 frames, no crash, no `[RED]` line, no missing shader, memory peak 2,399 MiB.
- Handheld: the same, memory peak 2,478 MiB, 50 of 32,152 counted frames dropped. Changing between docked and handheld in play worked both ways.
- Android's thermal status was 0 in every reading. The app's session report gives a peak of 102 °C for the SoC in docked mode and 100 °C in handheld mode, at 6.5 and 5.3 W on average.

**Smoke route:** `profile/smoke.tsv`, a phone route from an empty save: a new game, the first fight won, and control again after it. Recorded with `DM_REC` and played back twice on the Retroid Pocket G2 (Turnip 27.0.0-R2, handheld mode), 2026-12-23: the fight was won both times, about 60 fps, no `[RED]` line. The `.pnk` named above was made before the route was added; the kit differs from it in that file only, and in its hash in `kit.toml`. The kit with the route was installed from its own `.pnk` on 2026-12-24, prepared on the device and played along the route once more: the fight won, 60.0 fps from second 100 to 150 (95th percentile 19.1 ms), no `[RED]` line.

## World map

At one spot, handheld mode, camera still, about 825 draws, the game runs at 51 to 52 fps. `DM_VK_GPUPROF` gives 18.4 ms a frame (21 frames timed):

- The scene passes are already 960x540 and take 9 ms or more, with over 3 million vertices in the listed draws.
- The 2048x2048 shadow map takes about 4 ms and the compute dispatches 2.1 ms. Neither follows the picture's resolution.
- About 109 occlusion queries begin in a frame. `DM_VK_OQ_SYSMEM=1`, off and on twice, changed nothing (51.7 fps off, 51.4 on).

Going into a battle takes one frame of about 0.12 s and one of about 0.07 s, nearly all of it the game's own main thread; no shader or file is waited for.

## Builds

- `v65536` (`1.10`): `main=14c7986beb94a1a19f3c34fa2b490aa1`, `sdk=2d369d9999e3e10e665106f840ffff9b`. The packed version.
- The base game (`v0`) is not registered: it was not run here.

## Memory

- The NPDM declares 0 MB of system resource and a 39-bit address space. `mem_reserve` and `mem_alias` are the survey's guesses, which the game boots and plays with.
- `mem_used 0x6e00000` (110 MB): the game sets its heap once, to the pool less the used memory it reads, and does not try a smaller one. Its modules take 106 MB, more than the 64 MB reported by default, so the default ended in `nn::diag abort: Result 0x1003` at the start (`SetHeapSize 0xc8c00000 + modules 0x6a00000 > app pool 0xcd500000`). The value is `profile_guess.py`'s rule for that line.

## Shaders

`data/preload_zstd.vfs`, a Level-5 VFS3 archive, holds all 902 NVN shaders the split finds: 463 vertex, 415 pixel, 12 geometry and 12 compute. The reader is igawa6/peanuts-native#230, by tapionallanaire, who first brought this game up on the base version (igawa6/peanuts-native#229). They become 923 SPIR-V modules, all valid. The 11 vertex shaders reported there as refused by the vertex merge build since igawa6/peanuts-native#2371.

[`shader_files.tsv`](shaders/base/shader_files.tsv) names the one file. A targeted split reads only that, in 1.2 s on a PC against 14.3 s for all 1,334 files, and its tables are the full split's, byte for byte.

## Open

- **World map:** below 60 fps in handheld mode; not played in docked mode.
- **Later parts of the game:** the army battles and the kingdom were not reached.
- **Drivers and devices:** Qualcomm's driver and other phones were not run.
- **Prewarm seed:** not made. The `vk_pipelines.keys` of the run from the `.pnk` is from a fresh cache.
