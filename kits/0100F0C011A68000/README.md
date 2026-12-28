# Tales from the Borderlands (`0100F0C011A68000`)

<!-- games table row: sdk=11.4.3 | engine=Telltale Tool -->

Base `v0` (`1.0.0`). Telltale Tool with NVN graphics.

## Status

Boots and plays on Android. On a Retroid Pocket 5 (Snapdragon 865, Adreno 650) with Mesa Turnip it boots, passes the title screen, and plays the opening gameplay at 60 fps (frame times around 16.6 ms; 33.3 ms at the 30 fps cap) with all 7,028 shaders compiled and saving working cleanly. Not run on Mac.

## Tested on

- Retroid Pocket 5 (Snapdragon 865, Adreno 650, 8 GB RAM, Android 13) with Mesa Turnip and Qualcomm system driver.

## Builds

| Module | Build ID |
| --- | --- |
| `main` | `818c98b88546056103f16182231978c8` |
| `sdk` | `d9add76fc264863d85fbbd1d70076c76` |

## What it needs

| Setting | Where | Why |
| --- | --- | --- |
| `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | `game.tsv` | Standard Telltale Tool memory layout |
| `modules main sdk` | `game.tsv` | Two modules in the NSO set |
| `shader_groups /=romfs` | `game.tsv` | Groups the `.ttarch2` archives under `romfs` |
| `fps_limit_present 1`, `fps_limit_max 120` | `game.tsv` | Exposes the engine's frame rate limiter options |

## Files and shaders

- RomFS: 87 `.ttarch2` and movie files.
- `shader_split.py` found 7,028 shaders: 69 compute, 5,822 pixel, 1,137 vertex (all from `romfs`), 69 compute shader answers, and 0 variation pairs.

## Open

- System Adreno driver run and later episodes remain untested.
