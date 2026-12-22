# DRAGON QUEST MONSTERS: The Withered World (`01000F1021FB0000`)
<!-- games table row: build=1.0.1 | sdk=21.4.4 | engine=Unreal Engine 5.6.1, CRIWARE | comment=PEANUTS: Peanuts-only profile -->

Update 1.0.1 (v65536) over the base game, with 20 add-on content packages (`01000F1021FB1001` to `…FB1023`). SDK 21.4.4, Unreal Engine 5.6.1 on NVN, CRIWARE for movies and sound. Modules `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Plays on Turnip at the game's own 30 fps, with no crash and no `[RED]` line, 2026-12-21. The run (log `…-022315`) used a test app built from `bc0379bf3` (this branch's base `6048424` with the Disney Dreamlight Valley and The Witcher 3 (US) profiles of #3568 and #3586, so the app kept those games) with this profile's files as they are here, but for this note, `game.tsv`'s comments (rewritten after the run), and two rows dropped after it that Android does not read: `.metallib` from `zip_store` and `pad_layout` (both iOS only, as `pr_ready.py` asks); Turnip 27.0.0-R2, from a fresh pipeline cache (`temp/01000F1021FB0000` deleted first; 224 pipelines made in the run).

- **Played:** an existing save of this version: the title, Continue, then player control in The Parchland (walking, the camera, a battle) from frame 2,100 (about 1 minute 10 seconds into the frame loop) to the end of the log at frame 18,000: 8.9 minutes of play. Two later runs of the same app: the cap pass (log `…-023422`) and a recorded run (log `…-025250`, with the video attached to the pull request).
- **Frame rate (60 cap, the 8.9 minutes of play):** 29.8 fps; frame time p50 33.55 ms and p95 38.79 ms (medians over 53 windows of 300 frames; the worst window's p95 40.06 ms). One frame in play took longer than 100 ms: 250.9 ms at 6 minutes 19 seconds, with the game's own thread busy 268 ms of it and no pipeline or upload waiting.
- **Caps:** the 60 (default) and 120 caps were set during play; the game holds 30 fps at both (the table under Frame rate).
- **Memory and heat:** footprint 1,861 to 2,529 MiB, GPU memory up to 1,487 MiB; Android's thermal status stayed 0 in every pace line; the session report gives 10 minutes played, 29.9 fps on average, 1 % low 25 fps, 14 stutters and an SoC peak of 94 °C.
- **DLC:** the launcher gives the game all 20 add-ons from the `.nup` (`DLC files: 20, 20 given to the game`); the game asks for them (`aoc: reporting 20 add-on contents`) and mounts all 20 (`fs mount aoc1:` to `aoc16:` and `aoc32:` to `aoc35:`).

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), 16 GB, Android 13.
- Turnip 27.0.0-R2 (StevenMXZ A7xx build: Mesa 27.0.0-devel `git-2648b2059f`, Vulkan 1.4.367, driver ID 18), from the app's GPU driver setting (`DM_VK_DRIVER`).

## Builds

| Version | main | subsdk0 | sdk |
|---|---|---|---|
| 1.0.1 (v65536) | `0ab1f8e1adfa54161a7e80b8c69feabb` | `fc537f0b21c880e89d6f247d22a150ca` | `148394139d9d26ca8afd5c9ba5d30601` |

The log's game build ID is `0AB1F8E1ADFA5416`. The profile has no `patches.py`.

## Files and shaders

`shader_split.py` reads the `.nup` in place and finds 26,397 shaders (2,412 compute, 17,491 pixel, 6,494 vertex) and 12,988 variation pairs: 24,571 from the game's material shader archives and 1,826 from the engine's global shader archive, both in the IoStore containers (`shader_groups`). The 6,494 single-stage vertex programs are paired with a cover of 2 pixel shaders. The android pack is 564.8 MiB.

## Memory

The NPDM declares 20 MB of system resource (`sys_resource 0x1400000`) and a 39-bit address space. Unreal's `nninitStartup` reserves its 62 GB engine region inside the 64 GB alias region in one piece, so the profile gives the whole region: `mem_reserve 0x1028000000` with `mem_alias 0x1000000000` (reserved without commit). In the run: `address region 62.00 GB at alias +1.00 GB`, the alias region mapped up to +3.26 GB, and no map was refused. A 4.375 GB block needs the SDK-wide node-area cut in `packer/sdk_patches.py`, which matches no function in this `sdk` build: with that block the game aborted in `nninitStartup` (an `nn::diag` abort at `sdk+0x14e4c0`) right after the engine region was capped to 4.06 GB.

## Frame rate

The game's own device profile (`Blossom/Platforms/Switch/Config/SwitchDeviceProfiles.ini`) sets `t.MaxFps=30` and `r.VSync=1`, so it paces itself at 30 fps, as on the Switch. With this profile's `fps_limit_max 120` the app passes `DM_FPS_TARGET=0`, so `fps_target 60` does not reach the engine (`main: Unreal t.MaxFPS left as the game sets it`, and the same for `rhi.SyncInterval`). Display pacing: `present_interval display`, `fps_limit 60`, `fps_limit_max 120`; the game sets its present interval to 2 in play.

Each cap below was set during play (`main: frame limit <n> fps` in the log `…-023422`), walking in The Parchland. The frame times are the medians of the 300-frame windows, the slowest the single slowest frame. The panel rate is the log's measured one, which the app picks per cap.

| Cap | Panel | Game fps | Frame time p50 | p95 | Slowest |
|---|---|---|---|---|---|
| 60 | 59.56 Hz | 29.6 to 30.0 | 33.39 ms | 38.83 ms | 133.42 ms |
| 120 | 117.98 Hz | 29.8 to 30.0 | 33.45 ms | 37.35 ms | 41.66 ms |

## Open

- `app_pool 0xCD500000`, `mem_stack 0x10000000` and `fps_target 60` are the survey's guesses, not measured on this game; `fps_target` does not reach the engine on Android (Frame rate).
- 60 fps: the game holds its own 30; a 60 fps mode would need the host to set `t.MaxFPS`, not tried.
- Tier B: the run has 8.9 minutes of play past the first scene, under the 10 the release list asks for, and the game speed per cap was not measured.
- One game-thread stall of 393 ms at the title (frame 72, `[game-catchup-stall]`), before play.
- The add-on content in play: all 20 are given and mounted, but none of their items was checked in the game.
- The Qualcomm system driver: not run on this profile.
- The smoke route: the recorded run's video and its log are attached to the pull request.
