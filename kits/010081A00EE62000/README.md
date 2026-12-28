# Boomerang Fu (`010081A00EE62000`)

## Status

Update 1.4.0 (`v1507328`) over the base game, SDK 18.3.5. Unity 2022.3.54f1 (IL2CPP) with FMOD on NVN. Modules `main`, `subsdk0` (`NintendoSDK_movie-18_3_5`) and `sdk`; both `sdk` and `subsdk0` match Monster Train 2 (`010051701FB46000`).

Tested on Realme GT 6 (`RMX3800`, Snapdragon 8 Gen 3, Android 16) with Peanuts Native 0.2.2.1 and Turnip Mr. Purple T30. Boots and plays smoothly into gameplay with no host changes required.

## Builds

| Version | Decimal | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| 1.4.0 | `v1507328` | `c530fe9c67acec89586494ff3ee3d31d` | `8a72a4dcbfd375d2952288284259da94` | `6075151627016eef437c1312f2e3ed56` |

## Shaders

10,273 shaders total (38 compute, 1 geometry, 5,119 pixel, 5,115 vertex; 10,262 from `Data/`, 11 from `main`; 5,118 variation pairs). Unity 2022.3.54f1 Shader and ComputeShader objects are parsed cleanly by `unityfs.py` with zero errors.

## Memory

`main.npdm` declares 16 MB of system resource (`sys_resource 0x1000000`), using the standard 5 GB virtual address block (`mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0x40000000`). Modules total ~155 MB (`main` 135.7 MB, `sdk` 12.1 MB, `subsdk0` 6.5 MB), so `mem_used` is set to 160 MB (`0xa000000`).
