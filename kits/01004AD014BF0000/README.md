# Sonic Frontiers (`01004AD014BF0000`)

Switch update 1.4.1 (`v458752`) over the base game (`v0`), SDK 13.3.2. SEGA / Sonic Team's game on Hedgehog Engine 2 with CRIWARE (`.acb` / `.awb` sound, `.usm` movies). The registered modules are `main` and `sdk`. The base game alone is not registered.

## Status

Provisional. On an AYN Thor the game builds on the phone, boots and plays at its own 30 fps. Use **Turnip 27.0.0-R2**: it played the open zone for 30 minutes with no crash. Turnip T30 hangs the GPU in the open zone, and Qualcomm's own driver leaves the terrain out (Open). With the app fix [#1679](https://github.com/igawa6/peanuts-native/pull/1679), Cyber Space 1-1 drew with correct lighting on T30 (30.4 fps presented, 32.8 ms a frame, the GPU busy 7.7 ms p50 / 8.1 ms p90). Without that fix everything out of direct sun is black ([below](#the-lighting-needs-an-app-fix)). The profile offers no frame rate caps; game speed was not measured.

## Tested on

- AYN Thor: Qualcomm QCS8550 (Adreno 740), 14.9 GiB of reported RAM, Android 13.
- Turnip 27.0.0-R2 (Mesa 27.0.0-devel, `git-2648b2059f`): 30 minutes in the open zone (Kronos Island), 54,905 frames, no crash and no GPU hang. 30.4 fps median over five-second windows, lowest window 15.2 fps. PSS peak 3,071 MiB. The build was dev `3476a7839` + [#1679](https://github.com/igawa6/peanuts-native/pull/1679) + this profile + a hang trace diagnostic. The smoke route passed on `bcdcf7631` (dev `d5d0f9c63` + [#1679](https://github.com/igawa6/peanuts-native/pull/1679) + this profile), at 30.4 fps, p95 35.4 ms.
- Turnip PurpleVK T30 (26.3.0-devel, `git-62ac221a33`, driver `0x6802063`): boot, the title screen and Cyber Space 1-1. In the open zone the GPU hung in four runs of four (Open).
- Qualcomm's own driver: a short run only; the terrain was missing (Open).

## Builds

| Version | Display | `main` build ID |
|---|---|---|
| `v458752` | 1.4.1 | `d7a05d106ff46fc0c09605c54dc8fbbd` |

## What it needs

| Setting | Where | Why |
|---|---|---|
| `mem_used 0x6000000` | `game.tsv` | `nninitStartup` sets a heap of the total memory less the used memory less 1 MB (`SetHeapSize 0xc9400000` with the default 64 MB reported), and the rewritten modules take 94 MB (`main` 77.8 MB, `sdk` 14.3 MB on Android): heap and modules were past the pool, and Rsdx's memory system asserted (`hhRsdxMemorySystemMemory.cpp` line 155). 96 MB reported leaves both inside it |

### The lighting needs an app fix

The G-buffer shaders write their flags byte as the constant 66.5 / 255 into the albedo target's alpha. The Switch rounds that halfway value to the even code (66), Adreno up (67, bit 0 set), and the final lighting shader (`43dbf27415f793a1`) applies the sky's fill light only when bit 0 is clear: everything out of direct sun draws black. The fix is in the app and not merged yet: [#1679](https://github.com/igawa6/peanuts-native/pull/1679), with the question whether it becomes the default for every game or stays a profile key (`unorm_tie_rtne`) in [#2257](https://github.com/igawa6/peanuts-native/issues/2257). The app does not know that key yet, so this kit does not carry it. If it stays a key, the kit gets it in a new version.

## Shaders

The RomFS holds 1,418 `.pac` archives under `raw/` (Hedgehog Engine 2's PACx 403, LZ4 chunks), 166 `.acb` and 91 `.usm`; there is no loose BNSH. The shaders are Needle (`HNSHV002`) containers, in `main` and in `raw/NeedleShader.pac`, read by the split's `needle_shaders` (the same reader as the Switch 2 Definitive Edition's NVN2 shaders, here NVN). No game decoder or Mac host is needed.

The split gave 6,587 shaders (4,413 pixel, 1,775 vertex, 399 compute; 4,273 from `raw/NeedleShader.pac`, 2,314 from `main`) and 7,100 variation pairs. The 1,775 vertex shaders are single-stage programs, paired with a cover of 4 pixel shaders.

| Split | Files scanned | Time (Windows PC, from the `.nup`) |
|---|---|---|
| Full (`DM_SPLIT_FILES`) | 1,871 | 45 s |
| Targeted (`DM_SPLIT_TARGETED=1`) | 1 (`raw/NeedleShader.pac`) | 7 s |

Both splits were run with the current `shader_split.py`: their tables (`shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv`, `pso_pairs.tsv`) match each other and this profile's, byte for byte, and `shader_files.tsv` (the one RomFS file with shaders) is the full split's. The phone's Prepare on the Thor reported the same (`targeted split: its tables are the profile's, byte for byte`).

## Open

- The lighting fix above is not merged. Every run under Tested on had it, with `unorm_tie_rtne on` in the profile.
- The `.pnk` made from this folder has not been played.
- Turnip T30 hangs the GPU in the open zone, four runs of four (frames 13,685 to 29,685). Each time it stops in compute shader `a0bcb141d5c829ec` (groups 512,1,1) and the kernel reports `gpu timeout`, with no page fault. Its inputs look complete and harmless, and three builds of the shader hang the same way. It looks like a T30 driver problem; use Turnip 27.0.0-R2.
- Qualcomm's own driver leaves the open zone's terrain out. Not looked into.
- Game speed against a stopwatch, and frame times at each cap the profile could offer.
- A Cyber Space stage on Turnip 27.0.0-R2.
- The pipeline keys of a fresh-cache run per driver for the prewarm seed.
- The base game alone (`v0`).
