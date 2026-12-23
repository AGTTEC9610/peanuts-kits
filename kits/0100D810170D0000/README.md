# Nine Sols (`0100D810170D0000`)

Profile and tests: [Peanuts Native #3336](https://github.com/igawa6/peanuts-native/pull/3336).

Update 1.5 (v327680) over the base game, SDK 18.3.2. Unity 2022.3.33f1 IL2CPP with FMOD and Wwise on NVN. Modules `main`,
`subsdk0` (NintendoSDK_movie) and `sdk`. Update 1.5 differs from 1.4 (v262144) only in `exefs/main.npdm`: the `main`,
`sdk` and `subsdk0` build IDs and all 1,017 RomFS files (size and SHA-256) are the same.

## Status

**Plays on one phone, on Turnip.** Packed on a Windows PC from the update's `.nup` with the current chain
(`pack_android.py`, shader chain 077302b21a05, Vulkan chain cbe3ef255d8a). On a Xiaomi 25053PC47G (`onyx_global`;
Snapdragon SM8735, 12 GB RAM, Android 17 / SDK 37) with the Turnip T31v2 Mr Purple driver (driver ID 18, PurpleVK
27.0.0-devel git-4679de8e41, driver version 0x6863063), 2026-12-16:

- **Update 1.5, Turnip run (2026-12-16).** A fresh-cache run along [`smoke.tsv`](profile/smoke.tsv) from a new save
  presented 16,839 frames in 4.8 minutes and reached the village, where the game showed its saving indicator. No `[RED]`
  line or crash. The 38 five-second pace windows after the intro movie averaged 58.5 fps (median 60.0, highest 60.1; one
  30.5 fps window at a scene load, the others 45.7 and above). GPU busy p50/p90 was 3.6-4.0 / 6.0-7.0 ms in the opening
  and 10.1 / 17.6 ms at the village; VmRSS at the village was 1.63 GB.
- **Update 1.5, current-dev retest (2026-12-21).** A test app built from dev `27454647a`, with the pack rebuilt with
  current dev, ran the same route on the Qualcomm system driver: 20,375 frames, median 60 fps (23 readings 33.4 / 60 /
  64.5), VmRSS 1.36 GB, no `[RED]` line or crash. It reached player control. The test app carried the profile; the kit
  was not loaded as a `.pnk` (the test app predates 0.2.3).
- **Update 1.4, the same game files except `main.npdm`.** A 20-minute session presented 72,884 frames with no `[RED]`
  line or crash. Its 225 five-second pace windows after the intro movie averaged 59.75 fps (median 60.1, highest 60.3;
  the low windows were scene-load pauses). At about 10 minutes, `/proc` VmRSS was 1.70 GB and `dumpsys meminfo` PSS
  1.90 GB.
- **Qualcomm system driver**, on update 1.4: the player saw small visual artifacts (see [Graphics](#graphics)). The
  current-dev 1.5 retest above ran on the system driver with no `[RED]` line or crash; the artifacts were not
  re-investigated.

## Tested on

- Xiaomi 25053PC47G (`onyx_global`), Snapdragon SM8735, 12 GB RAM, Android 17 (SDK 37), 2026-12-16 and 2026-12-21.
- Drivers: Turnip T31v2 Mr Purple toasty (driver ID 18) on 2026-12-16; the Qualcomm system driver (driver ID 8) on
  update 1.4 and the 2026-12-21 current-dev retest.
- Pack made by `pack_android.py` on a Windows PC, run from a `.nup` and a pack with the game update 1.5 (v327680); the
  2026-12-21 retest used the pack rebuilt with current dev.
- One phone only.

## Builds

| Module | Build ID |
|---|---|
| `main` | `0240741fc426c6c48310950073596c90` |
| `subsdk0` | `ca1378cdd05a63438ef12ee7fbd5ca9c` |
| `sdk` | `f118ae1c2e7728471aaf1a0d58484968` (the same build as The Hundred Line -Last Defense Academy-) |

## What it needs

| Setting | Where | Why |
|---|---|---|
| `modules main subsdk0 sdk` | [`game.tsv`](profile/game.tsv) | `subsdk0` is the movie module |
| `sys_resource 0x800000`, `address_space 39`, `mem_reserve 0x140000000`, `mem_alias 0x118000000` | `game.tsv` | the survey's guess (the NPDM declares 8 MB of system resource, virtual address memory, and `main` sets a heap); not measured |
| `romfs_marker Data/StreamingAssets/aa/Switch/defaultlocalgroup_assets_all_d02486a12686c23aa0b410df74d4eb20.bundle` | `game.tsv` | the survey's pick |
| `shader_groups /Data/=data` | `game.tsv` | the shaders are under `Data/` |

## Files and shaders

- RomFS of 1.5: 1,017 files, 5.01 GB. 16,985 shaders are under `Data/` (Unity Shader and ComputeShader objects in the
  player's serialized files and the StreamingAssets bundles, read through [`unityfs.py`](https://github.com/igawa6/peanuts-native/blob/dev/packer/unityfs.py));
  11 more are the player's GLSLC outputs in `main`.
- A full split with [`shader_split.py`](https://github.com/igawa6/peanuts-native/blob/dev/packer/shader_split.py) found **16,996 shaders** (8,452 vertex, 8,456
  pixel, 87 compute, 1 geometry), 8,455 variation pairs and no `[RED]` line. It wrote 23 observed RomFS files into
  `shader_files.tsv`.
- The Android pack on a Windows PC translated all 16,996 shaders and `spirv-val` accepted every module.
- Fast Prepare: the full split took 14.7 s on a Windows PC, and the targeted split with `shader_files.tsv` took 6.6 s;
  the four tables match the full split's byte for byte.

## Frame rate

No frame-limit rows: the game's own pacing (60 fps in the window) is what the runs used. The 1.5 run reached the village
with the smoke route; no game-speed (walk) test was made, so a cap is not offered yet.

## Graphics

The Qualcomm system driver draws small visual artifacts on the phone (seen on update 1.4; not investigated). The
`recommend driver.id=8 driver=18` row in [`game.tsv`](profile/game.tsv) recommends Turnip on the system driver. Turnip T31v2 is
the driver the 2026-12-16 runs used.

## Open

- Update 1.5 was run by the scripted `smoke.tsv` route to the village; manual play on 1.5, a fight, a save load and the
  later areas are not tested. The 20-minute session was on update 1.4.
- The memory keys are the survey's guess; the address region / heap check was not run.
- The base game alone was not tested.
- The system driver's small visual artifacts were not investigated; it ran the current-dev retest above. Turnip was
  not retested on the current-dev build.
- A frame rate cap was not tested.
