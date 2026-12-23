# Puyo Puyo Tetris 2 (`010038E011940000`)
<!-- games table row: sdk=10.4.0 | engine=SEGA, CRIWARE -->

## Status

Provisional Android profile for update 1.3.2 (`v524288`). SDK 10.4.0, NVN and CRIWARE. Memory values are survey estimates.

The static split found 696 Needle shaders in `main`: 29 compute, 353 pixel and 314 vertex. The update's 727 PACx archives were also checked offline, including 670 data blocks. Their roots and data blocks use stored bytes or raw DEFLATE. The existing PACx reader expects the LZ4 chunk-table layout and reports these archives as unreadable. The separate audit found no additional shader keys in them.

On Apple silicon, the full split took 1.59 s and the targeted split took 0.47 s. The shader map, facts, shader pairs, pipeline pairs and file list matched byte for byte. The Vulkan build translated all 696 keys, and all 899 SPIR-V modules passed validation for Vulkan 1.3.

The 1.3.2 pack also builds with the base and update alone. The no-DLC split produced the same shader keys and tables, and the two Vulkan libraries matched byte for byte. The with-DLC run reported one add-on and the no-DLC run reported zero. On Turnip, the no-DLC pack reached Tetris Marathon and played for at least 20 seconds on the match timer, near 60 fps.

At the default 60 fps cap, offline Tetris Marathon on Turnip 27.0.0-R2 with one add-on ran for at least 10:22.94 across two rounds (7:39.88 and 2:43.06). Across 10:09.13 of sampled in-match play, Android SurfaceFlinger reported 59.95 fps, with a 16.68 ms median and 16.69 ms slowest display interval. The match clock ran at 99.8% of wall time, excluding the gap between rounds. The log sampled a peak process footprint of 1100 MiB.

## Tested on

Static analysis on macOS. On AYN Thor (Android 13, Adreno 740) with the system Qualcomm Vulkan driver 512.676.53, update 1.3.2 reached offline Tetris Marathon and played through at least 22 seconds on the match timer. Over frames 1501 through 2700, all four 300-frame windows had a 16.68 ms median frame time and the slowest frame was 21.28 ms. The collected log reaches frame 5700 and reports a peak footprint of 1106 MiB. No crash or missing shader was reported in that interval.

On the same Thor, Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33, driver ID 18, Vulkan 1.4.359) rendered the title demo, menus and at least 43 seconds of Tetris Marathon with Arle at level 1. The sampled Marathon frames ran near 60 fps. The collected run reported no crash or missing shader. No dark marks like those seen on the system driver were visible in the sampled Marathon screenshots.

The longer run used the same AYN Thor (Snapdragon 8 Gen 2, 16 GB RAM) with Turnip 27.0.0-R2 (Mesa 27.0.0-devel, git-2648b2059f, driver ID 18, Vulkan 1.4.367). The first round reached level 13 with 121 cleared lines. The session log reported no crash, missing shader or Vulkan device loss.

A scripted smoke run on Turnip used a separate empty save. It accepted the test input at step f900 under the old Android input counter, reached the attract demo and passed 2400 presented frames within 55 seconds. The route uses f450 with the corrected counter.

## Builds

| Version | Module | Build ID |
|---|---|---|
| 1.3.2 (`v524288`) | `main` | `a9c09323f3a22b548bce4b733a0561ad` |
| 1.3.2 (`v524288`) | `sdk` | `204eaef83fe5e5617d0787c8ef01a080` |

## Open

- Intermittent dark square and triangular marks were visible inside some yellow and cyan blocks during Tetris Marathon on the system driver. The captured frame and its log do not identify the cause. Those marks were not observed in the short Turnip run. Their cause and reproducibility are open.
- Audio by ear and shader coverage outside the tested route.
- Base 1.0.0 and the Skill Battle Booster Pack's behavior.
