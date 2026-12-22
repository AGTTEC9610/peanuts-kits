# Moomin: Midsummer Madness (`010009E0263CA000`)
<!-- games table row: sdk=21.4.4 | engine=Unity 6000.3.12f1 IL2CPP, FMOD | comment=PEANUTS: Supported on Turnip (60 Hz) -->

Update 1.0.4 (`v262144`, title ID `010009E0263CA000`). Unity `6000.3.12f1` (IL2CPP) on NVN, with FMOD and Nintendo SDK `21.4.4`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`.

## Status

Plays on an AYN Thor Max on Turnip (`Turnip_Adreno_Driver_T31v2_Mr_Purple_666_`), with >12 min of active player-controlled gameplay past the first scene through Chapter 1 into Chapter 2 (~14.9 min / `893.30 s` total elapsed, excluding startup/menus/area loads and a `34.9 s` background pause; `48,805` frames counted / `48,900` presented across `163` windows of `300` frames, `1,186` dropped): saves written cleanly, normal game speed at 60 Hz (`present_interval=game`), brief area-load dips only, `0` OOM, and `0` crashes ([Tested on](#tested-on)).

## Tested on

- 2026-12-22, AYN Thor Max (Snapdragon 8 Gen 2 / Adreno 740, 16 GB RAM, Android 13 / SDK 33), isolated bring-up build of `igawa6/peanuts-native` `dev` (`1cce6793b857`) with [`igawa6/peanuts-native#3657`](https://github.com/igawa6/peanuts-native/pull/3657) `.pnk` fixes, full on-device build from `.pnk` kit (`v262144` / `1.0.4`):

  | Driver | Cap | Result |
  |---|---|---|
  | `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_` (`PurpleVK 27.0.0-devel (git-4679de8e41)`, Vulkan 1.4.368, driver ID 18, conformance 1.4.6.1) | 60 (game-controlled) | >12 min active player-controlled gameplay past the first scene through Chapter 1 into Chapter 2 (~14.9 min / `893.30 s` total elapsed to `frame 48,819`; `48,900` presented, `48,805` counted, `1,186` dropped; `170` pace windows, nominally 5 s including one `39.3 s` pause window); normal game speed; fps `0.7 / 59.6 / 61.2` (min/median/max of 57 readings); frame time `p50 16.60 / 16.73 / 16.93 ms`, `p95 17.81 / 20.45 / 31.99 ms`, worst gameplay load `1,254.08 ms` (frame 3,461 at `67.23 s`; `34,910.68 ms` at frame 11,310 includes `34.9 s` background pause); GPU busy across all 170 pace windows (nominally 5 s, including one `39.3 s` pause window): `p50` min/med/p90/max `4.7 / 5.7 / 6.8 / 7.4 ms`, `p90` `4.8 / 6.0 / 7.4 / 9.0 ms` |

- Sound: AAudio 48 kHz 2ch (`4` underruns / `70.0 ms` zero-padded across `47` windows up to `94,000` callbacks: `2` in first `2,000` callbacks, `2` in `20,001–22,000` callbacks; `0` underruns in the remaining `45` windows).
- Memory & thermals: footprint `1,022 / 1,511 / 1,870 MiB` (min/med/peak), GPU memory `448 / 708 / 977 MiB`, alias HWM `+4.25 GB` (`0.27–1.28 GB` mapped of `3.21 GB` `app_pool`), thermal status `0 / 0 / 0`, `0` OOM, `0` crashes (`nvnTextureViewCompare` `[RED]` unimplemented stub logged `1,149` times without visual/gameplay impact).
- Pipelines: `117` graphics + `86` compute pipelines (`0` failed), `154` prewarm keys (`vk_pipelines.keys` = `22,120` bytes).

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| `v262144` | `1.0.4` | `b1b50fe728e22995cd193eb7e01e25b7` | `fc537f0b21c880e89d6f247d22a150ca` | `148394139d9d26ca8afd5c9ba5d30601` |

## Files and shaders

- `shader_files.tsv`: 64 targeted Unity asset files (`65` lines including header).
- `7,473` shaders (`shader_map.tsv` `7,476` lines, `shader_pairs.tsv` `3,433` lines); `7,473 / 7,473` translated, `9,559 / 9,559` `spirv-val --target-env vulkan1.3` pass on macOS host pack.
- Module rewrites: `main`, `subsdk0`, and `sdk` clean.

## Memory and graphics

- `mem_reserve 0x140000000`, `mem_alias 0x118000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`, `sys_resource 0x1000000`, `address_space 39`.
- `depth_mode zero` (device log confirmed `[nvn] depth mode near=0 (as D3D / Metal)`).

## Open

- Qualcomm system driver.
- Frame rate caps other than 60 Hz.
- Handheld/docked switching.
- Movie playback in `subsdk0`.
- Later chapters and ending.
- `profile/smoke.tsv` (no smoke route recorded yet).
