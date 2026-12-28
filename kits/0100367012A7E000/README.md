# Iron Meat (`0100367012A7E000`)

## Status
Build kit for update `1.1.0` (`v327680`); device test report recorded in `tests.toml`.

## The game
Iron Meat (`0100367012A7E000`, Retroware), Switch update `1.1.0` (`v327680`, `main` build ID `87bc93ab32754c27e9ae7ab4eea04ca9`, `subsdk0` `bda3d43bac6b09f2d7ea324437c728a3`, `sdk` `df7a3960c74c3a4803f826c587153252`).

## What players get
Build kit for Iron Meat `1.1.0` (`v327680`) at 60 FPS with audio, movie playback, and saves working cleanly.

## How it was made
Surveyed with `scripts/build_ipa_from_nsp.py --survey-only` and split with `packer/shader_split.py`. Unity `6000.0.49f1` (IL2CPP) with FMOD, Nintendo SDK `19.3.11`, `subsdk0` = `NintendoSDK_movie`, 0 NROs.

- Shaders: 3,585 shaders (`cs 68`, `gs 1`, `ps 1760`, `vs 1756`; 3,574 from Data files + 11 from `main`; 1,759 variation pairs; 7 RomFS files in `shader_files.tsv`). `DM_SPLIT_TARGETED=1` matches the full split byte-for-byte with 0 conflicts. 3,646 SPIR-V modules, 100% valid with `spirv-val --target-env vulkan1.3` (12.0 MB library).
- Profile: `depth_mode = zero` (confirmed from `[dm] [nvn] depth mode near=0`), `address_space = 39`, `sys_resource = 0x1000000`, `mem_reserve = 0x140000000`, `mem_alias = 0x118000000`, `mem_stack = 0x10000000`, `app_pool = 0xCD500000`. No extra FPS caps offered.

## Checked on
- Device: AYN Thor Max (Snapdragon 8 Gen 2, Adreno 740, 16 GB RAM, Android 13 / SDK 33)
- Driver: Turnip Adreno Driver T31v2 (`@Mr_Purple_666`, `PurpleVK 27.0.0-devel`, Vulkan `1.4.368`)
- App & load method: Local dev build (`dev.nxnative.android.devnuts`, `peanuts-native` `dev` `3194b7cdfab9`), unsigned `.pnk` imported and built on-device, cold-cache pipeline temp cleared beforehand
- Build ID: `87BC93AB32754C27` (`v327680` / `1.1.0`)
- Played: `10.3 min` total wall clock (`124` 5 s pace windows = `620.0 s`; `36,586` presented frames), including `~9.4 min` (`~565 s`) of active player-controlled gameplay excluding intro/outro movie playback
- Frame rate & pacing (game-paced 60 FPS): `59.8` median FPS (`25.2 / 59.8 / 60.0` across 124 pace windows; `14.3 / 59.8 / 59.9` across 42 `log_digest` readings), frame time `p50 16.74 ms` (`16.68–16.80 ms`), `p95 17.98 ms` (`17.24–49.78 ms`), worst `2,642.98 ms` (frame `4,118` during scene load), `25` dropped frames (`0.068%`), whole-run median GPU busy `2.30 ms` p50 / `2.50 ms` p90
- Memory & thermals: Footprint `1,730` med / `1,753 MiB` peak, GPU memory `976` med / `1,717 MiB` peak, alias mapped `1.51 GB` (high-water `+2.50 GB` in `64.00 GB`), thermal status `0 / 0 / 0`
- Pipelines: `33` graphics + `68` compute (`0` failed), `17` prewarm keys (`vk_pipelines.keys`)
- Notes: Audio (`AAudio 48000 Hz` 2ch), `NintendoSDK_movie` (`1440x810`) decode, and atomic saves (`4` commits) work cleanly; `0` `[RED]` / `FATAL` lines.
- Not checked: Qualcomm system driver, alternate FPS caps (`30`/`90`/`120`), base `v0` without update.
