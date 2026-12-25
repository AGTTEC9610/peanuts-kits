# Persona 5 Strikers

The base title ID is `0100801011C3E000`. The Android profile targets base 1.0.0 (`v0`), main build `c4df04f647bdc727926348bd9a9918c8`. The game uses Koei Tecmo's KTGL/MOTOR engine with NVN and Nintendo SDK 8.3.2. It loads `main`, `subsdk0` (NintendoSDK movie), and `sdk`.

## Status

Verified playable on Android with Turnip 27.0.0-R2 at both default 30 fps and selectable 60 fps (`1.00x` real-time pace), with on-device Direct NSP Prepare, hardware movie decoding, live `60 -> 30 -> 60` switching, and active Shibuya Crossing musou action combat tested with zero graphical glitches.

## Tested on

- **AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, Android 13) - Turnip 27.0.0-R2 (`0x6863063`):**
  - On-device Direct NSP Prepare (base `v0`, zero `.nup` copy): code conversion succeeded in `1 s` (exercising the `patch_nso.py` scheduled jump-table fix on-device); full Prepare completed in `8 min 51 s` (`23,092` of `23,092` shaders, `0` missing).
  - First-boot shader prewarm compiled `2,653` shader programs in `41.6 s` (`0` failed, cached on disk).
  - 20-minute session (`64,500` logged frames, `> 11 min` active controllable gameplay in Shibuya Crossing horde combat and prologue escape: 50+ simultaneous enemies, Light/Special combos, Dodge, Jump, Arsene Persona Summon wheel, `X+A` Showtime ultimate attack, anime opening movie, Pause overlay, live `60 -> 30 -> 60` switching) with zero crashes and zero visual glitches.
  - SurfaceFlinger `--latency` at 60 fps (`fps_cap=60`, active Shibuya Crossing horde combat): `59.22 fps` (`33.20 s`, `1,967` frames, `p50=16.67 ms`, `p95=16.67 ms`, `p99=33.33 ms`, `max=33.33 ms`, `98.7%` 1x on `60.00 Hz` panel, `0` stalls > 100 ms).
  - SurfaceFlinger `--latency` at 30 fps (default, active combat): `30.00 fps` (`32.50 s`, `976` frames, `p50=33.33 ms`, `p95=33.33 ms`, `p99=33.33 ms`, `max=50.00 ms`, `99.6%` 2x, `0` stalls > 100 ms).
  - `1.00x` real-time game speed at 60 fps confirmed via both paired 1.0 s camera rotation at 60 fps vs reverse 1.0 s rotation at 30 fps returning to the exact starting angle and host audio pace log (`0.990` of real time, tempo `0.992`).
  - Pipelines / audio / memory: `449` graphics + `206` compute pipelines (`0` failed), `410,000` audio device callbacks (`0` underruns), peak footprint `3,160 MiB`.
- **AYN Odin 2, Turnip 27.0.0-R2, 2026-12-11, app built from `dev` `63283eb60` with this profile:** base 1.0.0 imported and prepared by the app (`23,092` shaders, about 12 minutes), New Game on an empty save to control in Shibuya Crossing at 212 s, then about 11 minutes of fighting and walking (Shibuya Crossing, Station Square, the Yongen-Jaya backstreets, the attic). `29.92 fps` over 724 s at the 30 fps cap, longest gap 200 ms; 3.5 to 3.8 GB PSS; sound median 3 ms behind the picture, 4 underruns, all at the start; no crash.
- **AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, Android 13) - Qualcomm system driver (`1a285a84ae`):**
  - Booted cleanly through logos and opening movie to the animated campervan title screen at `59.5-60.1 fps` (`299/300` frames on the grid, `p99=16.67 ms`, `70` graphics + `11` compute pipelines, `0` failed, `1,387 MiB` footprint, zero visual glitches).

## Builds

- Base `1.0.0` (`v0`): `main=c4df04f647bdc727926348bd9a9918c8`, `subsdk0=721b196b95fde7248f270bdbcad7ac53`, `sdk=0444aea83c4abc8f12a7ac7ba5c0dd3a`.
- Full shader split: `23,092` shaders (`196` compute, `18` geometry, `11,439` pixel, `11,439` vertex; `2,653` variation pairs).
- Targeted Fast Prepare (`DM_SPLIT_TARGETED=1`): matches full split byte-for-byte (`11.8 s` targeted vs `15.3 s` full on PC).

## Open

- The jump table at `main+0x496f20` (a table-base register copy between `ldrsw` and `add`) needs igawa6/peanuts-native#1412, which landed on 2026-12-09.
- No run yet of the `.pnk` made from this kit, and no smoke route (`smoke.tsv`): the recorded run is linked in the pull request that added the kit.
- Qualcomm system driver: logos, opening movie and title screen only, gameplay not run.
- Only base `1.0.0` (`v0`) is profiled.
