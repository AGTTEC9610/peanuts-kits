# Emio – The Smiling Man: Famicom Detective Club (`0100A9501759E000`)

Initial build kit for the Switch base game 1.0.0 (`v0`). The game uses MAGES/libMgs with an embedded Spine runtime and Nintendo SDK 16.2.6.

| Module | Build ID |
| --- | --- |
| `main` | `a68c14462e9ec9fd1682f8448f253502` |
| `subsdk0` (GLSLC) | `bce6101a72fa2200cc078a8e48921c41` |
| `subsdk1` (NintendoSDK_movie) | `220d36873cbb6d5dc39a9a37127ea80d` |
| `sdk` | `a5cb2175cad2ca2afdd4c13577dbd079` |

The full shader split found 339 shaders (173 pixel and 166 vertex), 552 variation pairs, and zero conflicts. The targeted split matched the full split byte for byte across the four split tables. All 351 translated SPIR-V files passed validation.

## Status

Tier B gameplay and save verified for the 1.0.0 base game. The run confirmed `depth_mode gl` (near plane at `-w`), recorded 19 newly made pipelines and 19 prewarm keys in the cache summary. The renderer reported two draws skipped while waiting for asynchronous pipeline compilation.

## Tested on

AYN Thor Max (Adreno 740, Android 13) in Devnuts (`dev.nxnative.android.devnuts`, core `3194b7cdfab9`), using `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_` (PurpleVK 27.0.0-devel, `git-4679de8e41`).

- 10.66 minutes across 123 pacing windows, 35,980 frames presented, 28 dropped, and a clean 17.1-second background and resume cycle.
- Median 59.8 fps, maximum 59.9 fps. Median window p50 frame time 16.73 ms (16.66–16.75 ms). Median window p95 frame time 17.18 ms.
- Median window p50 GPU busy time 5.20 ms. Peak process footprint 2,225 MiB and peak GPU memory 2,031 MiB. No thermal throttling reported.
- 1920 × 1080 VP9 WebM cutscene played through libvpx 1.17.0 with zero movie errors. Devnuts saved successfully.

## Open

Memory reservation and alias sizing remain provisional. The Qualcomm system driver and an automated smoke route remain untested.
