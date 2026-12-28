# DAEMON X MACHINA

<!-- PEANUTS: a Peanuts Native profile and note (Banana Native has none for this title). -->

Update `v786432` (1.4.2), SDK 5.3.0. Unreal Engine 4.16 (pak version 5) with CRIWARE, on NVN. Modules `main`, `subsdk0` and `sdk`.

## Status

- Completely playable. A run of 2026-12-02 lasted about 19 minutes of play: median 59.6 fps (142 readings), frame time p50 16.65 ms, memory footprint about 2.5 GB and GPU memory about 1.4 GB, no `CRASH` and no `[RED]` line.
- 60 fps comes from one cut in `patches.tsv`: the game's start-up command `t.MaxFPS 30` is read as 60 ([game-patches.md](../../../peanuts-docs/agents/game-patches.md)). It is a stand-in for the console variable finder, which does not read this build.
- `fps_limit 60` lets the launcher offer 60, 45, 40 and 30. Only 60 was measured.

## Tested on

AYN Odin 2 Portal (Snapdragon 8 Gen 2, 8 GB, Android 13), Mesa Turnip T30 (driver ID 18), a `peanuts-native-0.1.9-dev` build.

## Builds

| Version | Display | `main` build ID |
|---|---|---|
| `v786432` | 1.4.2 | `937209e79e2e0e5ddcaf0bb2505e90c8` |

The cut is keyed to this build ID, so another build runs at the game's own 30 fps until its address is carried over (`dm/tools/nso_fnmap.py`).

## Shaders

6,686 shaders (1,082 vertex, 5,191 pixel, 3 geometry, 410 compute), all from the shader code archives of `turtle-Switch.pak` (`shader_groups /turtle/=game`). The split needs the pak version 5 reader of `uepak.py`.

## Open

- The 45, 40 and 30 caps, and the game's speed at them, are not measured.
- The Qualcomm system driver, the base game's RomFS and DLC are not tested.
- Three pak members compressed with Oodle or LZ5 (`Model/BG/CLASS/City/ST/ST_UdGateAH_300.uexp` and two particle system `.uasset` files) are not decoded by the split without the Mac host's decoder.
