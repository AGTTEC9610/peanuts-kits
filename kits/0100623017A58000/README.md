# Alan Wake Remastered

<!-- games table row: sdk=13.3.0 | engine=Remedy engine -->

## Status

Experimental Android profile for Alan Wake Remastered update 1.0.1. This profile uses the shared Remedy RFX shader reader (landed in #2935). Resolution and presentation stay at the game's defaults. Turnip is recommended for testing.

## Tested on

Profile-only QA build `b282d866`, AYN Thor (Snapdragon 8 Gen 2 / Adreno 740, 16 GB RAM, Android 13), system Qualcomm Vulkan driver `512.676.53`: fresh on-device Prepare built a new pack (2,265 of 2,265 shaders; 17 s). New Game with an empty test save passed the five-input smoke route and reached frame 1,200 within 90 seconds. Manual play reached player control and wrote a checkpoint; Continue loaded that checkpoint and movement worked. Two graphics pipeline creations returned `-13` on the system driver. They did not block this route; wider rendering coverage was not tested.

Earlier combined build (`1add17a`), AYN Thor, Snapdragon 8 Gen 2 / Adreno 740, Android 13, PurpleVK 26.3.0-devel (`62ac221a33`): on-device Prepare generated a new pack, compiling all 2,265 shaders without cached entries. The tested five-input route exceeded 1,200 frames within 90 seconds, reached player control and wrote a fresh checkpoint. Continue loaded from that checkpoint and the same pack. That run was on the earlier combined branch, not the profile-only QA build.

The full and targeted shader splits took 217.18 s and 2.12 s respectively; all five generated tables agreed byte for byte.

## Builds

Switch title ID `0100623017A58000`, update 1.0.1 (v65536), SDK 13.3.0. Main build `6520258d00aea915839f16acdcf00682`, SDK build `2bf3519216f5b9d3e8ce26863c2e98b6`. The base build has not been surveyed.

## Shader containers

Remedy's RFX containers put each NVN code area immediately before its control section. Records need not be word-aligned. The reader uses the code length in the control section and verifies the pair instead of looking for the closest aligned header. The profile tables cover 2,265 shader keys: 1,658 pixel, 603 vertex and 4 compute.

## Open

The base build and measurements of the provisional pool reservations (`mem_reserve` and `mem_alias`) are not verified. The cause and wider visual impact of the system-driver pipeline errors are not known.
