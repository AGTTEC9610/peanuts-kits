# Muse Dash (`01008E200C5C2000`)
<!-- games table row: sdk=14.3.1 | engine=Unity 2019.4.41f1 (IL2CPP) -->

Update `v4390912` (display version 6.9.1), SDK 14.3.1. PeroPeroGames' rhythm game on **Unity 2019.4.41f1** (IL2CPP) with FMOD, rendering with **NVN**, 64-bit. Modules `main`, `subsdk0` (NintendoSDK_movie) and `sdk`. Two add-ons, `01008E200C5C3001` and `01008E200C5C3002` (the Hatsune Miku collaborations), are small and hold no shaders. The closest profile is [Melatonin](../010012301932A000/README.md) (Unity 2021.3.8f1, SDK 14.3.1, the same `sdk` and `subsdk0` builds).

## Status

**Plays.** No fix in the app was needed for this game. Runs on 2026-12-21, on a test build of Peanuts Native `dev` (`f46466aa0`), with `baseline 4`:

- **15 minutes of play** from an empty save: the tutorial, menus and several songs, no crash. 53,100 frames, median 59 fps, memory footprint 865 to 1,405 MiB. Both add-ons were given to the game. Text, pictures and sound were right, apart from the two gaps below.
- **Loading:** the picture stands still while a song or a menu loads, usually for 0.5 to 1.2 s, at most 3.2 s. In most of those frames the game's main thread is busy; none of them made a pipeline.
- **Sound:** two short gaps (130 ms and 56 ms) in 15 minutes, both around frames 18,500 to 19,100.
- **Buttons:** repeated presses of one button reach the game down to 2 frames apart. The timing offset is set in the game's own calibration.

The boot route (`smoke.tsv`) starts from an empty save and ends in the tutorial song. Two runs in a row got there without a crash, at frame 3,300 after about 68 s.

## Tested on

- Samsung Galaxy S20 FE: Snapdragon 865 (Adreno 650), 6 GB, Android 13.
- Turnip T30 (`26.3.0-T30-1.4.359`). The phone's own driver is Vulkan 1.1, below what the app needs, so it was not run.

## Builds

| Module | Build ID |
|---|---|
| `main` | `fbe0ba5d595b37468fef024014222d1f` |
| `subsdk0` | `75c83c09e25f9a4e60bd960815722e86` |
| `sdk` | `2587a39ac2547a780ec0e4b77e22afab` |

Only `v4390912` (6.9.1) is listed.

## Shaders

3,228 shaders (compute 20, geometry 1, pixel 1,589, vertex 1,618): 3,217 from Unity's Shader objects in the Addressables bundles under `Data/StreamingAssets/aa/Switch`, 11 GLSLC outputs in `main`. The targeted split reads 287 of the 5,291 RomFS files, and its four tables are the full split's byte for byte.

## Memory

A 5 GiB block with a 4.375 GiB alias region and 16 MB of system resource, the survey's guess. With `address_space 39` the game gets the Switch's 64 GB alias region, reserved without commit; it mapped up to 3.2 GB of it.

## Open

- The add-on songs were not looked at one by one.
- Online features cannot work: Peanuts is always offline.
- Not run on another phone or another driver.
