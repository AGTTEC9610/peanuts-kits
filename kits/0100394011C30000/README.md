# Scott Pilgrim vs. The World: The Game (`0100394011C30000`)
<!-- games table row: build=v196608 | sdk=10.6 | engine=Onyx (Ubisoft), native NVN -->

The Complete Edition, update v196608 over the base game. Ubisoft's Onyx engine, native NVN, SDK 10.6. Modules `main` and `sdk`; `subsdk0` (GLSLC) is not loaded. The build is named by its package version, because the display version was not in the files this kit was made from.

## Status

Tested on a Galaxy S20 FE (SM-G780G, Adreno 650, Android 13) with Turnip T31v2 and a test app built from Peanuts Native `dev` 15348bac7:

- The intro, the menus, character select, the map, then about 8 minutes in the first street of the first level with scripted button presses: fights with several groups of enemies, thrown objects, lost lives, a Game Over, Continue and the level again.
- 60 fps median. In the level the frame time is 15.9 ms at the median and 24.3 ms at p95: on the phone's 120 Hz screen about 85% of the frames stay for two refreshes, 7% for one and 7% for three. Loads show single long frames, the longest 4.7 s.
- GPU busy 8.7 ms at the median, 1.3 GB of memory at the peak, 10 pipelines and none failed. Android's thermal status rose to 3 (severe) and the speed held. No crash.

All 34 shaders are converted: 30 from `main`, 4 from `enginedata`.

## Frame rate

The kit leaves the game at its own 60 fps. The game steps once per drawn frame, so a higher cap alone makes it run too fast: at 120 fps Scott walks at 818 to 851 px/s instead of about 415, and his standing animation loops in 0.32 s instead of 0.63 s.

## Open

1. Bosses, everything after the first street, longer sessions, co-op and online play. A first start with an empty pipeline cache was not measured.
2. Other GPUs and Qualcomm's own driver.
3. The memory keys are the survey's guesses. They were enough for what was played.
