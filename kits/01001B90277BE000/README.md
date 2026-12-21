# Woodo (`01001B90277BE000`)
<!-- games table row: sdk=20.5.28 | engine=Unity 6000.0.64f1 IL2CPP, FMOD | comment=PEANUTS: Supported on Turnip (60 Hz) -->

Update 1.1 (`v131072`, update title ID `01001B90277BE800`) published by Daedalic Entertainment. Unity `6000.0.64f1` (IL2CPP) on NVN, with FMOD (20 `.bank` files) and Nintendo SDK `20.5.28`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`.

## Status

Plays on an AYN Thor Max on Turnip (`Turnip_Adreno_Driver_T31v2_Mr_Purple_666_`), from the opening scene through full completion of the first proper level (~14.2 min total elapsed / ~13.8+ min active gameplay past startup load; `50,382` frames counted / `50,400` presented across 168 windows of 300 frames, `87` dropped): transactional save mounted cleanly (`Woodo:`), normal game speed at 60 Hz (`present_interval=1`), zero visual, audio, or gameplay issues reported, `0` OOM, and `0` `[RED]` or crash lines ([Tested on](#tested-on)).

## Tested on

- 2026-12-21, AYN Thor Max (Snapdragon 8 Gen 2 / Adreno 740, 16 GB RAM, Android 13 / SDK 33), isolated bring-up build of `igawa6/peanuts-native` `dev` (`1cce6793b857`) with [`igawa6/peanuts-native#3657`](https://github.com/igawa6/peanuts-native/pull/3657) `.pnk` fixes, full on-device build from `.pnk` kit:

  | Driver | Cap | Result |
  |---|---|---|
  | `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_` (`PurpleVK 27.0.0-devel (git-4679de8e41)`, Vulkan 1.4.368, driver ID 18, conformance 1.4.6.1) | 60 (game-controlled, `present_interval=1`) | ~14.2 min total elapsed (`frame 49,940` at `843.68 s` + `460` frames to `50,400` presented; `50,382` counted, `87` dropped); normal game speed; fps `46.9 / 59.8 / 61.9` (min/median/max of 57 readings); frame time `p50 16.46 / 16.71 / 16.95 ms`, `p95 17.03 / 19.25 / 21.27 ms`, worst `2176.52 ms` (frame 187 startup load at 8.29 s); GPU busy median across 169 5 s pace windows `p50 8.5 ms` / `p90 8.8 ms` (final window `8.6 / 8.7 ms`) |

- Memory & thermals: footprint `1,974 / 2,324 / 2,689 MiB` (min/med/peak), GPU memory `502 / 1,099 / 1,434 MiB`, alias HWM `+3.77 GB`, thermal status `0 / 0 / 0`, `0` OOM, `0` `[RED]`/crash lines.
- Pipelines & audio: `221` graphics + `73` compute pipelines (`0` failed), `143` prewarm keys (`vk_pipelines.keys` = `37,776` bytes), `53` prewarmed at start in `0.2 s`; AAudio 48 kHz 2ch (`2` early load underruns / `35.0 ms` in first 2,000 callbacks, `0` underruns across remaining 46 windows up to 94,000 callbacks).

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v131072` | `1.1` | `df48375df95c38f818fef07c2ada9f2d` | `78a16124d05e8a03d3bbda9d4eb29f41` | `5f92c62d545bd33edcc4fc1353350873` |

## Files and shaders

- `shader_files.tsv`: 22 targeted Unity asset files. Full vs `DM_SPLIT_TARGETED=1` tables are byte-for-byte identical.
- 48,952 shaders (`cs 73, gs 7, ps 24,438, vs 24,434`), 24,440 variation pairs; `48,952/48,952` translated, `70,595/70,595` `spirv-val --target-env vulkan1.3` pass.
- Module rewrites: `main` and `subsdk0` clean (`0` cuts); `sdk` auto-matches `AddressRegionManager node area 1 GB -> 62 MB` at `0x145d0c` and `0x145d78`.

## Memory and graphics

- `baseline 3` (`engine_baseline = 3`).
- `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`, `sys_resource 0x1000000`, `address_space 39`.
- `depth_mode zero` (first boot logged `[dm] [nvn] depth mode near=0 (as D3D / Metal)`).

## Open

- Qualcomm system driver.
- Frame rate caps other than the default 60 Hz.
- Handheld/docked switching.
- Movie playback in `subsdk0`.
- Later levels and ending.
- `profile/smoke.tsv` (no smoke route recorded yet).
