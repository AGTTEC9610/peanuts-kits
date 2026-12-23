# Tales of Vesperia: Definitive Edition
<!-- games table row: build=1.0.2 (v131072) | sdk=5.4.0 | engine=not identified -->

Switch update 1.0.2 (v131072), SDK 5.4.0, NVN graphics. Modules: `main` and `sdk`. The engine is not identified.

## Status

A fresh-cache Turnip run of 13 minutes from an empty save: the title, New Game, the opening scenes (skipped) and about 12 minutes of play from the first player control (frame 4,621, 81 s), walking the first areas, menus and saves. It ended when the player stopped it, with no crash and no `[RED]` line.

At the game's own 60 fps (Game owned, the only rate offered): median frame time 16.45 ms, 115 of 47,699 frames over 16.7 ms, slowest 262.6 ms (frame 22,365, a game thread busy for 274 ms; no new pipeline in any of the 78 long frames). 143 pipelines were made from the empty cache. Game speed: 89 s of the game's play-time clock in 90 s on a stopwatch, on one map with the menu opened at each end. Peak memory footprint 3,350 MiB.

The .nup held both DLC (`01002C0008E53001`, `01002C0008E53002`), and the game was given both.

Checked again after the profile format change (schema `0x98e1973d`): a pack made again and an app built from this branch on current `dev`, Turnip, about 5 minutes of play (17,387 frames on screen, 7 dropped). 60.8 fps median (60.3 lowest of 20 readings), frame time p95 16.49 ms, 21 long frames, slowest 355.7 ms (frame 991, while loading). Peak memory footprint 3,297 MiB. 143 pipelines made, no crash and no `[RED]` line; the player stopped it.

## Tested on

AYN Odin 3, Snapdragon 8 Elite (Adreno 830), 16 GB, Android 15, Turnip v27.0.0-R4 (Mesa 27.0.0-devel, git-dbfb907dbf).

## Builds

| Update | System build | main build ID |
|---|---|---|
| 1.0.2 | v131072 | `f244b656b1cafe524a99994655970c3e` |

The base game's own main is not listed: the profile covers update 1.0.2 only.

The full split (30.9 s) and the targeted split (0.8 s, 3 of 4,749 RomFS files) found 1,008 shaders (499 vertex, 505 pixel, 4 geometry). The map, facts, shader pairs and pipeline pairs matched byte for byte.

## Memory

The game asks for a 2.81 GB heap (`SetHeapSize 0xb4000000`, seen on an Odin 3 run). The heap check fits it in a 2.875 GB heap region (`mem_alias 0x68000000`) inside the 5 GB reserve. The NPDM declares 16 MB of system resource and a 39-bit address space.

## Frame rate

The game asks for 60 fps itself (swap interval 1), and the profile leaves its own pacing (Game owned). No other cap is offered.

## Open

Not run on the head build: Qualcomm's system driver, docked mode, and play past the first areas. Companion support was not tested.
