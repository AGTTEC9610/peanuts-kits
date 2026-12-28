# Borderlands: Game of the Year Edition (`010064800F66A000`)

<!-- games table row: sdk=9.3.0 | engine=Unreal Engine 3 -->

Update `v131072` (`1.0.2`). SDK 9.3.0. Unreal Engine 3 with NVN graphics and Oodle-compressed `.xxx` packages.

## Status

Boots and plays on Android. On a Retroid Pocket 5 (Snapdragon 865, Adreno 650) with Mesa Turnip it boots, passes the title screen, and plays the opening gameplay at 30 fps with all 28,479 shaders compiled; saving fails on `nn::fs::SetFileSize`. Not run on Mac.

## Tested on

- Retroid Pocket 5 (Snapdragon 865, Adreno 650, 8 GB RAM, Android 13) with Mesa Turnip (Revision 9v2) and Qualcomm system driver.

## Builds

| Module | Build ID |
| --- | --- |
| `main` | `1c37c3673e0e4e7aadf7868078d55f63` |
| `sdk` | `230994acc1eb0f13878dd155361beff3` |

## What it needs

The profile was written from the survey and shader split:

| Setting | Where | Why |
| --- | --- | --- |
| `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | `game.tsv` | Standard UE3 memory layout |
| `modules main sdk` | `game.tsv` | Two modules in the NSO set |
| `shader_groups /WillowGame/CookedSwitch/GlobalShaderCache=global /WillowGame/CookedSwitch/=willow` | `game.tsv` | Groups the global shader cache and base game packages |

## Files and shaders

- RomFS: 1,173 files. Unreal Engine 3 DNBC shader caches inside `GlobalShaderCache-Switch.bin` and Oodle-compressed (`0x8C06`) `.xxx` packages under `WillowGame/CookedSwitch/`.
- `shader_split.py` with `unoodle` (`DM_OODLE_OOZ`) found 28,479 shaders: 27,227 pixel, 1,252 vertex. By source: `willow` 28,265, `global` 214. It found 2,504 variation pairs and 0 compute shaders.

## Frame rate

- **Current (Turnip, opening area):** locks to 30 fps (`present_interval = 2`) on Retroid Pocket 5.

## Open

- Saving fails in `nn::fs::SetFileSize` with `fs ftruncate fd failed errno=9` (`Result=0x2a2`, module 162, description 1).
- Tested on Turnip (plays at 30 fps); the system Adreno driver (Snapdragon 865 / Android 13) produces a black screen without creating Vulkan pipelines. Later campaign areas remain untested.
