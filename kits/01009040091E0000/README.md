<!-- PEANUTS: new profile (not in Banana Native), added 2026-12-18 -->
# Wolfenstein II: The New Colossus (`01009040091E0000`)
<!-- games table row: sdk=4.4.0 | engine=id Tech 6 (GLSLC) -->

Update 1.2 (v131072). id Tech 6 (GLSLC) on NVN, SDK 4.4.0; modules `main` and `sdk`. NPDM: 39-bit address space, 0 MB system resource. Shaders are IDCL v12 (Oodle Kraken) `.resources` archives: 4,366 shaders (583 compute, 543 geometry, 1,577 pixel, 1,663 vertex) split from `base/gameresources.resources`, `base/patch_1.resources` and `base/patch_2.resources`; 1,628 variation pairs. Provisional profile.

## Status

Played on a phone: boot, title, menus and the 3D campaign with player control. No crash, no `SetHeapSize` failure, no missing shader and no pipeline failure. The last run (v1.3.44, 785 s) averaged 29.8 fps (1% low 18.6, 20 stutters) at the game's own 30 fps, with sound on both outputs.

- **Frame rate — only 30 fps is normal speed.** The game sets NVN present interval 2 at startup (`present interval 1 → 2`) and steps its world 30 Hz per presented frame. Display pacing at 60 fps runs the game 2x and at 120 fps 4x (owner's phone runs, 2026-12-18). The profile keeps the game's own interval (`present_interval` left to its default `game`), with no `fps_limit`, `fps_modes` or `fps_limit_present` rows: 30 fps, normal speed, menus included, as on the Switch. Higher caps are not offered; true 60 fps needs the game's fixed 30 Hz frame step patched, a host cap only fast-forwards it.
- **Memory:** `mem_used 0x8000000` (128 MiB) is required: with the default 64 MB reported, `SetHeapSize` fails (`ResultLimitReached`), `nn::mem::StandardAllocator` stays null and the game crashes at its first `Sys_Alloc` (`sdk+0x89e78`, reading 0x1). With it the game boots and plays; footprint peaked at 2,261 MiB.
- **Shaders:** 4,366 shaders (583 compute, 543 geometry, 1,577 pixel, 1,663 vertex) and 1,628 variation pairs from the IDCL v12 archives `base/gameresources.resources`, `base/patch_1.resources` and `base/patch_2.resources` (`shader_files.tsv`). All render in play; no missing shader in the runs.
- **Sound:** two AudioOuts (`audio #0`, AudioRenderer, 2 channels; `audio #1`, default device, 6 channels); both play through 48 kHz stereo AAudio streams. The 785 s run had a few underruns (audio #0: 24, 20, 5 and 21 in four 2000-callback windows; audio #1: 3, 1). The 0637 run's lost sound was an audio-focus loss without a gain on ColorOS (fixed host-side separately, see Open).

## Tested on

| Device | Driver | Result |
|---|---|---|
| OPPO Pad 4 Pro (OPPO OPD2409), Snapdragon 8 Elite, Adreno 830v1, 15.1 GiB RAM, Android 17 (SDK 37) | Turnip_Gen8_V39-patched (`Mesa 27.0.0-devel (git-2648b2059f)`, Vulkan 1.4.367, driver ID 18) | Boots through title and menus into the 3D campaign; 30.0 fps steady (29.8 avg over 785 s, frame interval p50 33.3 ms), 30 fps in menus too. Earlier runs: 755 s, 264 s, 228 s, 317 s. No crash, no missing shader. |
| OPPO Pad 4 Pro (OPPO OPD2409), Adreno 830v1, Android 17 | Qualcomm system driver | not run |

## Builds

| Build | Display version | `main` | `sdk` |
|---|---|---|---|
| v131072 (package) | 1.2 | `f2fe5ef877839f4f9334388d278366b2` | `9de92bad67c4150268943ab4843ace65` |

## Files and shaders

- 4,366 shaders (1,663 vertex, 1,577 pixel, 543 geometry, 583 compute) in 3 RomFS files: `base/gameresources.resources`, `base/patch_1.resources` and `base/patch_2.resources` (`shader_files.tsv`); the IDCL v12 archives are Oodle Kraken compressed, with the id Tech 6 header layout.
- 1,628 vertex / pixel variation pairs (`shader_pairs.tsv`).
- Full split tables written by `packer/shader_split.py`; targeted split not run yet.

## Open

- **Engine changes this profile relies on (not in this pull request):** the unsized storage-buffer write span (`nvn_buf_span` / `stage_writes` clamp, `engine/gfx/nvn/hle_nvn.c` and `engine/gfx/vk_android/vka_draw.c`): without it the 3D scenes fell to 22–27 fps with GPU idle, flicker and 219 MB a frame of texture re-uploads; with it `pace cost` recording is 3–4 ms and 30 fps holds. The id Tech 6 layout of `ssr_idcl.py` is needed to split this game's shaders. The audio-focus retry (`AudioFocus.java`, `GameActivity.java`) is needed on ColorOS when a focus loss gets no gain. They will be sent as separate pull requests.
- **Frame rate:** only the game's own 30 fps. 60/120 fps caps are not offered: they accelerate the game (2x / 4x). Speed at 30 fps is normal.
- **Memory:** `mem_reserve 0x100000000` and `mem_alias 0x10000000` are survey guesses (`# guess` in `game.tsv`); the heap check has not run. Footprint peaked at 2,261 MiB.
- **Shaders:** the targeted split of `shader_files.tsv` was not run; late-campaign shader variants were not all exercised.
- **Smoke route:** `smoke.tsv` is a phone-only boot route (fresh save, no input keys); the presses into the game were not recorded with `DM_KEYS`.
- **Sound:** underruns logged (tens of ms of zero padding in some windows); listening by ear (crackle) was not checked.
- **Qualcomm's system driver**, iPhone, iPad and Mac were not run.
