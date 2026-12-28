# Resident Evil (`010050F00BC1A000`)

Migrated from [Peanuts Native #1706](https://github.com/igawa6/peanuts-native/pull/1706), profile commit `d848fe262`, using `kitctl import`. The profile and shader tables were verified byte-for-byte before these kit notes were updated.

The HD Remaster. Base game 1.0.0 (v0), SDK 5.4.0. Capcom's MT Framework on NVN. Modules `main`, `subsdk0` (the SDK's movie module, NintendoSDK_movie) and `sdk`. It paces itself at 30 fps.

## Status

The gameplay observations below are from the earlier profile, not this `.pnk`. The converted kit has not been installed or played. The 2026-11-27 gameplay log was not retained, so measured gameplay duration, frame-time distribution and peak memory are unavailable. No fresh device validation is claimed.

Plays on Android. On an AYN Thor (Adreno 740), Android 13, Turnip 27.0.0-R2 on 2026-11-27, base 1.0.0 from the on-device `.nup` with the pack built here: it boots through the intro and plays a good stretch of the game (rooms, doors, cutscenes), with no rendering or audio problems seen. The native 30 fps step ran at normal speed. The Vulkan render targets and the H.264 movies are 1920x1080, and GPU time is about 3 ms a frame at 1x. The pack carried the translated shader library (19,060 shaders); nothing was translated on the device.

## Tested on

| Device | GPU | RAM | Driver | Android | Build |
|---|---|---|---|---|---|
| AYN Thor | Adreno 740 | 16 GB | Turnip 27.0.0-R2 | 13 | `6bec9b23b09df46c315aa6f4bfacf91c` |

## Builds

| Module | Build ID |
|---|---|
| `main` | `6bec9b23b09df46c315aa6f4bfacf91c` |
| `subsdk0` | `41097c438a36afd2e879fa6f5e0f0850` |
| `sdk` | `26ffb122262ca25e4c016c0af2f92a29` |

## What it needs

| Setting | Where | Why |
|---|---|---|
| 4 GB layout: `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`, `sys_resource 0x0` | [`game.tsv`](profile/game.tsv) | the NPDM declares no system resource: `main` sets a heap of at most the pool - 64 MB (a 3,328 MB heap region), as the survey's provisional profile gave it |
| `tex_flush_upload on`, `tex_dirty_upload on`, `depth_mode zero` | `game.tsv` | taken from The Great Ace Attorney Chronicles ([010036E00FB20000](../010036E00FB20000/README.md)), the other MT Framework game; not tried without them |
| `romfs_marker nativeNXx64/sa/NX_64/root.arc` | `game.tsv` | the archive with the engine's root shader package, as in Ace Attorney |

## Files and shaders

- Everything is under `nativeNXx64/`: 3,899 ARC archives (`*.arc`) of **version 9**, beside Opus sound, `.stqr` sound tables and 64 H.264 `.mp4` movies. Version 9 has 64-byte paths and a 0x54-byte directory entry: version 7's fields with a u32 (2 in every entry) before the offset; the first member starts at 0x8000, and every member is a zlib stream, even a 0x10-byte one stored in 0x18 bytes (`shader_split.py` `mtarc_members`).
- Shaders: 19,104 in three shader packages, each the only member of its archive: `sc\NX_64\root` (1,726), `sc\NX_64\Title` (56) and `sc\NX_64\Game` (17,322) in `nativeNXx64/sa/NX_64/{root,Title,Game}.arc`; 19,060 unique (9,530 vertex, 9,530 pixel). The records are not back to back as in Ace Attorney: binding data, a 0x20-byte header naming the control and code lengths, the control section (0x850 bytes on SDK 5), then the code area (`shader_split.py` `mtspk_headed_shaders`). The package's own vertex / pixel combinations are not read, so the vertex shaders are paired with the single-stage cover. All build.

## Resolution

1x is the recommended render scale (2x held about 70 degrees C against 60 at 1x).

## Found on this game

- **MT Framework ARC version 9 and its headed SPK records**: [ARC version 9 and headed SPK records](../../peanuts-docs/reference/shaders.md#arc-version-9-and-headed-spk-records).

## Open

- The system driver was only booted, with no picture or frame-time check on an idle phone: it is not a tested configuration.
- No released update was found. With a base and an update, the app asks to build anyway, and that build starts after the untested-version warning.
- The Mac was not re-run for this profile, and the iPhone was not tried.
- 2x was measured for heat only, not played at length.
