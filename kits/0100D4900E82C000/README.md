# Metro 2033 Redux (`0100D4900E82C000`)

Base game 1.0.0 (`v0`), NintendoSDK 8.2.0 (`nnSdk`, `NVN`, `libz`), 4A Engine on NVN.

## Status

Playable on Android through intro, menus, prologue, and live 3D station exploration at a steady 30.0 to 30.1 fps (`interval 2 100%`) with 0 crashes over 37,500+ frames (~20.8 minutes). No host or core changes required.

- **Shaders:** 854 unique shaders (463 pixel, 391 vertex, 0 compute) and 913 variation pairs, all stored in `shaders.nx`. `shader_files.tsv` scopes the split to 1 of 66 RomFS files, cutting split time on Poco F7 from **38.38 s** to **1.79 s** with a byte-for-byte match across all 4 tables.
- **Smoke route:** `smoke.tsv` recorded with `DM_REC` on a fresh save into the opening 3D scene (`f762` through `f1896`).

## Tested on

- **Device:** Poco F7 (`Xiaomi 25053PC47I`), Snapdragon 8s Gen 4 / Adreno 825, 11.0 GiB RAM, Android 16 (SDK 36). Not tested on macOS or iOS.
- **Turnip (`Turnip_Gen8_V39-patched`, Vulkan 1.4.367):** 37,500+ frames (~20.8 min), 30.0 to 30.1 fps (frame p50 `33.31 ms` / p95 `33.53 ms`, GPU busy p50 `5.4 to 6.9 ms` / p90 `8.1 to 10.2 ms`, 7 dropped frames total), 913/913 shader programs prepared, 593 graphics + 0 compute pipelines (0 failed), `stubs=0`, `heap 1.98 GB` (`3.25 GB` region), peak footprint `1,312 MiB`, 0 crashes.
- **Qualcomm system driver (`0x80320047`, Vulkan 1.3.284):** 1,360 frames (~45 s) into 3D gameplay at 30.0 fps (GPU busy p50 `8.8 to 10.6 ms`, 2 dropped frames), 312/312 prewarmed pipelines (0 failed), peak footprint `973 MiB`, 0 crashes.

## Builds

- `v0` (`1.0.0`): `main` (`85c362cc9790f0edf23749b041953c51`), `sdk` (`3ae34e689d7a35f13cbf42bfd672af8b`); `main.npdm` declares a 39-bit address space (`address_space 39`) and `0 MiB` system resource.

## Open

- **Intro `.ogv` cutscene flicker:** Brief screen flickering occurs during the software-decoded `.ogv` intro video (`2033/intro.ogv`, CPU-uploaded `1280x720` / `640x360` planes). Real-time 3D gameplay does not flicker.
- **Voice audio stutter and subtitle delay:** Spoken dialogue stutters and lags behind subtitles even though AAudio reports 0 underruns across 332,000 callbacks (`48000 Hz`, 2ch, `OpenAudioOut`, 4.0 blocks queued). Testing `DM_CORE_PREEMPT=1` and `PN_AUDIO_FOLLOW=0` did not change it.
