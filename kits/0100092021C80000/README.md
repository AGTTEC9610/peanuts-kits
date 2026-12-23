# Tomb Raider: Definitive Edition (`0100092021C80000`)
<!-- games table row: sdk=19 | engine=Crystal Dynamics' Foundation engine (TAFS v3 / CDRM `.tiger` archives) | comment=Peanuts-only profile -->

Update `1.0.1` (`v65536`), SDK 19. Crystal Dynamics Foundation engine on NVN, with TAFS v3 / DRM v22 / CDRM `.tiger` archives (`Priority0.000.tiger` to `Priority0.004.tiger`) and NROs (`nro/kitt-Switch-shipping.nro`, `nro/kitt_support-Switch-shipping.nro`).

## Status

Playable on Android (OnePlus Pad 2, Adreno 750, 12 GB RAM, Android 16) on both Turnip and the Qualcomm system driver. `push_desc_qcom_old off` avoids descriptor crashes on Qualcomm drivers before `512.800`.

## Tested on

- OnePlus Pad 2 (Adreno 750, 12 GB RAM, Android 16), `peanuts-native-0.2.1-dev` (`57b2617f25d1`), profile defaults only:
  - Turnip `27.0.0-R2` (`Vulkan 1.4.367`): 34.2 min (`61,665` frames), 30.0 fps median (min 15.6 / max 30.5), peak Android PSS 2,137 MB (flat ~2,044-2,137 MB), peak guest footprint 2,106 MiB, 0 audio underruns / 546,000 callbacks, 58 save commits, no crashes or Vulkan errors.
  - Qualcomm system driver (`762.41` / `0x802fa029`): 30.9 min (`55,800` frames), 30.0 fps median (29.9 avg, min 15.5 / max 30.1), peak Android PSS 1,129 MB (flat ~1,032-1,129 MB), peak guest footprint 1,187 MiB, 0 audio underruns / 494,000 callbacks, 27 save commits, no crashes (one benign `[RED]` `vk: texture copy 0x35 -> 0x35 needs a draw (VkFormat 129)`).
  - `scripts/device_smoke.py` (`ABBA`, 90 s per run, Turnip `27.0.0-R2`): PASS (`2/2 -> 2/2`, 29.96 -> 29.975 fps, p95 33.905 -> 33.87 ms, 0 missing shaders, no new `[RED]` kinds).

## Builds

- `v65536` (`1.0.1`): `main=2a4a71e176daa3566d7551d8165473c7`, `subsdk1=df7a3960c74c3a4803f826c587153252`

## Open

- `app_pool 0xCD500000` is the survey default.
- Base `v0` without `1.0.1` (`v65536`) and iOS/macOS are untested.
