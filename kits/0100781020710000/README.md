# NINJA GAIDEN: Ragebound (`0100781020710000`)

## Status
Verified Tier B build kit for update `1.0.7` (`v458752`).

## The game
NINJA GAIDEN: Ragebound (`0100781020710000`, Dotemu), Switch update `1.0.7` (`v458752`, `main` build ID `5cbaf9e303664284bdc3310889dde23e`, `subsdk0` `9c8b2c03854ffda4e33614d6f42d4a64`, `sdk` `0cc95d4d30133833d7df439a890414de`).

## What players get
Verified build kit for NINJA GAIDEN: Ragebound `1.0.7` (`v458752`) at 60 FPS with audio and saves working cleanly.

## How it was made
Surveyed with `scripts/build_ipa_from_nsp.py --survey-only` and split with `packer/shader_split.py`. Unity `2022.3.62f3` (IL2CPP), Nintendo SDK `19.3.15`, `subsdk0` = `NintendoSDK_movie`.

- Shaders: 1,668 shaders (`cs 37`, `gs 1`, `ps 817`, `vs 813`; 1,657 from Data files + 11 from `main`; 816 variation pairs; 8 RomFS files in `shader_files.tsv`). `DM_SPLIT_TARGETED=1` matches the full split byte-for-byte with 0 conflicts. 1,718 SPIR-V modules, 100% valid with `spirv-val --target-env vulkan1.3` (4.2 MB library).
- Profile: `depth_mode = zero` (confirmed from `[dm] [nvn] depth mode near=0`), `address_space = 39`, `sys_resource = 0x1000000`, `mem_reserve = 0x140000000`, `mem_alias = 0x118000000`, `mem_stack = 0x10000000`, `app_pool = 0xCD500000`. No extra FPS caps offered.

## Checked on
- Device: AYN Thor Max (Snapdragon 8 Gen 2, Adreno 740, 16 GB RAM, Android 13 / SDK 33)
- Driver: Turnip Adreno Driver T31v2 (`@Mr_Purple_666`, `PurpleVK 27.0.0-devel`, Vulkan `1.4.368`)
- App & load method: Local dev build (`dev.nxnative.android.devnuts`, `peanuts-native` `dev` `1cce6793b857`), unsigned `.pnk` imported and built on-device, cold-cache pipeline temp cleared beforehand
- Build ID: `5CBAF9E303664284` (`v458752` / `1.0.7`)
- Played: `11.2 min` (`40,168` presented frames at `59.75 Hz` = `672.3 s`; `135` 5 s pace windows = `675.1 s`) of active gameplay past the opening scene (combat, traversal, stage transitions, and saving)
- Frame rate & pacing (60 FPS cap, normal `1.0x` game speed): `59.8` median FPS (`59.7` in `log_digest`), frame time `p50 16.73 ms` (`16.58–16.96 ms`), `p95 19.05 ms` (`18.33–29.85 ms`), `35` dropped frames (`0.087%`), whole-run median GPU busy `12.30 ms` p50 / `12.80 ms` p90
- Memory & thermals: Footprint `2,052` med / `2,091 MiB` peak, GPU memory `1,110` med / `1,241 MiB` peak, thermal status `0 / 0 / 0`
- Pipelines: `64` graphics + `37` compute (`0` failed), `34` prewarm keys (`vk_pipelines.keys`)
- Notes: Audio (`AAudio 48000 Hz` 2ch) and saves work cleanly; 1 benign `[RED]` fallback (`advanced blend mode 0x16`); occasional brief guest-side Unity scene/GC hitches (`156–344 ms` `guest_wait`).
- Not checked: Qualcomm system driver, alternate FPS caps (`30`/`90`/`120`), base `v0` without update.
