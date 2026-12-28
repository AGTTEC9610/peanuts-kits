# CloverPit (`0100ABA02501A000`)
<!-- games table row: sdk=20.5.19 | engine=Unity 6000.2.6f2 IL2CPP, FMOD -->

Update 1.4.2 (`v131072`). Unity `6000.2.6f2` (IL2CPP) on NVN, with FMOD and Nintendo SDK `20.5.19`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Starts and plays on an Adreno 740 at a steady 60 fps. With Turnip T30 the picture is right. With Qualcomm's driver 512.676 the symbols on the slot machine have black holes after the first spin, so the profile recommends Turnip on Qualcomm drivers before 512.800.

## Tested on

- AYN Odin 2 (Adreno 740, 12 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 1.4.2, 26 December 2026: kit 1.0.0 built on the device by a test build of Peanuts Native 0.2.3. One run of about 25 minutes, menus and some idle time included. 60 fps for the first 7 to 8 minutes, then 57 to 60: 1,295 of 90,668 frames dropped, nearly all after the screen turned the other way round. At most 1,682 MiB, no crash, picture and sound right to the player.
- AYN Odin 2 (Adreno 740, 12 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 1.4.2, 26 December 2026: one run of about 13 minutes, played by hand, start and menus included. 60 fps (median frame 16.7 ms, longest 0.67 s near the start), 38 of 49,788 frames dropped, at most 1,822 MiB, no crash. Nothing wrong seen or heard by the player.
- The same device with Qualcomm's driver 512.676, 26 December 2026: one run of about 8 minutes. 60 fps, at most 1,193 MiB, no crash, and the black holes in the symbols.

The last two runs: a test app of Peanuts Native `dev` `15348bac7` with this profile (before `depth_mode` and `recommend` were added) and a pack made on a Mac, not the kit.

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v131072` | `1.4.2` | `a1ddb8e3fb47b8a8870d6d8b953613b8` | `b1b31ebc17b9417164a4f5fea049367e` | `8bfebccd6f5c1392597b364b9ab22a8d` |

## Files and shaders

- `shader_files.tsv`: the files the targeted split reads. The full and the targeted split give the same tables, about 3 s each on a Mac.
- 20,893 shaders (10,386 vertex, 10,390 pixel, 116 compute, 1 geometry); 21,610 SPIR-V modules, all valid for `spirv-val --target-env vulkan1.3`.

## Memory and graphics

- The memory values are guesses: `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`.
- `depth_mode zero`: the log says `depth mode near=0`.
- Black holes in the symbols on Qualcomm's driver 512.676: wide, still bars after the first spin. Turnip draws the same spin whole. Not cured by `DM_VK_PUSH_DESC=0` or `DM_VK_LRZ_TOUCH` 1 or 2, nor by `DM_VK_PASS_CLEARS`, `DM_VK_PASS_KEEP`, `DM_VK_DS_PASS`, `DM_VK_BAR_KEEP`, `DM_VK_PUSH_DELTA` or `DM_VK_DRV_MEMO` at 0. With `DM_VK_DEPTH_ONLY_BLEND=0` (and `DM_VK_PUSH_DESC=0`) they become small flickering squares, so the draws that write no colour (pixel shaders `8367be0a0047ab5b`, `dd86ab9431612764`) are the place to look.

## Open

- Why frames were dropped after the screen turned round. The same point may also be where the device came off its charger; the graphics time did not change (about 2 ms a frame).
- The cause of the black holes on Qualcomm's driver. Drivers from 512.800 on are not tested.
- Longer play in later rounds.
- `nvnTextureViewCompare` is logged as not implemented; no visible harm on Turnip.
- Game speed against a clock.
- The base game without the update (v0), and the Unholy Fusion add-on.
- `smoke.tsv`: no route recorded yet.
