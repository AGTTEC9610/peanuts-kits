# Atelier Ayesha: The Alchemist of Dusk DX (`0100D9D00EE8C000`)
<!-- games table row: sdk=8.2.1 | engine=Gust's engine on Koei Tecmo's KTGL -->

Base game (`v0`, 1.0.0), USA release, SDK 8.2.1. Gust's engine on Koei Tecmo's KTGL on NVN. Modules `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

Boots through logos and the title screen into New Game intro, opening movie playback, and 3D gameplay (`fps_limit 60`). On Qualcomm system driver (500 s / 30,122 frames), 3D gameplay runs at full speed (60.4 fps, `1.00x` game speed); the `frame interval` p99 across 300-frame windows was 16.79–17.60 ms (footprint 509–534 MiB).

On Turnip (`TurnipZ_v0.5.0`), the Android smoke route (`smoke.tsv`, fresh save `new`, `android_reach 1200@55`) reached frame 1,943 in 65.0 s through the 30 fps title/intro sequence (30.07 fps, median 33.35 ms, p95 36.66 ms). No crashes or missing shaders (`0` not in library).

## Tested on

AYN Odin2 (QCS8550 / Snapdragon 8 Gen 2, Adreno 740, 11 GiB RAM, Android 13), Qualcomm system driver and Turnip (`TurnipZ_v0.5.0`, `Turnip_Gen8_V39-patched`).

## Builds

| Version | Display | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v0` | 1.0.0 | `b9146e1cad9e36ba61c7dad612156f04` | `60c6edbbfcebd4176cc301d5d9cb5a6f` | `5fd4f531c1195e9e5510c9e73f22cd39` |

## Shaders

- 264 shaders (157 pixel, 107 vertex; 238 from `Res/`, 26 from `main`; 107 single-stage vertex variation pairs).

## Memory

- 4 GB layout (`mem_reserve 0x100000000`, `mem_alias 0x10000000`, `sys_resource 0x0`): NPDM declares 0 MB system resource (`IsVirtualAddressMemoryEnabled` false), matching Atelier Ryza DX (`0100199023B2E000`).

## Open

- Turnip 27.0.0-R2 specifically was not tested (tested on `TurnipZ_v0.5.0` and `Turnip_Gen8_V39-patched`).
- Extended late-game / battle play on Turnip and DLC packs were not tested.
