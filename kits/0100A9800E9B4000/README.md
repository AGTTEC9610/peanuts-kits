# Disgaea 4 Complete+ (`0100A9800E9B4000`)
<!-- games table row: sdk=7.4.0 | engine=Nippon Ichi Software's own engine -->

Update 1.1.0 (`v131072`), SDK 7.4.0, on NVN. Modules `main`, `subsdk0` (NintendoSDK_movie) and `sdk`; the `sdk` build is the same as Pokémon Mystery Dungeon: Rescue Team DX's (`01003D200BAA2000`). No code is cut and no run-time key is set.

## Status

- Plays on Android at 60 fps through the opening movie, the title, the hub and the first battle. A save made in the hub loads after the app is restarted.
- Needs Peanuts Native 0.2.3 or newer. Older versions lack the fix from [peanuts-native#3808](https://github.com/igawa6/peanuts-native/pull/3808), and the game crashes about 2.5 s after it starts (see [Sound](#sound)).

## Tested on

Retroid Pocket 5 (Snapdragon 865, Adreno 650, 8 GB, Android 13), on two builds of the test app:

| | `dev` at `23a3e5f3` with the fix | An older source tree with the same fix and profile | The same older tree, 2026-12-24 (UTC) |
|---|---|---|---|
| Driver | Turnip R28 A650 Compat (Mesa 27.0.0-devel `22c08cc53b`) | TurnipZ v0.5.0 (Mesa 27.0.0-devel `052b2a04bc`), patched locally to turn on `VK_KHR_map_memory2` | The same patched TurnipZ |
| Run | 6.7 minutes from a fresh pipeline cache: movie, title, loading a save, the hub, two turns of the first battle | 16 minutes: the same places, and battle play by hand | 35 minutes by hand |
| Frame time p50 | 16.67 ms | 16.67 ms | 16.67 ms |
| Frame time p95 (median of the 300-frame windows) | 16.73 ms | 16.72 ms | 16.73 ms |
| Slowest frame | 606 ms | 546 ms | 619 ms, not counting two pauses while the app was in the background |
| Dropped frames | 15 of 23,964 | 14 of 56,988 | 26 of 122,676 |
| Peak footprint | 1,893 MiB | 1,899 MiB | 1,857 MiB |
| Peak GPU memory | 1,375 MiB | 1,358 MiB | 1,369 MiB |

On 2026-12-24 `dev` of 0.2.3 at `810fbedd0`, which has the fix, built the game on the phone in 38 s. On Turnip R28 it ran for about a minute with no crash.

There is no frame-rate cap in the profile; the game presents at interval 1. On the [smoke route](profile/smoke.tsv), run on the first build, frame 1200 came at 22 s.

## Builds

| Version | Display | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v131072` | 1.1.0 | `6a1bf67d25fc2ed02671bdf93b3fe2de` | `baee264d3658fc6b6b581e5cbb662e3a` | `e30d2170165e907aba457c79fd83383d` |

## Sound

The game renders its sound through `audren:u`. SDK 7.4 gives the DeviceSink command ID 0x10, and the game's command list also holds two unrelated commands with ID 0x13, the DeviceSink's ID on SDK 16. The host took one of those for the DeviceSink, read 1,833 inputs from it and crashed. With the fix the log has `the only 0x148-byte command is ID 0x10, taking it as DeviceSink`.

## Shaders

- 65 shaders (52 pixel, 12 vertex, 1 geometry), all in `main`. None of the 53 RomFS files holds one.
- A full split took 11.9 s and a targeted one 0.6 s, with identical tables. All 68 SPIR-V modules are valid for `spirv-val`.

## Open

- Game speed was not measured.
- `mem_reserve` and `mem_alias` are the survey's guess. No run failed an allocation.
- Not tried: play past the first battle, the DLC, docked mode, the base game 1.0.0, Qualcomm's own driver (Vulkan 1.1 on this phone, below what the app needs) and other phones.
- `[RED] vk: ADPF session … not made` appears twice at the start and has no visible effect.
