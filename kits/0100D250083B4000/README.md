# Salt and Sanctuary (`0100D250083B4000`)
<!-- games table row: build=1.0.3 | sdk=4.5.0 | engine=MonoGame -->

Update 1.0.3 (`v196608`) over the base game (`v0`). Nintendo SDK 4.5.0, Ska Studios' C# game on MonoGame (Microsoft.Xna.Framework over NVN), sound through the audio renderer. Modules `main` and `sdk`; `sdk` is the SDK 4.5.0 build of [Steven Universe: Save the Light](../010008C00B2F2000/README.md), [SteamWorld Heist: Ultimate Edition](../010016100A186000/README.md) and [DARK SOULS: REMASTERED](../01004AB00A260000/README.md). Brought up with no host change.

## Status

Plays on Android from a new game through character creation, the shipwreck and the first boss, with sound, at 60 fps on Turnip and on Qualcomm's driver. No frame rate cap is offered: the game paces itself at 60 (present interval 1).

## Tested on

All on an **AYN Thor** (Snapdragon 8 Gen 2, Adreno 740), host commit `8d8214e74b60`, test app `dev.nxnative.android.peanutstest`, update 1.0.3 (`PN_BUILD_ID ECF47ADE11877035C66152DFCA9E3C66…`):

- **Qualcomm's driver** (build `69e13475cb`): about 28 minutes (101,941 frames) from a new game to past the first boss, median 59.8 fps over 341 five-second windows; the only window under 55 fps is the first (startup, 10.5 fps). 30 graphics pipelines (0 failed), no shader missing from the library, no crash, no `[RED]` line. About 221 draws a frame, GPU busy 1.7 ms a frame.
- **Turnip T31v2** (PurpleVK 27.0.0-devel, `git-4679de8e41`, driver ID 18): about 13.6 minutes (49,147 frames), median 59.8 fps over 164 windows, slowest window 58.3 fps, 39 graphics pipelines (0 failed), no crash, no `[RED]` line.
- **Turnip T31v2**, fresh save and fresh pipeline cache, recorded on video: the logos, the title, a new game, character creation, the story text, the ship, the first boss and the Shivering Shore in 3 minutes, all drawn as on the Switch; the route of [`smoke.tsv`](profile/smoke.tsv) is from this run.
- Memory: the footprint the host logs every 300 frames stayed at about 1.0 to 1.2 GB (highest 1,171 MiB, Qualcomm run).

## Builds

- `v196608` (`1.0.3`): `main=ecf47ade11877035c66152dfca9e3c66`, `sdk=d95547528dcd684e2813ec83d338a472`. The packed version.
- `v0` (`1.0.0`): `main=51156cac4dd69c27f66b35b79a66f3cd`, the same `sdk`. Registered; not run on a device.
- The `.nup` is made from base and update with `nximport_cli nup --keep-base`, so both versions are in it.

## Memory

The provisional layout holds: `main` sets a heap of at most the pool − 64 MB, and the modules (about 54 MB with their bss) fit the default 64 MB of used memory, so no `mem_used` row. `mem_stack` and `app_pool` are those of the other profiles on this `sdk`. `mem_reserve` and `mem_alias` are the NSP script's guesses and not measured.

## Shaders

84 shaders (51 pixel, 33 vertex) in MonoGame effects (`shader_split.py` `mgfx_effect`): 36 in the game's own effects (`Content/fx/*.xnb`, `Content/fx/bloom/*.xnb`) and 48 in MonoGame's stock effects (`Resources/*.dx11.mgfxo`: AlphaTest, Basic, DualTexture, Sprite and the game's `applyshadow`). The base game's split gives a byte-identical `shader_map.tsv`, so the tables cover both versions. `shader_files.tsv` is from a full split with `DM_SPLIT_FILES` (38 of the 1,606 RomFS files); a targeted split of 1.0.3 scans only those and reports that its tables match the profile.

## Open

- **Smoke route:** written from the recorded run's video and log, not yet run by the harness; it starts with the default character, which the recorded run did not.
- **Prewarm seed:** a Turnip `vk_pipelines.keys` from a fresh cache is attached to the pull request; none from Qualcomm's driver.
- **Fast Prepare:** the split times were not taken.
- **Frame rate:** the game speed (10 game seconds in 10 s) was not timed; only the game's own 60 fps was measured.
- **Memory peak:** only the host's footprint lines; not measured at the heaviest spot.
- **Base game 1.0.0:** registered but not run.
- **Not played:** past the first boss, co-op, the other languages.
