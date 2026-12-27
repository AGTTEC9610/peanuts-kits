# Darkest Dungeon II
<!-- games table row: sdk=19.3.14 | engine=Unity 2022.3.62f2 IL2CPP, FMOD | comment=PEANUTS: Peanuts-only profile -->

Updates `v655360` (display 1.1.0, SDK 19.3.14, Unity 2022.3.62f2) and `v589824` (display 1.0.9, SDK 17.5.3, Unity 2022.3.16f1). Red
Hook Studios' **Unity IL2CPP** game (URP) on **NVN**, with FMOD (`.bank` files) and `NintendoSDK_movie` (`subsdk0`). Modules `main`,
`subsdk0` and `sdk`. Each update carries the whole game: the base game (`v0`) is needed only to import it. No game code is cut and no host rule is added; the SDK's own cuts for this `sdk` build
(`packer/sdk_patches.tsv`) apply as for every game with it.

## Builds

| Version | main | sdk | subsdk0 |
|---|---|---|---|
| `v589824` (1.0.9) | `a7ea593d3e486245a597d98310c65b0b` | `311deab1f062b504f3d646a49ddcd4e8` | `2f9e7f4ec017bb00e214af7c2fd70f4b` |
| `v655360` (1.1.0) | `fc04d5f903b31d4ce629587766aa3d4d` | `871fb219c95d507fd5b45f667d51f9c1` | `b94b22a35b112945c8a43e9c40a93821` |

**Add-ons:** The Binding Blade (`0100E5E01C099001`), Inhuman Bondage (`0100E5E01C099002`), Infernal Supporter Pack (`0100E5E01C099003`)
and Hero Origin Pack (`0100E5E01C099004`). Their RomFS holds Addressables bundles and FMOD banks only, with no shader of its own: a split of
the update with all four add-ons finds the same 5,273 shaders, byte for byte the same tables. With the add-ons in the `.nup`, the game
offers their heroes (Duelist, Abomination).

## Shaders

The tables are 1.1.0's alone (`shader_versions v655360`): 5,281 shaders (vertex 2,572, pixel 2,576, compute 133) from its Unity bundles
and `globalgamemanagers` (`shader_split.py`, no `[RED]` line). 1.1.0's Unity made almost every shader anew: 143 of its keys are 1.0.9's.
A union with 1.0.9 first (10,411 shaders) makes the targeted split of either dump fall back to the full scan, since the first version's
keys must be in every later one; so 1.0.9 is a registered build outside `shader_versions`. Its Prepare scans every file, and that full
split makes the tables of kit 1.0.1 (5,273 shaders, the 1.0.9 tables) byte for byte (PC, 2026-12-27).

`shader_files.tsv` lists the 11 RomFS files that hold 1.1.0's shaders (of 1,159 with the add-ons), so a phone's Prepare of 1.1.0 scans
only those (targeted split): 2.9 s on a PC, 6 s on a OnePlus 13s, its tables the profile's byte for byte. For 1.0.9 (kit 1.0.1, the
same 11 file names of 1,043): the full split 8.4 s on a PC, the targeted one 3.7 s.

## Memory and frame rate

- **Memory:** the alias region is mapped up to 3.26 GB at most in 4 minutes of play (`[mem] alias region mapped up to`), under the
  profile's 4.38 GB `mem_alias`; the game also takes a 0.94 GB address region. `mem_stack` (256 MB) and `app_pool` (1 GB) are not
  measured (Open). Process memory footprint peak 2,049 MiB, GPU memory 472 MiB.
- **Frame rate:** the game asks for present interval 2 (30 fps) in play and steps by Unity's frame time. `present_interval display`
  presents every display tick; `fps_limit 60` with caps from 30 (`fps_limit_min`). At 60 on Turnip: 57.8 fps on average over 4 minutes,
  frame time median 16.69 ms, combat held 60 fps, the game at its normal speed. The GPU takes about 17.3 ms a frame in the inn, so
  busy scenes run in the 50s on an Adreno 740. Long frames of 100 ms or more are at the start, the save's load and scene changes only.

## Graphics

- **Turnip:** the scene draws as on the Switch.
- **Qualcomm's driver** (driver ID 8, 676.1 on an Adreno 740): the HUD draws, but the scene is covered by white and lavender blocks in
  combat and on the road. `DM_VK_NANSCAN` finds no NaN or Inf in any pass of a live run while the blocks show. In a replay of a captured
  combat frame, the URP Bokeh depth of field pass writes Inf and the bloom chain spreads it, but that capture holds 31 regions and its
  replay skips about 300 draws, so it is no evidence. The log has a note only this driver writes: `sampler ID 352: VkFormat 100 does not
  support its filter (min 3, mag 1); nearest sampling for this view` (R32_SFLOAT without linear filtering). Cause not found (Open).

## Tested on

- OnePlus 13s, 2026-12-27, update 1.1.0, kit 1.1.0 from its `.pnk` in Peanuts Native 0.2.3, Turnip Gen8 patched V41 (Mesa 27.0.0-devel,
  driver ID 18): built in 40 s; 14 minutes from the start of a run to the Shambler in The Tangled. 57.9 fps on average, frame time median
  16.61 ms, p95 16.74 ms; long frames of a second or more only while loading. Memory footprint peak 2,422 MiB, GPU memory 809 MiB; the
  chip reached 104 C. No `[RED]` line in play (the start's prewarm of the earlier runs' 1.0.9 pipeline keys names 64 shaders 1.1.0 lacks).
- OnePlus 13s and Galaxy S20 FE 5G (Snapdragon 865, Adreno 650), 2026-12-27, update 1.0.9, kit 1.0.1 from its `.pnk` in Peanuts Native
  0.2.3, Turnip: built in 23 s (over a 1.0.0 build) and 4 min 5 s (a first build, 92 s of it paused for heat); 7 minutes each, 58.6 and
  34.1 fps on average. The S20 FE's GPU takes about 32 ms a frame.
- OnePlus 13s (CPH2723, Snapdragon 8 Elite, Adreno 830, 16 GB, Android 17), 2026-12-22, kit 1.0.0 loaded from its `.pnk`, Mr. Purple
  Turnip T31v2 (PurpleVK 27.0.0-devel, driver ID 18), from a fresh pipeline cache, in play:
  - At 60: 6 minutes 38 s played, frame time median 16.61 ms, p95 16.86 ms, GPU busy about 10 ms a frame; a few busy stretches at 43 to 50 fps.
    Memory footprint peak 2,326 MiB, GPU memory 650 MiB. The chip reached 103 C and throttled twice.
  - At 30: 5 minutes 3 s played, 30.1 fps steady, frame time median 33.21 ms, p95 33.35 ms, 2.6 W, the chip at 64 C at most. Game speed at 30
    not checked (Open).
- Samsung Galaxy Tab S9 Ultra (SM-X916B, Snapdragon 8 Gen 2, Adreno 740, Android 17), 2026-12-22, the profile built into the test app:
  - Turnip v26.3.0-R1-OneUI (Mesa, Vulkan 1.4.354): title, the road, combat and the inn; about 4 minutes of play at 60.
  - Qualcomm's driver 676.1: about 6 minutes of play at the game's own 30 fps, with the blocks above.

## Open

- The blocks on Qualcomm's driver: cause not found.
- `mem_stack` and `app_pool`: not measured; no run faulted on either.
- Game speed at a 30 cap: not checked.
- Frame-rate caps between 30 and 60 (other than 30 and 60) are offered and not checked.
- Qualcomm's driver on an Adreno 8xx: not run.
- 1.1.0: memory not measured again; the Galaxy Tab S9 Ultra and Qualcomm's driver not run.
- iOS and macOS: not tested.
