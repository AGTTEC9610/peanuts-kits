# SIGNALIS (`0100307018934000`)
<!-- games table row: sdk=14.3.0 | engine=Unity 2020.3.36f1 IL2CPP, FMOD -->

## Status

Switch update 1.4 uses Unity 2020.3.36f1 IL2CPP, Nintendo SDK 14.3.0, NVN and FMOD. The host loads `main`, `subsdk0` (NintendoSDK_movie) and `sdk`.

The bring-up build reached the opening ship room on the AYN Thor. The character, room lighting, pause screen and inventory were visible. The test covered the game-owned 30 fps cadence. The profile keeps game-owned pacing pending a game-speed measurement.

**Background pipelines off** (`recommend any pso_async=off` in `game.tsv`): on a cold or still-prewarming pipeline cache with background pipelines on, the Block A6 Service Hatch Key puzzle's ULTRAUGE SL-4 ultrasound screen rendered blank static until the puzzle was re-opened after pipelines finished compiling. With background pipelines off by default, the draw is not skipped.

## Tested on

AYN Thor Max, Snapdragon 8 Gen 2 (QCS8550), Adreno 740, 16 GB RAM, Android 13. On the bring-up candidate based on `dev` at `b430c1697b70`, the Mac-built pack reached the opening ship room and accepted movement on PurpleVK Turnip T31 (`27.0.0-T31-1.4.368`, `git-4679de8e41`) and Qualcomm's system driver (`69e13475cb`). Both produced about 30 fps in the opening-room samples.

The same candidate with the native packer finished Prepare on the Thor in 3 min 25 s. A T31 session with the resulting pack reached frame 27,900 during a playtest of about 15 minutes. Its timing windows had a median p50 of 33.47 ms and a slowest frame of 507.10 ms outside Android lifecycle pauses. Peak logged process footprint was 2,952 MiB, and no pipeline failures were logged.

The full shader split found 73,750 shaders in 20 loose Unity files and the Unity player in `main`. The targeted split read those same 20 of 126 RomFS files. On the Mac the full split took 9.09 s and the targeted split took 5.93 s. Their shader map, facts, variation pairs and pipeline pairs matched byte for byte. The bring-up pack's 76,140 Vulkan modules passed Vulkan 1.3 validation, including a readback from the pack.

## Memory

On the AYN Thor with Turnip T31, the run to the first checkpoint (`0e34ad3`) mapped up to +6.76 GiB into the alias region. Reloading the checkpoint (`5a4f171`) reached +5.76 GiB. Both exceeded the survey's 4.375 GiB estimate. The host already reserved a 64 GiB alias region because the NPDM specifies a 39-bit address space. The profile now records that measured layout, including the full guest reservation of `0x1028000000` bytes. These are virtual address ranges. Peak process footprint on the longer run was 2,937 MiB.

## Builds

| Update | Display version | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v262144` (package) | `1.4` | `c32a27e10515b7b8c25465b4eacf1b45` | `c781dd63daf0ddcdb9975da50a198f93` | `2aef2cffb104ee7c9e212fd2f4c731e9` |

## Open

- Replay the Android launch-to-frame-loop route on the final commit with a disposable save and collect its complete log and pipeline keys. Record the input sequence through the first controllable room for a gameplay route.
- Check the device-built pack on the Qualcomm driver. Measure game speed, repeat the checkpoint reload with baseline 2, and record the areas reached during the final sustained run. The profile covers update 1.4.
