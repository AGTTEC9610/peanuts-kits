# Golf Story (`0100779004172000`)

Switch update 1.0.1 uses Unity 5.5.0p1 (IL2CPP), NVN, FMOD, and Nintendo SDK 1.6.0. The profile loads `main`, `subsdk0` through `subsdk4`, and `sdk`.

## Status

Built on-device from the kit in Devnuts and played for 10.6 minutes from a cold pipeline cache. The game ran at its native 60 fps pace with a 59.8 fps median (54.0–60.2 fps across 128 pace windows).

| Presented frames | Pace frames | Dropped | Frame-time p50 / p95 | GPU busy p50 / p90 | Peak footprint / GPU memory | Thermal readings |
|---:|---:|---:|---|---|---|---|
| 38,086 | 38,091 | 11 | 16.73 / 18.33 ms | 2.80 / 3.00 ms | 999 / 620 MiB | 0 / 0 / 0 |

The frame-time p95 reached 21.1 ms in the slowest pace window. The run recorded a median of 68 draws per frame (43–111), 26 graphics pipelines, zero compute pipelines, zero pipeline failures, and 13 prewarm keys. A save committed cleanly. The run had no fatal errors or steady-state audio underruns across more than 70,000 audio callbacks.

## Tested on

- AYN Thor Max with Snapdragon 8 Gen 2, Adreno 740, 16 GB RAM, and Android 13 (SDK 33).
- PurpleVK 27.0.0-devel (`git-4679de8e41`, `Turnip_Adreno_Driver_T31v2_Mr_Purple_666_`, driver version `0x6863063`, Vulkan 1.4.368).
- Devnuts host `3194b7cdfab9`.

## Builds

| Update | Main build ID | SDK build ID |
|---|---|---|
| 1.0.1 (`v65536`) | `fcedea4c677dd64398c5c4bf0e3917ce` | `96f688a953f4f50d9eb17bb0cd5976aa` |

The profile uses baseline 3, `depth_mode gl` (confirmed at runtime as near = −w), `sys_resource 0x0`, and a 39-bit address space.

The full and targeted shader splits matched byte for byte with zero conflicts. The split found 491 shaders (241 pixel, 250 vertex), 266 PSO pairs, 5 shader pairs, and 12 source file entries. All 503 Vulkan SPIR-V modules passed `spirv-val --target-env vulkan1.3`.

## Open

Coverage is limited to update 1.0.1, the device and driver above, and native game pacing. The regression smoke route remains to be recorded.
