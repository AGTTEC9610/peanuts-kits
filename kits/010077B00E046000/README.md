# Spyro Reignited Trilogy (`010077B00E046000`)

Switch update 1.01 (`v65536`) over the base game 1.0 (`v0`), SDK 6.4.0. Toys for Bob's game on Unreal Engine 4.20 with NVN and Wwise. The registered modules are `main`, `subsdk0` (NintendoSDK_movie) and `sdk`. The base game alone is not registered.

## Status

Provisional. The title screen needs the app fix [#1311](https://github.com/igawa6/peanuts-native/pull/1311) ([below](#the-title-screen-needs-an-app-fix)); every run here had it. On an AYN Thor the game builds on the phone, boots, plays its logo movies and the title screen's movie, and plays at its own 30 fps. Turnip 27.0.0-R2 played 33 minutes with no crash. Qualcomm's own driver crashed in the driver after 15 minutes and draws a doubled motion blur (Open). Frame rate: Game owned (the game's own 30 fps) by default; caps of 30 and 60 from FPSLocker rows (Frame rate, below).

Game speed: the game has no clock on screen and its idle animations are random. Filip722 checked the play time in the pause menu's guide at both caps: 20 seconds on the device moved it 20 seconds (Frame rate). On R2, a freed dragon's spoken lines (sound, real time) stayed with its animation (game time) to the end of the cutscene, as far as the ear can tell. Both runs held 29.9 fps from start to end, so the game never ran slow from missed frames.

## Tested on

- AYN Thor: Qualcomm QCS8550 (Adreno 740), 14.9 GiB of reported RAM, Android 13.
- Turnip 27.0.0-R2 (Mesa 27.0.0-devel, `git-2648b2059f`, driver `0x6863063`), build `fa3df543f`, fresh cache: 33 minutes (1,983 s, 59,223 frames) of gameplay, no crash. Game fps median 29.9, minimum 27.8. Frame time p50 33.4 ms, p95 44.1 ms, worst 545 ms (at the start). GPU busy p50 10.6 ms. 641 pipelines made. PSS peak 3.43 GB. Audio underruns only in the first callbacks. Only the camera's normal motion blur.
- Qualcomm's own driver 512.676.53 (Adreno build `69e13475cb`, December 2023), build `fe9c547b1`, Stone Hill, unplugged: 15 minutes (27,585 frames), then a crash in the driver. Game fps median 29.9, minimum 29.8 past the start. Frame time p50 33.4 ms, p95 38.6 ms, worst 488 ms. GPU busy p50 20.1 ms (R2 10.6 ms). PSS peak 2.59 GB. The crash: SIGSEGV, read of `0xa8` at `vulkan.adreno.so+0x1ed124`, from `vkCmdPushDescriptorSetKHR` on the encoder thread (`enc_main` → `desc_push`), with `DM_VK_DESC_LOCK` on. This is the driver's known push descriptor crash. The picture has a doubled motion blur (Open).
- Turnip PurpleVK T30 (26.3.0-devel, `git-62ac221a33`, driver `0x6802063`): boot, the title screen and gameplay on an earlier build, not timed.

## Builds

| Version | Display | `main` build ID |
|---|---|---|
| `v65536` | 1.01 | `d2775fafcf4835cbd8f3742fed923e8b` |

The update NSP (9.4 GB) cannot be used alone: its RomFS is a patch (BKTR) over the base game's. Import both NSPs into one `.nup` ([NEW-GAME.md](../../peanuts-docs/development/NEW-GAME.md) step 1); the result holds the update's whole RomFS, 15.1 GB.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `fps_limit`, `fps_owned_default`, `fps_limit_min`, `fps_limit_max`, `fps_modes`, three `fpslocker` rows | `game.tsv` | FPSLocker Warehouse v4 (`010077B00E046000/D2775FAFCF4835CB.yaml`), for `main` `d2775faf`. Game owned by default. At a picked cap of 30 or 60 the rows turn off the frame smoothing and fixed steps (`main+0x69da1a8`, then `+0x778`) and set the dynamic resolution budget to the whole frame time (`main+0x69b6780`, `main+0x69dac78`) |

### The title screen needs an app fix

The game sends each movie's end-of-stream packet with time 0, and its movie player (`main+0x2e88930`) starts the next movie's clock from the difference between that output's time and the last picture's. After the logo movie (last picture at 3.28 s) the title screen's movie has every frame 3.28 s early, read unsigned as never due: it takes 16 frames, shows none, and the screen stays black. The fix is in the app and not merged yet: [#1311](https://github.com/igawa6/peanuts-native/pull/1311), where the picture-less end-of-stream output keeps the last picture's time (`hle_movie.c` `md_out_pts`), with the core fix request [#2990](https://github.com/igawa6/peanuts-native/issues/2990). Its profile key, `movie_eos_last_time on`, is not known to the app yet, so this kit does not carry it. If it stays a key, the kit gets it in a new version.

## Shaders

The RomFS has three version 7 paks (`Falcon/Content/Paks/pakchunk0-2-Switch.pak`, 12.6 GB, index not encrypted, Zlib blocks) and 77 `.mp4` movies. The shader code is in two version 1 shader code archives in `pakchunk0-Switch.pak`, not inline in the cooked packages:

- `ShaderArchive-Global-GLSL_SWITCH.ushaderbytecode`: 5.6 MB, 1,303 shaders.
- `ShaderArchive-Falcon-GLSL_SWITCH.ushaderbytecode`: 287 MB, 56,353 shaders.

Each shader is one zlib stream holding an LSLG record. The split decodes them itself (`dm/gfx/tools/uepak.py` `v1_archives`), so no game decoder or Mac host is needed, on the PC or on the phone. The split gave 56,983 shaders (52,605 pixel, 3,874 vertex, 463 compute, 41 geometry; 55,698 game, 1,285 global) and 3,874 variation pairs, in 3 minutes 39 seconds on a Windows PC from the `.nup`. `shader_files.tsv` lists no RomFS files: the shaders come from the paks' archives, which the split reads whole.

## Frame rate

The rows come from Filip722 ([#1312](https://github.com/igawa6/peanuts-native/pull/1312)), run on `dev` at `7c57a85b` with [#1311](https://github.com/igawa6/peanuts-native/pull/1311):

- AYN Thor (Adreno 740, Android 13), Turnip 27.0.0-R2, all 56,983 shaders prepared, warm cache.
- At 30 (Artisans, short): 29.95 fps, frame time median 33.33 ms, p99 33.34 ms, worst 66.67 ms.
- At 60: 30 minutes 15 seconds (Artisans, Stone Hill, Dark Hollow; combat, respawns, level changes), 59.53 fps, median 16.67 ms, p99 16.68 ms, worst 200 ms, PSS peak 3.33 GiB. No crash. The save reopened on Game owned.
- Game speed: a three-second walk from the same save reached the same place at both caps. The play time in the pause menu's guide moved 20 seconds in 20 seconds on the device at both caps.
- Not run: Qualcomm's own driver, and the second and third games of the trilogy.
- The usual Unreal limit is not enough: the rewriter does not find `t.MaxFPS`, and setting that limit alone still gave 29.91 fps.

## Memory

The survey's Unreal preset (64 GB alias region). `main` imports `AllocateAddressRegion`, `IsVirtualAddressMemoryEnabled` and `SetMemoryHeapSize`; the NPDM declares 16 MB of system resource. PSS peak on the Thor: 3.43 GB on R2 (33 minutes), 2.59 GB on Qualcomm's driver (15 minutes, Stone Hill).

## Found on this game

- The rewriter stopped at `AssertionError: jump table 22eb86c` in `main`: a `br x18` table reached by two `b.ls` and a fall-through, each after `cmp w18,#4`, with the index copied before them all (`patch_nso.py` `jump_guarded_paths`).
- The split gave 0 shaders: version 1 shader code archives were not read (`uepak.py` `v1_archives`).
- The black title screen after the logo movie (above).

## Open

- The title screen fix above is not merged. Every run here had it, with `movie_eos_last_time on` in the profile.
- The `.pnk` made from this folder has not been played.
- Game speed against a clock: the game shows none, so only the ear check above.
- Qualcomm's own driver 512.676.53 crashes in `vkCmdPushDescriptorSetKHR` after about 15 minutes. Not tried: the profile key `push_desc_qcom_old off`, which avoids push descriptors on this driver at some CPU cost.
- Qualcomm's own driver draws a heavy doubled motion blur over everything but Spyro and Sparx; Turnip draws the same scenes clean (screenshots and a video in the pull request).
- The targeted split time beside the full split's.
- The base game alone (`v0`).
- 60 fps on Qualcomm's own driver, and in the second and third games.
