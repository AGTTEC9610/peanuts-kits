# Shovel Knight: Treasure Trove (`010057D0021E8000`)
<!-- games table row: sdk=6.5.0 | engine=Yacht Club Games' own -->

Update 4.2 (`v458752`). Yacht Club Games' own engine on NVN, with Nintendo SDK `6.5.0`. Modules: `main`, `subsdk0` (GLSLC) and `sdk`.

## Status

Starts and plays on an Adreno 740 with Qualcomm's driver and with Turnip: the first level of Shovel of Hope, the village and half of Pridemoor Keep, at a steady 60 fps, with the picture and sound right. It needs an app with Peanuts Native `cd676cc6d` (`dev`, 25 December 2026) to build from this kit: see Open.

## Tested on

- AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, 12 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 4.2, 25 December 2026, **kit 1.0.0 built on the device** by a test build of Peanuts Native `dev` `15348bac7`: one run of about 12 minutes, startup and menus included. Median frame time 16.66 ms, 4 of 43,188 frames dropped, one 196 ms frame, at most 1,812 MiB, no crash.
- The same device and driver, 25 December 2026: one run of about 17 minutes, startup and menus included (the village, half of Pridemoor Keep). Median frame time 16.66 ms, slowest 28 ms, 5 of 62,368 frames dropped, at most 1,798 MiB, no crash.
- The same device with Qualcomm's driver 512.676, 25 December 2026: one run of about 14 minutes, startup and menus included (the start of Shovel of Hope, through the first level). Median 16.68 ms, slowest 61 ms, 4 of 51,284 frames dropped, at most 1,647 MiB, no crash.

The last two ran in a test app of Peanuts Native `dev` `15348bac7` with this profile and a pack made on a Mac, not with the kit built on the device.

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v458752` | `4.2` | `ae1c6004c5fe6360b25e5d19995d651f` | `8d073b25b9abda677e6967cef9ef6070` | `b2872a7bcc589969fb7afb8e372414e4` |

## Files and shaders

- Every shader is compiled at startup from GLSL in `main` with the game's own GLSLC, so no game file holds one, and there is no `shader_files.tsv`.
- A capture on the Odin 2 (empty save, no input) got 36 outputs within 15 seconds and none after that in 150 seconds: 36 vertex and 36 pixel shaders, as many as the 72 GLSL sources in `main`. No `capture_keys` row is needed.
- 74 SPIR-V modules, all valid for `spirv-val --target-env vulkan1.3`.

## Memory

- The game sets a 3.14 GB heap, which fits the 3.25 GB heap region.
- `mem_reserve`, `mem_alias`, `mem_stack` and `app_pool` are the survey's guesses, the same as in other SDK 6.5.0 profiles (Resident Evil 5 and 6). Nothing was refused in the runs above.

## Frame rate

The game presents at 60 fps by itself. The host finds no frame step or engine frame limit to write, so the kit offers no frame rate cap.

## Open

- **Peanuts Native 0.2.3 builds the kit without shaders, and the picture stays black.** For a game from a `.pnk` kit it does not find the shader map, so it skips the start that records the run-time shaders and still says the game is ready (build log: `runtime shaders: cannot tell whether ... compiles shaders at run time`). Seen with a test build of tag `v0.2.3-1`; fixed on `dev` by `cd676cc6d`, and a rebuild with the newer app repairs the game.
- That start takes the full 150 seconds: the build waits for 72 files, one a shader, and the game writes 36, one a program. All 72 shaders are in the library after it.
- Game speed against a clock: not measured. The host's own check says 0.997 to 1.000 of real time.
- The other campaigns (Plague of Shadows, Specter of Torment, King of Cards), Showdown, local multiplayer and amiibo.
- Later levels of Shovel of Hope.
- Mali and other GPUs; Adreno phones with less memory.
- The base game without the update (v0).
- `smoke.tsv`: no route recorded yet.
