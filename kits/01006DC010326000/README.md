<!-- games table row: sdk=10.4.0 | engine=Unreal Engine 4.23, CRIWARE -->
# BRAVELY DEFAULT II (`01006DC010326000`)

The base game (`v0`), SDK 10.4.0. **Unreal Engine 4.23** with CRIWARE sound and movies (USM), rendering with **NVN**, 64-bit. Modules `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`. One pak, `Sunrise-E/Content/Paks/Sunrise-E-Switch.pak` (12.3 GB, 158,818 files, its index not encrypted), with 155,207 files in Zstd blocks and 2,823 in Zlib blocks.

## Status

**Provisional.** The profile started with `scripts/build_ipa_from_nsp.py`. The shader tables came from `shader_split.py`. The Zstd reader needed for this game's pak is available on `dev` through [#2787](https://github.com/igawa6/peanuts-native/pull/2787). Development builds with this profile and a pack made on a PC ran on the AYN Thor (Tested on). The opening, the first cutscenes, the beach fight and the first field drew correctly. No run crashed or reported a shader `not in the shader library`. Every run here is from before this was a kit ([igawa6/peanuts-native#2859](https://github.com/igawa6/peanuts-native/pull/2859)); none was built from the `.pnk`.

- **The newest runs (2026-12-16, the app at `c429f421`, the profile unchanged since `1bb19775`; each from an empty `temp/01006DC010326000`; background pipelines off and frame generation off; the panel at 60 Hz, measured 59.7 Hz):** two sessions, one per driver (Tested on), of 17.1 min (Turnip T30) and 17.4 min (Turnip P1), mostly docked, through the field near Halcyonia with the caps switched live. Both prepared all 8,257 of the profile's programs before the game started. No crash, no low-memory kill, no shader `not in the shader library`; the footprint peaked at 3,609 MiB (T30) and 3,564 MiB (P1). Five-second windows in the field (GPU over 10 ms a frame), frame time median / p95:

  | Cap | T30, docked | P1, docked | P1, handheld |
  |---|---|---|---|
  | 60 | 48.2 fps, 20.8 / 23.7 ms (165 s) | 55.4 fps, 17.7 / 22.3 ms (105 s) | 59.7 fps, 16.8 / 19.3 ms (25 s) |
  | 45, from 60 | 42.0 fps, 22.4 / 32.6 ms (20 s) | 44.8 fps, 22.3 / 24.2 ms (45 s) | 44.8 fps, 22.3 / 24.2 ms (15 s) |
  | 30 | 29.8 fps, 33.5 / 36.7 ms (145 s, lighter views) | 29.9 fps, 33.5 / 36.8 ms (160 s, lighter views) | |
  | 45, right after 30 | 29.8 fps, 33.6 / 36.4 ms (115 s): stays at 30 (Frame rate) | | |

  Game speed, timed against the in-game Play Time clock of the Main Menu (the field behind it) for 70-90 s per cap: 60 0.956 (T30) and 0.954 (P1), 45 0.984 and 0.986, 30 0.988 and 0.986 of real time, ±0.5 % (Frame rate).
- **The smoke route on the same app** (`smoke.tsv`; P1, a warm cache, an empty save, no input, the cap at 60 from the start, frame generation off): frame 1,500 at about 30 s against `reach 1500@60`, then 59.6 fps; the title screen at 60 s. The one `[RED]` line was the virtual pool's (Found on this game).
- **The run on the profile's last change (2026-12-12, the app at `1bb19775`, which the rebase onto `dev` made `8e096daf` with the same profile; an empty pipeline cache; background pipelines off as the profile recommends; the cap at 60):** 8.1 minutes of play after the save loaded, then 163 s with the game in the background; the console mode was switched from the in-game panel. Handheld (4.0 minutes): median 58.9 fps over 48 five-second windows, 9 below 55 and 3 below 45; frame time 16.8 ms median, 22.2 ms p95; GPU 6.8 / 7.6 ms (p50 / p90). Docked (4.1 minutes): median 55.6 fps over 49 windows, 22 below 55 and 4 below 45; GPU 9.3 / 15.6 ms. No draw skipped; 1,284 graphics and 23 compute pipelines, 0 failed. The first run waits for each pipeline it lacks: 2.95 s at the save's load (32 pipelines), frames of 0.1-1.1 s over the 7 s in which the beach fight and its dialogue start (about 126), then none over 0.2 s from new pipelines; in play the longest frames, 0.6-0.8 s, came on area loads. The beach behind the dialogue after the beach fight drew (Found on this game).
- **The caps (2026-12-11, the app at `19b41044`, docked, then the game's own mode; 9 minutes switched live 60 → 45 → 30 → 60, 3 each):** 60: 59.1 fps, frame time 16.9 ms median, 19.6 ms p95. 45: 44.8 fps, 22.3 / 27.6 ms, frames of one and two vsyncs. 30: 29.6 fps, 33.8 / 38.7 ms, no frame dropped. Game speed was not timed (Open).
- **Docked against handheld in the first field (2026-12-11, `98474991`, the cap at 60):** docked (1920x1080) held a median 44.7 fps with the GPU at 11.4 / 21.6 ms; handheld (1280x720) 59.1 fps at 7.5 / 13.5 ms. This is why the profile starts handheld (Frame rate).
- **The first run (2026-12-11, the app at `46845c23` with this profile not yet committed, an empty pipeline cache, background pipelines on, a new game):** 1,373 s. The preparing step made the shader parts of all 8,257 of the profile's programs in 36.0 s before the game started. 1,108 graphics and 22 compute pipelines, 0 failed; 8,748 draws skipped while a pipeline was made for the first time. 35 frames over 100 ms, the longest 12.6 s while the game loaded at the start of a new game.

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), 16 GB, Android 13; the panel at 60 Hz (measured 59.7 Hz) in the newest runs and the docked GPU profile (Found on this game), at 120 Hz (measured 118.2 Hz) in the earlier runs.
- Turnip T30: Mr_Purple's T30 build (`26.3.0-T30-1.4.359`), PurpleVK 26.3.0-devel (`git-62ac221a33`), Vulkan 1.4.359, driver ID 18, version `0x6802063`, through `DM_VK_DRIVER`.
- Turnip P1: Alliance-Sky's `Turnip_A6xx_A7xx_P1` (package version 1), Mesa 27.0.0-devel (`git-2648b2059f`), Vulkan 1.4.367, driver ID 18, version `0x6863063`, through `DM_VK_DRIVER`. Docked in the field it held 55.4 fps at the 60 cap where T30 held 48.2, with the GPU at 16.5 / 31.4 ms (p50 / p90) against T30's 12.6 / 23.9 (Status).
- The app's default settings with this profile: frame rate cap 60, console mode handheld, background pipelines off.
- The test app built with the simulated pack engine (`-PnxPackEngine=fake`); the pack made on a PC (`peanuts_build.py` → `pack_android.py`). That APK has no `assets/pack/tools.zip`, from which the launcher makes a game's program list (`ProfilePairs`), so the runs passed the same list through `env-01006DC010326000.txt` (`DM_PROFILE_PAIRS`), made from `shader_pairs.tsv` and `pso_pairs.tsv` as `ProfilePairs` makes it.

## Frame rate

The game caps Unreal at 30 fps, as on the Switch (`t.MaxFPS` 30 on the game and render threads), and presents at interval 1 (`rhi.SyncInterval` 1). The host writes the cap into both by name (`hle_fpslock.c`): 60 is `t.MaxFPS` 60 at interval 1, 30 is `t.MaxFPS` 30 at interval 2. 45 is no whole number of vsyncs, so the interval stays and `t.MaxFPS` 45 alone sets the rate, with frames of one and two vsyncs. The profile offers 30, 45 and 60 (`fps_modes`), the default 60 (`fps_target`).

- **45 on a 60 Hz panel** alternates frames of one and two refreshes (16.7, 16.7, 33.3 ms): the median frame is 22.3 ms, but a third of the frames stay on screen as long as at 30, and the on-screen p99 is 33.5 ms. 30 and 60 are whole refreshes and even.
- **Game speed.** The Main Menu's Play Time ran at 0.954-0.956 of real time at 60 on both drivers, at 0.984-0.988 at 45 and 30 (Status), with the menu holding 59.7, 44.8 and 29.8 fps. The host's own measure of the game's pace (the sound following it) stayed at 0.99-1.00 at 60 in the field. Why the clock lags at 60 alone is not known (Open).

- **Handheld by default** (`screen_mode always`). The game starts docked; docked it draws 1920x1080 and dips below 60 fps in the field on the AYN Thor (Status). The player may still pick docked in Console mode; the row's note says it dips.
- **To switch from 30 to 45 fps, select 60 first, then 45.** At 30 the host sets the present interval to 2. Selecting 45 directly leaves it at 2 and the game stays at 30 fps. Selecting 60 resets it to 1. The run from 60 to 45 held 44.8 fps (Status). The host change in [#3085](https://github.com/igawa6/peanuts-native/pull/3085) writes interval 1 for 40 and 45 on Unreal's rows.
- **Pacing at 60.0 fps.** The game imports `nn::ldn`, so every start arms Peanuts Local's co-op node (`DM_COOP=auto`), and in local play the acquire pacer keeps the host's 16.667 ms period instead of the panel's whole refreshes (`vka_panel.h` `vkpanel_tick`). On the Thor's 118.2 Hz panel two refreshes are 16.92 ms, and in the run on the profile's last change only 54 % of the frames stayed on screen for two refreshes (20 % for one, 25 % for three). At 60 Hz, where the game held 60, each frame stayed one refresh. The fps counters move with it, not the game's work.

### Docked field test with a warm cache

On 2026-12-12, the AYN Thor with Turnip T30 ran `1bb19775` at 1920x1080 with a 60 fps cap and frame generation off. The game screen measured 59.7 Hz. The log showed all 770 cached pipeline keys prepared in 3.6 s. Over seven consecutive five-second windows after resume (frames 6106-7753), the replay reported 46.8-47.3 fps. All 333 long-frame reports in those windows recorded zero new pipelines and zero new shader libraries. More prewarming may help a first encounter with a scene, but it would not address those delays.

The same session continued without a crash through the live tests. The table compares complete five-second windows with similar draw counts. The view varied, so small differences are inconclusive.

| Live setting | Draws per frame | Default fps | Test fps |
|---|---:|---:|---:|
| `DM_VK_PRESENT_PREWAIT=0` | 536 | 44.6 | 43.0-43.1 |
| `DM_VK_CHUNK_PASS=0` | 495 | 46.8-46.9 | 46.9-47.0 |
| `DM_VK_CHUNK_PASS=0` and `DM_VK_CHUNK=0` | 495 | 46.9 | 47.0 |
| `DM_VK_CHUNK=50` | 536 | 44.7-44.8 | 44.4 |

All overrides were cleared. None justified a profile change.

## Builds

| Module | Build ID |
|---|---|
| `main` | `05de5a7f20bd1532d139c16c0b3e8920` |
| `subsdk0` | `2c35246689bc9c3d21b19cebedd74646` |
| `sdk` | `204eaef83fe5e5617d0787c8ef01a080` |

The profile's `build`, `package` and `shader_versions` rows say `v0`. No update is supported: an update has another `main` and is not in `build`.

## Shaders

- `shader_split.py` over the base game writes 33,335 rows into `shader_map.tsv` (8,257 vertex, 24,566 pixel, 478 compute, 34 geometry): 31,294 from the game's cooked packages (`Sunrise-E/`), 1,342 from `Engine/GlobalShaderCache-GLSL_SWITCH.bin` and 699 from the engine's own materials (`shader_groups GlobalShaderCache=global #Engine/=engine #Sunrise-E/=game`). Each is a zlib stream of an LSLG record inline in its package (`shader_split.py` `ue_inline_shaders`); 8,257 variation pairs.
- `shader_files.tsv` from a full split with `DM_SPLIT_FILES`: the one pak. The pack step's targeted split reads 1,072 of its 158,818 files and writes the profile's tables byte for byte.
- The pack made on a PC holds 65,269 modules (555.7 MB library), all passing `spirv-val --target-env vulkan1.3`.
- A full split on a computer without an Oodle decoder (Windows) leaves 8 of the pak's files unreadable: two effect packages, a mesh and four lip-sync tables, in which `uepak.shader_map_entries` supposes an Oodle shader table no decoder can refuse there. None of them or their paired files holds an LSLG record, and the targeted split does not read them.
- **What the preparing step covers.** Unreal's shaders are single-stage, so `shader_pairs.tsv` pairs each of the 8,257 vertex shaders with a cover pixel shader for its output padding; none of the 23,369 pixel shaders the game draws with is in a pair. Shader parts are made for a pair's own resource layout, so the parts made at the start serve almost none of the game's real programs: in the cold run with background pipelines on, 382 of the 386 programs the cache lacked were in no list. Every new combination of shaders is made the first time it is drawn; the shader keys of these runs give the seed that makes them before play.

## Found on this game

- **Background pipelines off** (`recommend any pso_async=off`). The dialogue after the beach fight draws its blurred beach backdrop once, at its start. On a cold run with background pipelines on, 5 draws skipped there while 2 pipelines were made left the backdrop black for the whole dialogue; a warm restart drew it, and so did a cold run with them off (Status), which waits for each pipeline it lacks instead.
- **Docked GPU cost.** In the heaviest field view docked (the panel at 60 Hz, a warm cache), the game held 49 fps. `DM_VK_GPUPROF` put a frame at 11.3-13.4 ms of GPU time over 150 frames: the base pass into seven 1920x1080 targets 2.8 ms, two full-screen passes 1.5 and 1.3 ms, a 960x540 pass with its dispatches 1.5 ms. The replay recorded the frame in about 5 ms, and the frame ended on the GPU 33-37 ms after its recording began (15-16 ms in lighter views, where docked held 59.7 fps): with the two together over one refresh, about one frame in four slipped a refresh. `DM_VK_PRESENT_GRID=0` changed nothing.
- **Memory.** `mem_reserve 0x1028000000` and `mem_alias 0x1000000000`, the Switch's own sizes for the NPDM's 39-bit address space (`address_space 39`), with the default stack region and `app_pool` (3.21 GB). The rewriter's Unreal rules find the engine region (`packer/ue_region.py`: reserved at `main+0x11c4aa4`) and FMallocBinned3 (`packer/ue_malloc.py`: the UE 4.20 layout, constructor `main+0x107bda0`) in this `main`. The runs mapped at most 1.02 GB of the pool, with no refusal and no low-memory kill; the app's footprint peaked at 3,612 MiB. A smaller layout was not tried. `sys_resource 0x5000000` is the NPDM's 80 MB of system resource.
- **A virtual memory pool.** The game makes one NVN virtual pool: one `[RED] virtual pool …: aliasing physical pool pages is not yet on Android` at start, with nothing wrong on screen ([Sparse pool textures on the Vulkan replay read through the page table](../../peanuts-docs/reference/nvn-objects.md#sparse-pool-textures-on-the-vulkan-replay-read-through-the-page-table)).

## Open

- The game was not built or played from this kit's `.pnk`.
- 45 after 30 runs at 30 fps (Frame rate) until [#3085](https://github.com/igawa6/peanuts-native/pull/3085) lands.
- The Play Time clock lags real time by about 4.5 % at 60 fps and by about 1.3 % at 45 and 30 (Frame rate). It was timed only in the Main Menu.
- Docked 1080p does not hold 60 fps in the field on either driver (Status, Found on this game).
- The co-op node of every start keeps the pacer at 60.0 fps on panels that are not (Frame rate): pacing by the host's clock only once a session has another player.
- The display version 1.0.0 is that of version 0; it was not read from the game's control data.
- The Qualcomm system driver was not tried.
- Only the opening chapter and the first field were played.
- The picture was not compared with a Switch.
