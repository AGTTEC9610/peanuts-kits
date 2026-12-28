# MELTY BLOOD: TYPE LUMINA (`01001E30126A0000`)
<!-- games table row: sdk=11.4.9 | engine=French-Bread's in-house engine -->

Version 1.4.6, SDK 11.4.9. French-Bread's own engine on NVN, with Nintendo's NEX for online play. Modules `main`, `subsdk0` (the movie
library, NintendoSDK_movie) and `sdk`; the `sdk` and `subsdk0` builds are the same as
[Disco Elysium - The Final Cut](../01006C5015E84000/README.md)'s.

## Status

Provisional: it boots and plays at 60 fps on two Android devices with Turnip, in sessions of up to 50 minutes, and its save loads after a
restart. On one of them the app built the game on the device, with this profile built into a test APK (below).

## Tested on

- vivo iPA2693 (Snapdragon SM8850, Adreno 840, 15.2 GiB, Android 17 / SDK 37), Turnip `Turnip_Gen8_patched_V41` (Mesa 27.0.0-devel
  git-da3f9ea9b1), 2026-12-25, a test APK of Peanuts Native `dev` a046ee3ef with this profile built in, the pack made on the PC, and the app
  change igawa6/peanuts-native#3777 (Open). The `.pnk` itself was not imported.
- One session of about 13 minutes (46,800 frames, ended by the player), from an empty pipeline cache and without a prewarm seed: menus, a
  movie, loading, matches on four stages in a row and the game over screen. 60 fps median, frame time p50 16.66 ms and p95 19.03 ms (medians
  of the 300-frame windows), 34 of 46,786 frames dropped on screen, memory peak 2,027 MiB (GPU 377 MiB). 52 graphics pipelines, none
  failed. No `[RED]` line and no crash.
- In matches many single frames of the game's own thread take 24 to 34 ms, with the GPU busy for 2.5 ms; few reach the screen late.
  10 frames took 1.1 s to 2.7 s, around loading.
- 10 short audio underruns in the whole session. The host reports all 26 add-ons and the game opened the files of 22.
- Saving: the game committed its save three times in the first minute and once more after the matches. After a restart it opened that save,
  and the player saw the progress carried over.
- The smoke route (`profile/smoke.tsv`), played by the same test app from an empty save, twice: both save prompts, the title, and Free Training
  as Arcueid against Ciel, where the presses hit the dummy. 60 fps, no `[RED]` line. The stage differed between runs.
- motorola XT2611-1 (Adreno 829, 10.9 GiB, Android 17 / SDK 37), Turnip T31v2 (PurpleVK 27.0.0-devel git-4679de8e41), 2026-12-26, another
  tester: a test APK (769329dea) with this profile and a seed of 30 pipeline keys built in, and igawa6/peanuts-native#3777. The app made the
  pack on the device from a `.nup`. One session of about 24 minutes (87,300 frames, ended by the player), from an empty save and pipeline
  cache: 60 fps median, frame time p50 16.65 ms and p95 18.30 ms (medians of the 300-frame windows), 35 frames dropped on screen, two frames
  over a second (the slowest 1.76 s), memory peak 1,642 MiB, at the end. All 30 keys of the seed were made before the game started, none
  dropped. No `[RED]` line and no crash.
- The vivo again, 2026-12-26, a later test APK (`0.2.3-meltyblood3-test`), the same pack from the PC: about 50 minutes (181,500 frames), its
  input partly scripted. 60 fps median, p50 16.65 ms and p95 18.31 ms, 22 frames dropped on screen, the slowest frame 0.96 s. The footprint
  reached about 1,530 MiB after a third of the session and then stayed between 1,440 and 1,543 MiB. No `[RED]` line and no crash.
- On a Windows PC, with Peanuts Native 0523a3f1d: the full pack (`scripts/pack_android.py`) finished in 15 s. The three modules were
  rewritten with no `[RED]` line, all 79 shaders were translated, and all 88 SPIR-V modules are valid for
  `spirv-val --target-env vulkan1.3`.

## Builds

1.4.6, `main` build `9e47b9fa25c29c68a34782283ae10960`. No other version is registered or was looked at. The dump was already merged with
its update and does not say the update's number: `v1966080` is the newest update in the public TitleDB list (dated 2024-06-03, days after
1.4.6 came out) and was not read from a package.

## Files

- RomFS: 13,497 files, 4.45 GB, in loose folders: `PackFile`, `grpdat`, `bg`, `BattleRes`, `se`, `Bgm`, and one `___<Language>` folder for
  each language. 3,711 files are gzip (`.gz`). The two movies are `Movie/MB_OP.mp4` (the `romfs_marker`) and `Movie/MB_ED.mp4`.
- Add-on content: 26 add-ons in the dump. The one looked at (`01001E30126A1005`) holds one small CSV file.

## Shaders

- 79 shaders: 38 vertex and 41 pixel, from 82 loose BNSH files in `Shader/` (three repeat another's shader). None is a compute shader and no
  variation holds a pair, so `shader_pairs.tsv`, `pso_pairs.tsv` and `shader_facts.tsv` have only their headers.
- `main` names the `glslc*` functions as weak imports, which no module defines, and holds no GLSL source. No `.gz` file holds a BNSH or
  GLSL source once inflated.
- The full split took 19 s and the targeted split (`DM_SPLIT_TARGETED=1`, those 82 files) 2 s; their `shader_map.tsv`, `shader_facts.tsv`,
  `shader_pairs.tsv` and `pso_pairs.tsv` match byte for byte.

## Memory

- `mem_reserve` and `mem_alias` are the survey's guess, and `mem_stack` and `app_pool` are the defaults. `sys_resource` and `address_space`
  are what the NPDM declares.
- No `mem_used` row: the three rewritten modules take about 36 MB without their bss, which the default 64 MB covers.

## Open

- Qualcomm's own driver, and phones other than the two above.
- Peanuts Native without igawa6/peanuts-native#3777, which makes the friends service's play history key with no co-op node. `main` imports
  `GetPlayHistoryRegistrationKey`, whose failure closed another game (`0100F9301B30C000`) at its start; whether this game needs the change was
  not tried.
- The memory footprint rose from 700 MiB to 2,027 MiB in the first session and was still growing at the end, as it was on the motorola. It
  levelled off near 1.5 GiB in the 50-minute session, whose test APK had changes to the host's memory code.
- The `.pnk` itself, imported on a phone: every run so far had the profile built into the app.
- The prewarm seed, `seeds/vk_prewarm.bin`, from this kit: it holds 37 pipeline keys: 35 from Turnip (29 of the first session, one of a later run,
  five of a 50-minute session on 2026-12-26) and two from another key list of 2026-12-26 that came without a log, so its device and driver are
  not known. A first start with all 37 was not run (one with the first 30 was, on the motorola); no key is known to be from Qualcomm's own driver.
- The smoke route on a Mac.
- The add-on characters and costumes in play, and `pad_layout`, which is left at its default.
- Local and online versus.
