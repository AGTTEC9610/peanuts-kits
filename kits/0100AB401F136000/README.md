# Guilty Gear -Strive- (`0100AB401F136000`)
<!-- games table row: sdk=14.3.0 | engine=Unreal Engine 4.25.0 (RED) -->

*Guilty Gear -Strive-* (Arc System Works; Unreal Engine 4.25.0: `2EpicGames+UnrealEngine-4_25_0` in `main`, project `RED`; SDK `14.3.0`, NVN). Modules: `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`, plus `nro/EOSSDK-Switch-Shipping.nro` (`nn::ro`), which the host leaves unloaded and answers through its offline EOS stand-in.

## Status

Plays on Android (2026-12-10). Reaches title screen, Main Menu, Offline VS Mode (full 2-round match through Victory cutscene and Results), Training Mode (connecting Specials and Overdrives), Arcade Mode (Stages 1-2), and Story Mode (Chapter 1) on update `1.08` (`v524288`) with DLC `0100AB401F137099`, with zero app crashes and zero `lmkd` kills on a 6 GB RAM phone.

## Tested on

- **Samsung Galaxy S20 FE** (`SM-G780G`, Snapdragon 865 / Adreno 650, 5.5 GiB RAM + 4 GiB zram, Android 13 / SDK 33), custom Turnip `Turnip_Adreno_Driver_T30_Mr_Purple_666_` (`PurpleVK 26.3.0-devel`, Vulkan `1.4.359`, Readiness `PASS`). The S20 FE's stock Qualcomm Adreno 650 system driver (`0x801f6000`) reports `Vulkan 1.1.128` and fails Readiness (lacks Vulkan 1.3, timeline semaphores, dynamic rendering, and descriptor indexing), so Turnip is required on this device.
- **Motorola Signature** (`motorola motorola signature`, Snapdragon 8 Gen 5 / Adreno 829, 12 GB RAM, Android 17 / SDK 37):
  - Custom Turnip `Turnip_Adreno_Driver_T31_Mr_Purple_666_` (`PurpleVK 27.0.0-devel`, Vulkan `1.4.368`, Readiness `PASS`): 15.4-minute cold-start run (`918 s`, `52,883` frames) at `59.7` median FPS (`p50 16.73 ms`, `p95 20.02 ms`, GPU busy `5.5/7.2 ms`, `30.0 fps` in Story/cutscene segments, `5.18 W` avg, `59 C` SoC peak, thermal status `0/0/0`), `0` crashes, `0` failed pipelines (`1,512` graphics + `10` compute), all `669/669` cold async PSOs finished (`848` cached), `1,664` async give-backs (`5.75 GiB`) offloaded cleanly, `1280x720` movie decoded `2,705` frames (`2.76 ms/packet`), and `-32 ms` median audio lead (`57.6 ms` total underrun over 15.3 min).
  - Qualcomm `system` driver (`0x8034a02b`, Vulkan `1.4.295`, Readiness `PASS`): 5.1-minute run (`315.6 s`, `12,651` frames, clean user stop) at `59.5` median FPS (`max 59.9`, GPU busy `9.4/12.4 ms`), `0` crashes, `0` failed pipelines (`1,099` graphics + `10` compute; 3 pre-rasterization GPL compiles fell back cleanly to whole pipelines), and `576` async give-backs (`2.29 GiB`) offloaded cleanly.
- **Smoke route (`smoke.tsv`):** Verified live on a fresh save (`DM_SAVE` isolated) on S20 FE Turnip T30: `18:A,26:A,34:A,40:A` clears the title screen, both fresh-save offline network notices, and the first-run Quick Start guide into the Main Menu at `59.6` FPS (`~2,425` frames at `50 s`, clearing `2100@50`).
- **VS / Training performance (Turnip T30):**
  - Neutral gameplay: 59.5-59.7 median FPS; with `mem_fileback off` and `pool_giveback async`, 112-frame capture `p50 16.73 ms`, `p95 23.86 ms`, max `31.43 ms` (`0` frames > 33 ms).
  - Connecting Overdrives (A/B on Training Sol vs Ky, 112-frame captures): baseline Tyrant Rave (`133`/`171` combo dmg) hit `p95 71.12-77.15 ms`, max `189.86-197.20 ms` (`20-22` frames > 33 ms, `8-10` > 50 ms) with 504 give-back stalls up to `278.4 ms` across the run. With `mem_fileback off` and `pool_giveback async`, Tyrant Rave (`133` dmg) dropped to `p50 17.05 ms`, `p95 30.78 ms`, max `46.62 ms` (`3` > 33 ms, `0` > 50 ms) and cold Heavy Mob Cemetery (`257` dmg, Dragon Install) ran `p50 17.97 ms`, `p95 25.10 ms`, max `47.71 ms` (`3` > 33 ms, `0` > 50 ms), with `0` give-back stalls >= 5 ms across the entire 23.6-minute run.
  - Story Mode Chapter 1 (`1280x720` H.264/AAC via `subsdk0` / `AMediaCodec`): locked `29.9 fps` (`33.4 ms`, GPU busy `7.9 ms`, 0 underruns, 0 `audren` catch-up renders, 0.00% video-vs-audio PTS drift over 4.5 minutes).

## Builds

| Version | Display | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v524288` | `1.08` | `2167621035d65f3ef051134f64a9fec5` | `c781dd63daf0ddcdb9975da50a198f93` | `2aef2cffb104ee7c9e212fd2f4c731e9` |

`sdk` and `subsdk0` match the builds in [Master Detective Archives: RAIN CODE](../0100149019460000/README.md) and [DRAGON BALL: Sparking! ZERO](../010035F022078000/README.md). Base `v0` is not listed.

## Shaders

`RED/Content/Paks/pakchunk0-Switch.pak` (14.41 GiB stored, 24.29 GiB raw, Unreal pak version 9, non-frozen AES-encrypted index, `zstd` / `Zlib` block compression, no IoStore and no `.ushaderbytecode` archives) holds inline LZ4-compressed `LSLG` shaders in `Engine/GlobalShaderCache-GLSL_SWITCH.bin` and cooked `.uexp` packages. `shader_split.py` extracts 60,378 unique stage shaders: 22,428 vertex, 37,419 pixel, 528 compute, and 3 geometry (`game` 58,517, `global` 1,410, `engine` 451), with 22,428 variation pairs (all vertex shaders paired with cover pixel shader `1d4555c3e67541fc`). All 72,338 compiled SPIR-V modules pass `spirv-val --target-env vulkan1.3`.

When `DM_OODLE_OOZ` is not set, 4 particle `.uasset` files (`bkn_kakusei_slash.uasset`, `bkn_kakusei_slash_switch.uasset`, `gld_500_atkLV3.uasset`, `gld_500_atkLV3_Switch.uasset`) trigger false-positive `shader_map_entries` matches on 8-byte metadata values (`0x8c0c` / `0x8c06`) and print `[RED]` warnings; none of these `.uasset` files contain real shaders.

## Memory and profile settings

| Setting | Where | Why |
|---|---|---|
| `mem_fileback off` | [`game.tsv`](profile/game.tsv) | Temporary shader-code pools created in battle and during Overdrive cinematics caused page-fault and placement stalls when file-backed (327 placements >= 5 ms down to 106, peak RAM footprint unchanged/lower at 1822 MiB vs 1875 MiB on 6 GB RAM) |
| `pool_giveback async` | [`game.tsv`](profile/game.tsv) | Eliminates synchronous render-thread pool give-back hitches during battle and Overdrives (504 give-backs >= 5 ms up to 278.4 ms reduced to 0; Tyrant Rave worst frame 197.2 ms -> 46.6 ms) |
| `baseline 1` | [`game.tsv`](profile/game.tsv) | Verified at default-gate epoch 1 |

On a 6 GB RAM device (`5.5 GiB` usable), live VS/Training battle uses ~1.5-1.8 GiB log footprint (`~1.1-1.4 GiB` GPU memory, `~2.0-2.85 GiB` `:game` PSS) with `~800-1000 MiB` `MemAvailable` and zero `lmkd` kills.

## Audio and cutscenes

- The game opens `nn::audio` AudioRenderer at `32000 Hz` (`160` samples/frame), which the host resamples cleanly to `48000 Hz` AAudio (`up_3_2`, 0 catch-up renders).
- Pre-rendered Story Mode and Opening movies decode `1280x720` H.264 (`OMX.qcom.video.decoder.avc`, `max_num_reorder_frames 2`) + `48000 Hz` AAC at a locked `29.97 fps` with 0.00% PTS drift over 4.5 minutes.
- In-engine cutscenes and battle under default `PN_AUDIO_FOLLOW=1` showed median audio lead `-42 ms` (range `-70` to `+144 ms`), whereas `PN_AUDIO_FOLLOW=2` tightened median audio lead to `-1 ms` (range `-113` to `+25 ms`). Note that `peanuts.c` currently treats all Unreal mains as elapsed-time (`dm_fps_lock_unreal()`), overriding `DM_AUDIO_CLOCK=frames`; ArcSys's stepped anime lip-sync cadence can also appear choppy during sub-60 FPS dips.

## Open

- First cold visit to Character Select on S20 FE (Turnip T30) with `DM_VK_PSO_ASYNC=2` stalled 2 portrait pipelines until leaving the screen (leaving Sol/Ky portraits blank on the first visit only); once cached in `vk_pipelines.keys`, all Character Select portraits render cleanly at 60 FPS. On Motorola Signature (Adreno 829, Turnip T31), all `669/669` cold async PSOs completed cleanly during a 15.3-minute run.
- S20 FE's stock Adreno 650 driver (`0x801f6000`) is Vulkan `1.1.128` and fails Readiness (Turnip required on Snapdragon 865 / Adreno 650); Vulkan 1.3+ Qualcomm system driver verified working on Motorola Signature (Adreno 829, Vulkan `1.4.295`).
- Base `v0` build IDs are not listed (`1.08` / `v524288` only).
- After 51 continuous minutes (`181,800` frames) under Turnip T30 during a 3-character Arcade Stage 2 transition, the S20 FE hit a Qualcomm TrustZone bus fault (`TZBSP_ERR_FATAL_NOC_ERROR`); normal 15-25 minute sessions completed cleanly with 0 crashes.
- Companion: none.
