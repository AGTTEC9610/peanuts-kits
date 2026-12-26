# Citizen Sleeper (`0100A650179CA000`)
<!-- games table row: sdk=16.2.6 | engine=Unity 2021.3.33f1 IL2CPP, FMOD -->

Update 1.4.9 (`v917504`). Unity `2021.3.33f1` (IL2CPP) on NVN, with FMOD and Nintendo SDK `16.2.6`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Starts and plays on an Adreno 740 with Turnip T30 at a steady 60 fps, with no fault seen in 16 minutes. With Qualcomm's driver 512.676 the labels over the 3D station are drawn wrong and the station view runs at about 50 fps, so the profile recommends Turnip on Qualcomm drivers before 512.800.

## Tested on

- AYN Odin 2 (Adreno 740, 12 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 1.4.9, 26 December 2026: kit 1.0.0 built on the device by a test build of Peanuts Native 0.2.3. One run of 16 minutes, played by hand, start included: one cycle (day), a job and a visit to the doctor. 60 fps (median frame 16.7 ms, longest 0.62 s near the start), 34 of 57,582 frames dropped, at most 3,030 MiB, no crash. Nothing wrong seen by the player.
- The same device, driver and kit, the station view again after the Qualcomm runs: 60 fps, about 8 ms of graphics time a frame, all labels right.
- The same device with Qualcomm's driver 512.676, 26 December 2026: two starts, no crash. In the station view about 20 ms a frame (48 to 50 fps), all of it graphics time. The labels' faults are under Memory and graphics. The profile had neither `push_desc_qcom_old` nor `recommend` in any run on this page, and `zip_store` still listed `.metallib`.

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v917504` | `1.4.9` | `3f40b46aa06eb36b3a4a36c318869213` | `220d36873cbb6d5dc39a9a37127ea80d` | `a5cb2175cad2ca2afdd4c13577dbd079` |

## Files and shaders

- `shader_files.tsv`: the files the targeted split reads. The full and the targeted split give the same tables, in 4.0 s and 2.0 s on a Mac.
- 17,318 shaders (8,610 vertex, 8,614 pixel, 91 compute, 3 geometry); 20,423 SPIR-V modules, all valid for `spirv-val --target-env vulkan1.3`.

## Memory and graphics

- The memory values are guesses: `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`. They held for the run above.
- The log says `depth mode near=0`, which is also the default, so the profile has no `depth_mode`.

- Labels over the station on Qualcomm's driver 512.676, two faults. The headline ("EMPTY CONTAINER") is missing while its subtitle shows: drawn with `DM_VK_PUSH_DESC=0` (one start each way), so `push_desc_qcom_old off`. Then the station still covers part of the label and its red marker, which belong on top: right with `DM_VK_PASS_CLEARS=0` as well, at the same speed, so a depth clear inside the render pass seems to have no effect there. No profile key sets that one.

## Open

- The labels behind the station on Qualcomm drivers before 512.800 (`DM_VK_PASS_CLEARS=0` cures it by hand). Newer Qualcomm drivers are not tested.
- Play past the first cycle.
- The base game without the update (v0).
- Game speed against a clock.
- `smoke.tsv`: no route recorded yet.
