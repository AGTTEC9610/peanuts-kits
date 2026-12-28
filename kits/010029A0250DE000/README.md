# Dark Auction (`010029A0250DE000`)
<!-- games table row: sdk=19.3.16 | engine=Unity 2022.3.62f2 IL2CPP (URP 14), FMOD -->

## Status

Update 1.0.7 starts, loads a save and plays at 60 fps in the entrance hall, on an AYN Thor. Only the hall was played ([Open](#open)).

At the 60 fps cap (the default): 102 windows of 5 s in play (8.5 minutes), each at 60.0 fps; frame time p50 16.68 ms; GPU 3.8 to 12.5 ms a frame (the windows' p50). Over the whole run, start and loading included: 22 of 33,288 frames dropped, slowest frame 405.8 ms (before play). The scripted walk often faced a wall, which is lighter than an open view of the hall (the first window in play, an open view: GPU 11.1 ms). The game speed was not timed, and the lower caps were not run, so the caps are marked experimental (`fps_limit_present 1`).

Two patches of `main` ([patches.tsv](profile/patches.tsv)) save CPU and GPU work. The game runs without them.

- **Decals:** URP's decal feature adds its passes, and asks for a DepthNormals prepass of the whole scene, in rooms without a decal too. The patch runs both only while a live decal exists. Measured as a code mod on Peanuts Native 0.2.2.1, together with the lip sync patch and a faster `memcmp` that this kit does not have, in one view of the hall, one reading a side: 2,063 → 1,151 draws, GPU 12.5 → 10.1 ms, CPU 255 → 222 %, 60 fps both. Outside the minimap, 16 pixels of the picture differed by more than 12 levels.
- **Lip sync:** uLipSync's low-pass filter handles four samples at a time. No voice played in the measured views, so what it saves on a phone is not known.

## Tested on

- 2026-12-23, AYN Thor (Snapdragon 8 Gen 2, Adreno 740, 12 GB, Android 13), Turnip v27.0.0-R4-patched (Mesa 27.0.0-devel `dbfb907dbf`, Vulkan 1.4.370, driver ID 18). Test app of `peanuts-native` `dev` `a046ee3ef` with this profile in it, and a pack made on a Mac with the same tree, from an empty pipeline cache.
- The input in play was scripted: walking, turning and pressing A and B in the hall, from a save.
- 190 graphics and 37 compute pipelines, 0 failed; no `[RED]` line. Memory footprint at most 2,308 MiB, GPU memory 833 MiB. Thermal status 0.

## Builds

| Version | `main` build ID | `subsdk0` | `sdk` |
|---|---|---|---|
| 1.0.7 (`v458752`) | `4881cbbe41130eab1f9d74181a93e69a` | `8205ead9e1f93d8b2337feaddefac330` (NintendoSDK_movie) | `8af286d7bfb124125a15e96a39cb1ab7` |

## Shaders

32,162 shaders: 32,151 in 18 of the 2,342 RomFS files and 11 in `main`. A targeted split gives the full split's four tables byte for byte (full 13.8 s, targeted 16.5 s on a Mac, one run each).

## Open

- Ten minutes of play, play by hand, and everything outside the entrance hall.
- The rooms that hold decals (on B1, 4F, 9F and the roof), with the decal patch.
- The exported `.pnk` on a device: the app refuses code patches from an unsigned kit, so the run used the profile built into a test app.
- Qualcomm's driver, other Turnip builds and other phones.
- The caps below 60 fps, and the game speed at any cap.
- `mem_reserve` and `mem_alias` are the survey's guess.
- Handheld mode, the movies, and a smoke route.
