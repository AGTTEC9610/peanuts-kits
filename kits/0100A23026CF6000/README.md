# Slots & Daggers (`0100A23026CF6000`)
<!-- games table row: sdk=21.4.3 | engine=Unity 6000.3.8f1 IL2CPP, FMOD -->

Update 1.0.2 (`v131072`). Unity `6000.3.8f1` (IL2CPP) on NVN, with FMOD and Nintendo SDK `21.4.3`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Starts and plays on an Adreno 740 with Qualcomm's driver: title, level map, fights, shop and game over, at a steady 30 fps. On a Mali-G615 it plays and looks right at 15 fps, and at 30 fps with `DM_VK_GIVEBACK_ASYNC=1` on a new `core-v2` build. On an Adreno 650 with Turnip it plays at 25 to 30 fps, about 27 in fights.

## Tested on

- AYN Odin 2 (Adreno 740), Qualcomm driver 512.676, game 1.0.2, 24 December 2026: one run of about 9 minutes (two fights, a shop, the rest in menus) and one of about 4 minutes (one fight, a shop). 30 fps, no dropped frames, at most 864 MiB, no crash. Run in a test app of Peanuts Native `dev` `4d7476d6c` with this profile and a pack made on a Mac, not with the kit built on the device.
- Motorola Razr 2025 (Mali-G615 MC2, Arm driver r44p1), game 1.0.2, 25 December 2026: one run of about 14 minutes (three fights, two shops, some idle time in menus). 14 to 17 fps, GPU about 40 ms a frame, at most 1,173 MiB, no crash. Run in a test app of davdxpx's `core-v2` `a3abada06` with this profile and a pack made on a Mac; Peanuts Native `dev` `4d7476d6c` cannot draw with this phone's driver.
- The same phone with `core-v2` `6723b46c3`, 25 December 2026: 15 to 16 fps by default, 30 fps with `DM_VK_GIVEBACK_ASYNC=1` (two starts each). One run of about 12 minutes with it, most of it in a menu: 30 fps, at most 1,101 MiB, no crash.
- Retroid Pocket Flip 2 (Adreno 650, 8 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 1.0.2, 25 December 2026: one run of about 12 minutes, played by hand on battery. 25 to 30 fps (median 26.6), at most 1,031 MiB, no crash. The sound was right by ear, with no underruns in the log. Kit 1.0.0 built on the device by Peanuts Native 0.2.3 (a test build of that release).

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v131072` | `1.0.2` | `0656435ec2290ca2890a6ec034a6ef0f` | `32f06b3f6c484d14f1b1d4b01ba71190` | `cb82ed52216313df5626154efb64d45f` |

## Files and shaders

- `shader_files.tsv`: 7 files. The full and the targeted split give the same tables, about 2 s each on a Mac.
- 2,509 shaders (1,206 vertex, 1,210 pixel, 92 compute, 1 geometry); 2,773 SPIR-V modules, all valid for `spirv-val --target-env vulkan1.3`.

## Memory and graphics

- The memory values are the survey's guesses: `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`.
- The game maps at most 0.75 GB. With the profile's 4.375 GB alias region (`DM_ALIAS_SIZE`) the high-water mark reaches the top within half a minute and the game plays on for the rest of the 4 minutes with no refused map.
- `depth_mode zero`: the log says `depth mode near=0`.

## Open

- Speed: the game ends a memory pool every frame, and the host waits for the GPU each time (about 46 ms with Arm's driver, 19 ms on the Flip 2). `pool_giveback async` changes nothing on the Flip 2 with Peanuts Native 0.2.3. The give-back thread in davdxpx's `core-v2` removes the wait: a build of `6723b46c3` held 30 fps on the Flip 2 in the first fight, and 22 fps with the thread off. It is on by default with Turnip; with Arm's driver `DM_VK_GIVEBACK_ASYNC=1` turns it on.
- Longer play in later levels.
- `nvnTextureViewCompare` is logged as not implemented; no visible harm so far.
- The base game without the update (v0).
- `smoke.tsv`: no route recorded yet.
