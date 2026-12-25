# Overcooked! All You Can Eat
<!-- games table row: sdk=10.4.1 | engine=Unity 2019.4 -->

## Status

I built 1.0.12 from the installed kit on an AYN Thor and served two orders in Intro Apocalypse. The castle and world map loaded. This run used two proposed changes to Peanuts Native. A stock app can still run out of memory during Prepare.

## Tested on

AYN Thor, Snapdragon 8 Gen 2, Adreno 740, 12 GB, Android 13, Turnip 27.0.0-R2. I imported the local 1.0.0 kit into a 0.3.0 development build with the [shader scan](https://github.com/igawa6/peanuts-native/pull/3599) and [Vulkan library](https://github.com/igawa6/peanuts-native/pull/3907) changes. Android scanned all 329 files and prepared all 520,394 shaders in one process. The four tables, seven packages and final library matched the desktop build byte for byte.

The 104,058,780-byte shader map is split across four files at row boundaries. Android joins them in order. The full and targeted desktop scans produced the same tables. See [the preparation issue](https://github.com/igawa6/peanuts-native/issues/2637).

On a fresh save I confirmed the player in the Android picker, switched chefs, chopped lettuce and tomato, and served the first two orders. I scored 32. The game used its own pacing and averaged 29.99 fps during 151 seconds of kitchen play. The kitchen timer counted down 20 seconds in 20 seconds. Peak sampled process PSS in the kitchen was 4,738 MiB. The full session included stalls outside those intervals. [Run log, screenshot, timings and Vulkan pipeline identifiers](https://gist.githubusercontent.com/Filip722/810226c8b5115ed757dabf867d9a573e/raw/983f8d3d312b5c6f16a63b9ae20d81aa80298482/Overcooked-AYCE-1.0.12-Turnip-R2.zip).

## Builds

| Game version | System build | main build ID |
|---|---|---|
| 1.0.12 | v786432 | `5582cbf6d1a747428e93752eaee8d5c3` |

## Open

The first star takes 40 points. I haven’t tested 1-1, sustained play, co-op, the Swedish Chef add-on, audio or the system driver. The heap and alias sizes are estimates. Check Prepare again when both core changes ship.
