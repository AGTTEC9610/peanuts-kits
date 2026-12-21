# Constance (`010030B01DC52000`)

## The game
Constance (`010030B01DC52000`, btf GmbH), Switch update `1.1.2.18259` (`v131072`, `main` build ID `18c151eef21e659021e78c57c7316fee`, `sdk` `c3c9bfaa757a1a23dc892ea38ab032b5`, `subsdk0` `6f60c52c0088abef05adc16d71cc1103`).

## What players get
Adds support for Constance 1.1.2.18259.

## How it was made
Surveyed with `scripts/build_ipa_from_nsp.py --survey-only` and split with `packer/shader_split.py` on `igawa6/peanuts-native` `dev`. Unity `6000.0.61f1` (IL2CPP) + FMOD + `NintendoSDK_movie`, Nintendo SDK `20_5_27`. All 15,902 shaders (15,891 from 11 Data files + 11 from `main`) split cleanly with zero conflicts, targeted split matches byte for byte, and all 19,799 Vulkan SPIR-V modules pass `spirv-val --target-env vulkan1.3`. Uses `depth_mode zero` (`[nvn] depth mode near=0`).

## Checked on
- Device: AYN Thor Max (QTI QCS8550 / Adreno 740, 16 GB RAM, Android 13 / SDK 33)
- Drivers:
  - Turnip `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_` (`PurpleVK 27.0.0-devel (git-4679de8e41)`, driver ID 18, Vulkan 1.4.368) — full on-device build + 10.8 min play
  - Qualcomm Adreno Vulkan Driver `676.53` (`driver ID 8`, Vulkan 1.3.128, system driver) — brief 2.5 min bring-up check (59.7 fps median, p50 16.73 ms, p95 16.77 ms, peak 1604 MiB)
- App: Peanuts Native `dev` (`1cce6793b857`, isolated test app `dev.nxnative.android.peanutsconstance`, `-PnxPackEngine=native`), kit loaded via **Library › Kits › Use a kit file** (note: on-device `pack` required the core fix in https://github.com/igawa6/peanuts-native/pull/3657)
- Build ID from the log: `18C151EEF21E6590` (`18c151eef21e659021e78c57c7316fee`)
- Played: 10.8 minutes (38,683 frames, 129 windows of 300 frames) past the opening scene through gameplay to the first save point (saved cleanly) on Turnip T31v2
- Frame times per cap:
  - 60 fps cap (Turnip T31v2): 59.8 fps median, p50 16.73 ms, p95 16.77 ms (only 45 dropped frames in 38,683; normal game speed)
- Memory peak: 2525 MiB process footprint / 1333 MiB GPU memory (thermal status 0/0/0)
- Not checked: 30 / 90 / 120 fps cap game-speed checks, base v0 build without update `1.1.2.18259`.
