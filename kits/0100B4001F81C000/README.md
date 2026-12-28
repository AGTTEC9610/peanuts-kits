# Citizen Sleeper 2: Starward Vector (`0100B4001F81C000`)
<!-- games table row: sdk=18.3.2 | engine=Unity 2022.3.40f1 IL2CPP, FMOD -->

Update 1.1.14 (`v196608`). Unity `2022.3.40f1` (IL2CPP) on NVN, with FMOD and Nintendo SDK `18.3.2`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Starts and plays on an Adreno 740 with nothing drawn wrong in the runs below. Quiet scenes hold 60 fps. The busiest 3D view falls to 35 fps with Turnip T30 and to 27 with Qualcomm's driver 512.676, so the profile recommends Turnip on Qualcomm drivers before 512.800.

## Tested on

- AYN Odin 2 (Adreno 740, 12 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 1.1.14, 26 December 2026: kit 1.0.0 built on the device by a test build of Peanuts Native 0.2.3. One run of 10 minutes, played by hand, start included, on the Rig after Darkside with some crew recruited. 55.5 fps on average, longest frame 0.5 s, 2,740 of 33,841 frames dropped, 2,624 of them in one stretch of two minutes; at most 2,257 MiB, no crash.
- The same device and kit with Qualcomm's driver 512.676, 26 December 2026: 5 minutes, 53.5 fps on average, longest frame 0.48 s, 2,507 of 16,026 frames dropped, at most 1,836 MiB, no crash.
- The profile had no `recommend` in these runs.

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v196608` | `1.1.14` | `8410b28fdebfaa07e28e1d99038f652d` | `ca1378cdd05a63438ef12ee7fbd5ca9c` | `f118ae1c2e7728471aaf1a0d58484968` |

## Files and shaders

- `shader_files.tsv`: the files the targeted split reads. The full and the targeted split give the same tables, in 4.0 s and 2.1 s on a Mac.
- 17,321 shaders (8,614 vertex, 8,618 pixel, 86 compute, 3 geometry); 20,432 SPIR-V modules, all valid for `spirv-val --target-env vulkan1.3`.

## Memory and graphics

- The memory values are guesses: `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`. They held for the runs above.
- The log says `depth mode near=0`, which is also the default, so the profile has no `depth_mode`.

## Frame rate

- The game asks for 60 fps. What it reaches follows the draws in view:

| View | Turnip T30 | Qualcomm 512.676 |
|---|---|---|
| about 10,800 draws | 35 fps, GPU 17.4 ms, recording 20.9 ms | 27 fps, GPU 36.3 ms, recording 29.4 ms |
| about 3,500 draws | 60 fps, GPU 9.2 ms | 47 to 48 fps, GPU 20 ms |

- Game speed: right at 60 and at 30 fps (`DM_FPS_LIMIT=30`), on the map with Turnip, from screen recordings. A marker's pulse takes 1.50 s at both. The ships' red lights blink every 2.04 s at 60 and 2.09 s at 30. This takes 1.5 s as the pulse's designed length.

## Open

- The speed of the busiest view: the recording on the CPU and, less so, the GPU are both over 16.7 ms there.

- The base game without the update (v0).
- `smoke.tsv`: no route recorded yet.
