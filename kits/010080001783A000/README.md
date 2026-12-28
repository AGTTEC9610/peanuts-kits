# SD GUNDAM BATTLE ALLIANCE (`010080001783A000`)
<!-- games table row: sdk=13 | engine=Unreal Engine 4.27 -->

## Status

Provisional profile. The diagnostic kit's Build-anyway run (2026-12-14) rewrote the
update 1.4.0 modules and its split found 29,838 shaders inline in the cooked
packages where nx2arm had found no shader code archive; it stopped at the shader
step for the then-missing `shader_pairs.tsv`. This kit carries those tables and the
measured build row, so the next build should translate and pack. Nothing has run in
Peanuts Native yet.

## Tested on

Samsung Z Fold6 (SM-F956N, Snapdragon 8 Gen 3, 12 GB, Android 17), Peanuts Native 0.2.2.1, Turnip Adreno T30: about 13.4 minutes at a median 60.0 fps (`DM_FPS_TARGET=60`), frame generation off, no mods, cheats registered but none enabled, no crash (2026-12-20; details under Device run below). Qualcomm's own driver not run. The player's dump: base XCI v0 (AS), update 1.4.0 (v458752), about
21 DLC (all tiny unlock NSPs, taken in as aoc), on a Samsung Z Fold6 (SM-F956N),
Peanuts Native 0.2.1, direct NSP/XCI load. Split: 118 RomFS files, 29,838 shaders
(vertex 8,654 / pixel 20,442 / compute 694 / geometry 48), no unreadable files,
sources under `Gus/Content/Paks/pakchunk*-Switch*.pak`.

## Builds

| Version | Module | Build ID |
|---|---|---|
| 1.4.0 (v458752) | `main` | `9aa43e51d52f9da23b520a57ddb595d4` |
| 1.4.0 (v458752) | `subsdk0` | `d0f13015e5badf2243d60a2bc9b978dd` |
| 1.4.0 (v458752) | `sdk` | `3644a6760469451cabc99f00c540acc2` |
| 1.0.0 (v0) | — | unmeasured, not registered |

Measured from the nx2arm survey (2026-12-14): Unreal Engine (PC release is 4.27.2),
SDK 13, modules `main`/`subSDK0` (NintendoSDK_movie)/`sdk`, `nn::ro` imported with
no `.nro`/`.nrr` in the RomFS, 101 potential Unreal paks, no top-level BNSH/BAHS.

## Open

- First run: whether the guessed memory rows start the game, frame rate, driver.
- Memory rows are CRISIS CORE –FINAL FANTASY VII– REUNION's (`01004BC0166CC000`,
  UE 4.27, SDK 13.3.0, IoStore), unmeasured here. No frame-rate row yet; an
  FPSLocker patch exists for this title and its main hash prefix matches 1.4.0.
- Base v0 build IDs unmeasured; only the update build is registered.

- `shader_files.tsv`: no full split with `DM_SPLIT_FILES` yet, so Prepare scans every game file.
- Smoke route (`smoke.tsv`): none; no gameplay video was recorded to write one from.
- Qualcomm's own driver; save/load; memory peak; game-speed check; a long session; Mac/iPhone.
- New profile format: kit rebuild and a test with an app built from current dev (0.3.0 is the first release that reads it) still to do.

## Device run 2026-12-20

Played on the device 2026-12-20 (Peanuts Native 0.2.2.1, profile imported as an unsigned build kit, frame generation off, no mods, cheats registered but none enabled, `DM_FPS_TARGET=60`): about 13.4 minutes at a median 60.0 fps, no crash, ended by the player. The run's log and its fresh-cache `vk_pipelines.keys` (512 keys, Turnip T30) are attached to the pull request. No gameplay video was recorded.

Not checked: Qualcomm's own driver; save/load in this run; a smoke route (`smoke.tsv` missing, and no video to write one from); `shader_files.tsv` (no full split with `DM_SPLIT_FILES` run yet, so Prepare scans every game file); memory peak and game-speed (10 game seconds) measurement.
