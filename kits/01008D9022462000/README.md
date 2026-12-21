# The Rogue Prince of Persia (`01008D9022462000`)

## The game
The Rogue Prince of Persia (`01008D9022462000`, Ubisoft / Evil Empire), Switch update `1.1.0` (`v262144`, `main` build ID `292cbdeb9e2b141bec2ddd8504c747b1`, `sdk` `a5813da32d12ef17099152ca79c9b24d`, `subsdk0` `1e59dde5383b9cfb60f3e67e92add78b`).

## What players get
Adds support for The Rogue Prince of Persia 1.1.0.

## How it was made
Surveyed with `scripts/build_ipa_from_nsp.py --survey-only` and split with `packer/shader_split.py` on `igawa6/peanuts-native` `dev`. Unity `6000.0.64f1` (IL2CPP) + FMOD + `NintendoSDK_movie` + `Plugins/ubiservices.nro`, Nintendo SDK `20_5_29`. All 41,640 shaders (41,629 from 72 Data files + 11 from `main`) split cleanly with zero conflicts, targeted split matches byte for byte, and all 50,853 Vulkan SPIR-V modules pass `spirv-val --target-env vulkan1.3`. Uses `depth_mode zero` (`[nvn] depth mode near=0`).

## Checked on
- Device: AYN Thor Max (QTI QCS8550 / Adreno 740, 16 GB RAM, Android 13 / SDK 33)
- Driver: Turnip `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_` (`PurpleVK 27.0.0-devel (git-4679de8e41)`, driver ID 18, Vulkan 1.4.368) — full on-device build + 13.8 min play
- App: Peanuts Native `dev` (`1cce6793b857` + https://github.com/igawa6/peanuts-native/pull/3657, isolated test app `dev.nxnative.android.peanutsroguepop`, `-PnxPackEngine=native`), kit loaded via **Library › Kits › Use a kit file**
- Build ID from the log: `292CBDEB9E2B141B` (`292cbdeb9e2b141bec2ddd8504c747b1`)
- Played: 13.8 minutes of active gameplay (49,785 frames across 166 windows of 300 frames, 363 dropped frames; 496 graphics + 364 compute pipelines, 0 failed) past the opening scene through combat, progression, death, and respawn
- Frame times per cap:
  - 60 fps cap (Turnip T31v2): 59.8 fps median, p50 16.73 ms, p95 16.78 ms (normal game speed; brief FPS dip during the animated post-death respawn loading screen while Unity's `AssetGarbageCollector` and main thread reload level bundles)
- Memory peak: 2843 MiB process footprint / 908 MiB GPU memory, alias mapped up to +4.01 GB (thermal status 0/0/0)
- Not checked: Qualcomm system driver, 30 / 90 / 120 fps cap game-speed checks, base v0 build without update `1.1.0`.
