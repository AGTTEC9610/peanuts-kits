# LIVE A LIVE (`0100C29017106000`)
<!-- games table row: sdk=12.3.2 | engine=Unreal Engine 4 -->

## Status

Provisional profile, stage 2. No profile in Peanuts Native or nx2android
for either region release. The diagnostic kit's first on-device build
(2026-12-19, Peanuts Native 0.2.2.1, Z Fold6) scanned the base v0
(1.0.0, JP) XCI, wrote the shader tables, and stopped at the pack step
as designed. This profile carries those tables and the measured build
row, so the next build produced a playable pack; see Tested on.

## Tested on

Samsung Z Fold6 (SM-F956N, Snapdragon 8 Gen 3, 12 GB, Android 17), Peanuts Native 0.2.2.1, Turnip Adreno T30: about 16.8 minutes past the opening at the 30 fps cap (median 30.0 fps), frame generation off, no mods, no crash (2026-12-20; details under Device run below). Qualcomm's own driver not run.

## Builds

- Base v0 (1.0.0), no update. Modules `main/subSDK0/sdk`; build IDs
  main `36159c112f06495e4837a94e6d542f22`, subsdk0
  `dade22cfe6f24efe62d76409522c850b`, sdk
  `5bcf525f24eb28658a8d67ac27800d9b`.
- 14,736 shaders (compute 166, pixel 12,404, vertex 2,166); sources
  other 14,704, main 32; 4,332 variation pairs; 166 compute fact rows.
- Unreal project `Richard`; pak `Richard/Content/Paks/Richard-Switch.pak`.

## Measured (other region release, `0100CF801776C000`, 2026-12-14)

- nx2arm experimental port ran the 1.0.0 dump on the player's Z Fold6;
  early-game movement played. Main build ID
  `6e1059adb083b99f2c9671501061570f` (differs from this release);
  subsdk0/sdk identical to this release and to OCTOPATH TRAVELER II /
  TRIANGLE STRATEGY (SDK 12.3.2), whose memory layout is the template.
  Shader count also 14,736.

## Open

- Memory rows and `sys_resource` are estimates (NPDM not in the log); `zip_store` likewise.
- `shader_files.tsv`: no full split with `DM_SPLIT_FILES` yet, so Prepare scans every game file.
- Smoke route (`smoke.tsv`): none; no gameplay video was recorded to write one from.
- Qualcomm's own driver; save/load; memory peak; game-speed check; a long session; Mac/iPhone.
- New profile format: kit rebuild and a test with an app built from current dev (0.3.0 is the first release that reads it) still to do.

## Device run 2026-12-20

Played on the device 2026-12-20 (Peanuts Native 0.2.2.1, profile imported as an unsigned build kit, frame generation off, no mods): about 16.8 minutes past the opening at the profile's 30 fps cap (median 30.0 fps), no crash, ended by the player. The run's log and its fresh-cache `vk_pipelines.keys` (423 keys, Turnip T30) are attached to the pull request. No gameplay video was recorded.

Not checked: Qualcomm's own driver; save/load in this run; a smoke route (`smoke.tsv` missing, and no video to write one from); `shader_files.tsv` (no full split with `DM_SPLIT_FILES` run yet, so Prepare scans every game file); memory peak and game-speed (10 game seconds) measurement.
