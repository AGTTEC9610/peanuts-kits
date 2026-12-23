# Resident Evil 5 (`010018100CD46000`)

## Status

On host 0.1.9, update 1.0.3 reached sustained frame presentation on Turnip
T30 and the Qualcomm system driver. The game controls frame pacing and the
profile offers no cap overrides. In session order below, median frame times
were 16.91, 16.92 and 16.86 ms, slowest frames were 1,577.12, 1,034.86 and
1,006.98 ms, and median audio-derived speed was 0.989×, 0.990× and 0.990×.
Median frame rate was 59.2 fps in all three sessions.

### Shaders

On the earlier toolchain, the full desktop split found 19,730 shader keys in 37.019 s. The targeted split
scanned four of 17,487 RomFS files in 3.317 s and reproduced the shader map,
facts, shader pairs and PSO pairs byte for byte.

### Memory layout

The rewritten `main`, `subsdk0` and `sdk` occupy `0x3b90000` bytes after
16 KiB alignment. The host rounds their combined size to 60 MiB, within the
default 64 MiB used-memory allowance. The other memory settings are survey
estimates. The NPDM declares zero system-resource memory.

## Tested on

The Peanuts test app used host 0.1.9 (`b31770ad29a5`) on an AYN Thor with
Adreno 740 and Android 13 (QCS8550, 12 GB configuration).

| Driver and session | Last timing frame | Median fps (lowest window) | Median p50 / p95 (ms) | Slowest frame (ms) | Median game speed | Peak sampled footprint (MiB) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Turnip T30 (@Mr_Purple_666), 26.3.0-T30-1.4.359 (PurpleVK 26.3.0-devel, git-62ac221a33), `092026` | 107,400 | 59.2 (41.7) | 16.91 / 20.08 | 1,577.12 | 0.989× | 2,162 |
| Same Turnip driver, key collection, `135910` | 31,800 | 59.2 (47.9) | 16.92 / 19.785 | 1,034.86 | 0.990× | 2,621 |
| Qualcomm system driver, build 69e13475cb (I1df7ad3aa9), key collection, `140856` | 21,000 | 59.2 (48.7) | 16.86 / 21.50 | 1,006.98 | 0.990× | 1,966 |

Frame percentiles are medians across 300-frame windows. The slowest frames
were in the first window of each run. FPS comes from the Vulkan pace windows
and game speed from the audio pacing samples. The longer Turnip log covers
about 30 minutes from startup. All three runs used an existing save and ended
by user action. The first Turnip run logged zero enabled cheats. The two key
collection runs logged six and five enabled cheats, respectively.

## Builds

Update 1.0.3 (v196608) is the package build. Capcom's MT Framework renders
through NVN on SDK 6.5.0. The profile lists build IDs for `main`, `subsdk0`
and `sdk`. All three logs report main build
`4E46401BF2FE53A44B69CC07FD951FE600000000000000000000000000000000`.

### Found on this game

- Shader extraction uses the MT Framework ARC v7 reader.

## Open

- Current dev needs a fresh Prepare and device runs on Turnip and the system
  driver. The Android smoke route starts with a fresh save, takes no input and sets a provisional boot threshold from the earlier
  Turnip log. Replay with cheats off still needs a device check. Cold launch
  with a prewarm seed is untested. The speed estimates use audio pacing. An in-game timing
  measurement and SurfaceFlinger FPS are pending.
- The cutscenes are black without `movie_nv12_colorspace 2`. The core should not need the row: [#161](https://github.com/davdxpx/peanuts-kits/issues/161).
- Companion availability and behavior are unverified.
- Other game builds are untested.

## Device log notes from the original pull request

The original profile and its evidence are in [peanuts-native #2335](https://github.com/igawa6/peanuts-native/pull/2335). On December 8, a test build based on dev `14a49846` with additional local changes ran on an AYN Thor (QCS8550, Adreno 740, 11 GiB visible RAM, Android 13), update 1.0.3, with cheats off. Turnip T30 (PurpleVK git-62ac221a33) played for about 11 minutes after the opening cutscene; Qualcomm system driver 69e13475cb played for about 5 minutes. The cutscene displayed with `movie_nv12_colorspace 2`; it was black without that setting. The logs recorded no crash or kill, peak process RSS of 1,988 MiB and 1,718 MiB respectively, and SurfaceFlinger at 59.2 fps over 5 seconds on both drivers. Turnip 27.0.0-R2 was not run.

These are notes from the prior app build, not a test of this kit or of this source head alone. The logs are in [this gist](https://gist.github.com/aldotms89/60066cc172c1c86a9068f430990f8755): about 15 minutes on Turnip and 8 on the system driver, both at 59 fps in the median, and one run without the colour row. The smoke route and kit file need a device replay; the four memory layout rows remain survey estimates.
