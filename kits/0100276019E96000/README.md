# The War of Genesis: Remnants of Gray (창세기전 ~회색의 잔영~)
<!-- games table row: sdk=15 | engine=Unreal Engine 4 -->

**Provisional profile derived 2026-12-14; diagnostic kit only.** No profile exists for this title
(`0100276019E96000`) in Peanuts Native or nx2android. It was written so the game can be tried on a
player's own phone through an unsigned build kit (Peanuts Native 0.2.1), as a diagnostic.

## Status

A first Peanuts build (kit 1.0.0, the player's damaged base NSP) full-scanned 52,569 shaders
(vertex 7,974, pixel 43,822, compute 697, geometry 76) and stopped at the compare step, as a
profile without tables does; 7 animation files in the pak did not decode. The player then got a
clean XCI base plus update v65536: nx2arm built it and the game runs there. Kit 1.0.1 registered
v65536 on the base build IDs and stopped wrong_version (the update replaces `main`); kit 1.0.2
left v65536 unregistered so Build anyway was offered, and that run (2026-12-14, Z Fold6)
rewrote the code, full-scanned cleanly — 57,638 shaders (vertex 8,577, pixel 48,280, compute
697, geometry 84), no unreadable files — and stopped at the shaders step for want of
`shader_pairs.tsv` in the profile. Kit 1.0.3 registers v65536 with the measured build IDs and
carries the recovered split tables, so the next build should targeted-split and translate. The
kit is data only (no `patches.py`, no `patches.tsv`), which is what makes an unsigned kit able
to add this title at all.

## Tested on

Samsung Z Fold6 (SM-F956N, Snapdragon 8 Gen 3, 12 GB, Android 17), Peanuts Native 0.2.2.1, Turnip Adreno T30: about 16.3 minutes at a median 60.0 fps (`DM_FPS_TARGET=60`), frame generation off, no mods, no crash (2026-12-20; details under Device run below). Earlier evidence: nx2arm survey and build logs (2026-12-14) of base 1.0.0 (v0). Qualcomm's own driver not run.

## Builds

- v0, 1.0.0: `main=e1d8c02bb74556a42f55893c43888e76`,
  `subsdk0=34577ede441d6dddaa1af845b7869356` (NintendoSDK_movie),
  `sdk=d5a1029a57d8cd4fdf4eacad87b0cfd0`. All three measured in the survey log.
- v65536, 1.1.0 (display version measured in the Peanuts log; first assumed 1.0.1):
  `main=ec983b9153629ac8ea89fa9dd1926c5c` (replaced by the update, measured 2026-12-14),
  `subsdk0` and `sdk` unchanged from v0 (the rewrite log keeps both).

## Open

- Boot, play, frame rate, driver behaviour in Peanuts Native: nothing has run. The game is 30 fps
  on the Switch with three graphics modes; the profile offers no frame-rate row until a device run
  measures one.
- Memory values are guessed (below), `sys_resource` included.
- Shader tables: recovered from the v65536 full scan (57,638 shaders) and in the profile from
  kit 1.0.3; `pso_manifest.tsv` is empty (no prewarm recorded), so first-run pipeline compiles
  are expected. The v0 base alone has no tables of its own; `shader_versions` names v65536.

## Measured vs guessed

Measured (nx2arm survey, 2026-12-14): title and program ID, display version 1.0.0, the three module
build IDs, SDK 15, modules `main subsdk0 sdk`, one Unreal pak at
`WOGR_Renewal/Content/Paks/WOGR_Renewal-Switch.pak`, RomFS 9 files about 11.3 GB, no top-level
BNSH/BAHS (shaders inside the pak), `nn::ro` imported with no `.nro`/`.nrr` in the RomFS.
Measured (Peanuts Build-anyway log, 2026-12-14): update v65536 is display version 1.1.0 with
`main=ec983b9153629ac8ea89fa9dd1926c5c`, `subsdk0`/`sdk` unchanged; the clean dump's split found
57,638 shaders with no unreadable files, and code rewrite of the update main completed.

Guessed, from the closest profile, One Piece Odyssey Deluxe Edition (`0100D9601A994000`: Unreal
Engine 4.25, SDK 15.3.0, the same `subsdk0` and `sdk` builds, base v0, provisional, its survey
memory keys held on a device): `mem_reserve`, `mem_alias`, `mem_stack`, `app_pool`, `sys_resource`,
`zip_store`, `shader_groups`. None of these is measured for this title.

- `shader_files.tsv`: no full split with `DM_SPLIT_FILES` yet, so Prepare scans every game file.
- Smoke route (`smoke.tsv`): none; no gameplay video was recorded to write one from.
- Qualcomm's own driver; save/load; memory peak; game-speed check; a long session; Mac/iPhone.
- New profile format: kit rebuild and a test with an app built from current dev (0.3.0 is the first release that reads it) still to do.

## Device run 2026-12-20

Played on the device 2026-12-20 (Peanuts Native 0.2.2.1, profile imported as an unsigned build kit, frame generation off, no mods, `DM_FPS_TARGET=60`): about 16.3 minutes at a median 60.0 fps, no crash, ended by the player. The run's log and its fresh-cache `vk_pipelines.keys` (320 keys, Turnip T30) are attached to the pull request. No gameplay video was recorded. Note: `shader_map.tsv` is 10.6 MB, over the 10 MB file guideline; it is the split's output verbatim (57,638 shaders) and a `shader_seen.tsv` may be the answer if maintainers prefer.

Not checked: Qualcomm's own driver; save/load in this run; a smoke route (`smoke.tsv` missing, and no video to write one from); `shader_files.tsv` (no full split with `DM_SPLIT_FILES` run yet, so Prepare scans every game file); memory peak and game-speed (10 game seconds) measurement.
