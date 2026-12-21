# SHINOBI: Art of Vengeance (`010046701B488000`)
<!-- games table row: sdk=18.3.5 | engine=Unity 2021.3.45f2 IL2CPP, Wwise -->

## Status

Update 1.21 reaches gameplay on the AYN Thor Max with and without add-ons using PC-built packs. The game recognizes all four add-ons together. The sparse base requires the update.

The game controls frame pacing. This kit offers no extra frame-rate caps because game speed at other rates has not been measured. With all four add-ons, the median game rate was 59.8 fps. Across 177 timing windows the median p50 was 16.73 ms and the median p95 was 17.82 ms. The longest frame was 1,597,956.46 ms across a background and resume interval. Outside the three resume gaps the slowest frame was 418.54 ms at startup.

## Tested on

- AYN Thor Max, Snapdragon 8 Gen 2, Adreno 740, 16 GB, Android 13. PurpleVK Turnip T31v2, 27.0.0-devel (`4679de8e41`).
- On 2026-12-21 the player played over ten minutes of the main game through the first named boss (Kozaru) with all four add-ons installed and visible. DLC-specific gameplay was not played. The host at `ba5eb6f58a8e` passed four add-ons to the game. The run used a test APK and the PC-built pack. Its profile and shader tables match this kit except for the optional-key list, which affects preparation without add-on 2. The launcher reported the game stopped, but the log digest marked the capture as cut short.
- The 2026-12-20 run without DLC used a separate shader map with only the base and update keys. Gameplay resumed after sleep. Median game rate was 59.8 fps. Outside the sleep window, the median p50 was 16.73 ms and the slowest frame was 438.78 ms at startup.
- Apple Silicon Mac. Separate clean builds using the unified tables with zero and four add-ons passed Vulkan 1.3 validation during translation and library readback.

## Builds

| Version | Main build ID | Engine |
| --- | --- | --- |
| 1.21 (`v262144`) | `3F3A13A214350F46753AD9C286D7A19F` | Unity 2021.3.45f2 IL2CPP, SDK 18.3.5 |

The game uses NVN and loads NintendoSDK_movie in `subsdk0`.

## Open

- The exported `.pnk` has not been loaded or built on the device. Fresh-cache status, exact time past the first scene and game-clock speed were not established by the PC-pack runs.
- Individual add-on gameplay, partial add-on sets, save reload and the Qualcomm system driver remain untested.

## Shaders

The full split with all four add-ons took 21.42 s. The targeted pass took 11.21 s and scanned 146 of 773 RomFS files. All five generated tables matched byte for byte.

| Input | Shader keys | Vulkan modules |
| --- | ---: | ---: |
| Base and update | 5,674 | 6,419 |
| Base, update and all four add-ons | 5,702 | 6,449 |

The two full splits differ by 14 vertex and 14 pixel shaders, all from add-on 2 (`010046701B489002`). Only these 28 keys appear in [shader_optional.tsv](shaders/base/shader_optional.tsv). Without add-ons the packer falls back to a full scan and excludes the absent keys. Both packs contained exactly the keys found in their respective splits.

## Memory

The NPDM specifies 39-bit addressing and a 16 MiB system resource. The rewritten modules give `mem_used` of 116 MiB using `games/profile_guess.py`. The logged guest layout matches the 64 GiB virtual alias region, 256 MiB stack and 128 MiB heap. The application pool uses the 3,285 MiB default. The largest logged alias mapping reached 2.50 GB with add-ons. The sampled footprint peaked at 2,761 MiB with all four add-ons and 2,542 MiB without them. The minimum heap requirement remains unknown.
