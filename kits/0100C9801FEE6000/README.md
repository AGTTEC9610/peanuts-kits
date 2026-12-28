<!-- PEANUTS: new profile (not in Banana Native), added 2026-12-03 -->
# Yakuza Kiwami (`0100C9801FEE6000`)
<!-- games table row: build=1.01 | sdk=18.3.2 | engine=RGG Studio's engine (before the Dragon Engine), CRIWARE -->

Update v65536 (1.01), SDK 18.3.2. RGG Studio's engine from before the Dragon Engine, on **NVN**, with CRI sound and USM movies; `main` carries the PC port's graphics settings code (`GraphicsSettings`, `VSyncEnabled`, `FullFramerateCutscenes`). The ExeFS holds `main`, `sdk` and `subsdk0` (NintendoSDK_movie). `main` loads one NRO, the minigame module (`data/module/nnx/lexus_minigame_nnx_retail.nro`).

## Status

Started from the NSP script's provisional profile (survey on Linux, so the heap check did not run and the memory keys but the alias region are the survey's guess).

- **Plays on Android** on both drivers below, with the same APK: Kamurocho's streets, street fights with Heat Actions, the Peace Finance office and its boss fight, cutscenes, the pause and main menus. No crash, no shader missing from the library.
- **Frame rate:** 60 fps in streets, fights and a minigame at the interval the game sets (a rewriter cut, see [Frame rate](#frame-rate)), and the profile offers 20-120 fps through display pacing; cutscenes follow the same display pacing and run at the frame limit too (no cutscene cap). At the 120 cap the 822 s run reported 115.57 fps average, 1% low 53.33 fps, 36 stutters and 10.77 W average; a street fight ran 119 to 120 fps at the right speed. Figures per 5-second window; single frames up to about 1 s are scene loads.

| Driver | Play | Median fps | Median frame time | Slowest window | Windows under 95 % of 60 | GPU busy (median) |
|---|---|---|---|---|---|---|
| Turnip Gen8 V39 | 9 min | 60.3 | 16.59 ms | 39.9 fps (a scene load) | 5 of 69: the start, first pipeline compiles, scene loads | 5.1 ms |
| Qualcomm 512.842.43 | 13 min | 60.3 | 16.58 ms | 40.7 fps (a scene load) | 9 of 122: the start, first pipeline compiles, scene loads | 10.1 ms |

- **Game speed:** a Climax Battle's timer counts 10 s in 10 s of real time at 60 fps; a 5-second walk in a straight line covers the same distance at 30 and at 60, and fights and Heat Actions play at the same speed at both.
- **Memory peak:** footprint 1,839 MiB on Turnip (9 min), 3,346 MiB on Qualcomm's driver (13 min; 2,005 MiB already at frame 3,000), growing as new areas load.

## Tested on

- Motorola Signature (Adreno 829, 12 GB, Android 17), 2026-12-03, test APK at host commit `56d4b67987ac`, `PN_BUILD_ID=AE90FD64E7B2FE1E…`.
- Turnip Gen8 V39 (Mesa 27.0.0-devel, git-2648b2059f): `0100C9801FEE6000-20261203-122214.log`, cold caches; peak footprint 1,839 MiB. Turnip 27.0.0-R2 was not run: it draws broken images on Adreno 829.
- Qualcomm's driver 512.842.43 (Vulkan 1.4.295): `0100C9801FEE6000-20261203-152103.log`, cold caches; peak footprint 3,346 MiB.
- OPPO OPD2409 (Adreno 830, 15.1 GiB, Android 17 / SDK 37), 2026-12-20, v1.3.64 (1000077, host `4d3f37bdbb4d`, `cutscene_30` removed): Turnip Gen8 patched V41 (Mesa 27.0.0-devel, git-da3f9ea9b1, driver 0x6863063): `0100C9801FEE6000-20261220-051734.log`, 822 s at the 120 fps cap; report 115.57 fps average, 1% low 53.33, 36 stutters, 10.77 W average, 2.45 Wh; peak footprint 1,461 MiB.

## Builds

| Build | `main` build ID | Note |
|---|---|---|
| v65536 (1.01) | `ae90fd64e7b2fe1e86ac87f8b3ee4592` | the only build of this profile |

The base game 1.00 has no build row: install the update.

## Memory

The NPDM declares 64 MB of system resource and `main` never sets a heap: the game maps its memory itself in the alias region. Its allocator reserves a 32 GB address region at boot (`main+0x379938`, reserved at `main+0x6b62c`) and does not check the result: in a smaller alias region the reservation fails and the first allocation reads a null free list (`CRASH sig=11 addr=0 pc=main+0x61dec`, right after `ro::Initialize`). The profile takes a 64 GB alias region (`mem_alias 0x1000000000` in a `mem_reserve 0x1028000000` block, as the Unreal profiles); on Android it is address space only.

## Files and shaders

- **PARC archives and SLLZ streams.** The shaders are GLSLC outputs in the `.fxo`, `.vso` and `.pso` entries of the four `data/shader/*.par` archives and in 59 of the 60 SLLZ streams linked into `main`. `shader_split.py` `parc_shaders` and `sllz_streams` read them ([RGG Studio PARC archives and SLLZ streams](../../peanuts-docs/reference/shaders.md)); of the other 2,969 archives the split reads only the tables.
- Split result: `shaders: 2462 (compute 1, geometry 9, pixel 1193, vertex 1259)`, 1,259 vertex–pixel pairs, 32 s from the `.nup`.
- Targeted split (`DM_SPLIT_TARGETED=1`, `shader_files.tsv` from a full split with `DM_SPLIT_FILES`): 4 of the 5,040 RomFS files, 10 s; the four tables are byte for byte the same as the full split's.
- Three CRI sound archives hold only an ITOC table (`data/soundcpk/bgm.cpk`, `data/soundcpk/se.cpk`, `data/stream/se.cpk`): the split names them in a red line; they hold no shader.

## Frame rate

The game's logic steps by a frame time in a global (`main+0x25a1d60`, read by about 330 sites, such as `timer -= dt`), so its speed does not follow the frame rate. Its pacing comes from the sequence manager (`[main+0x25986f0]`): every frame it asks for the automatic present interval (`main+0x2857b0` calls `main+0x4d6fc` with -1), whose hook `main+0x359300` returns the value on top of the manager's interval request stack, at least 1 (`+0xc` the top, `+0x10` its index, `+0x14` the stack; bit 31 marks a request of the sequence system). Read on the phone through the live control (`DM_CTL` `peek`):

| Where | Index | Top | Interval asked |
|---|---|---|---|
| Streets | 1 | `0x80000002` | 2 |
| A street fight | 1 | `0x80000002` | 2 |
| A minigame | 2 | `0x00000002` | 2 |
| A story cutscene | 2 | `0x80000002` | 2 |

The game asks for 2 in play as well as in cutscenes, and 1 in menus. The PC version plays at 60 fps but for its cutscenes (its `FullFramerateCutscenes` setting; on the Switch the setting's code is there but nothing reads it). A rewriter cut in the hook (`patches.py`, 9 instructions in place) keeps the game's value only for a sequence request of 2 or more stacked above the base (index 2 or more, bit 31 set: the cutscenes) and returns 1 otherwise. The automatic interval path (`main+0x4d6fc`) uses that hook answer only while `[main+0x25a1d90]` is 0; when the flag is set it ignores the hook and computes the interval from the previous frame time (`main+0x25a1d60 * 60`, rounded up). After a 30 fps cutscene frame that asks 2, the host's 30 fps cadence keeps the next frame at 33 ms, so without the second cut play stayed at 30 fps afterwards. A second cut (`main+0x4d754`, `csel w8, w0, w8, eq` to `mov w8, w0`) always takes the hook's answer (1 in play and menus, 2 for the sequence-manager cutscenes). `present_interval display` with `fps_limit 60`, `fps_limit_max 120` offers the frame limits 20-120 and presents both play and cutscenes at the display tick (no cutscene cap). On the 2026-12-20 run the eight interval-2 sequence-manager segments (the cutscenes) averaged 116.3-119.4 fps, matching the 119-120 fps play around them, and play stayed at 119-120 fps after each cutscene; no visual anomaly was seen. A street fight at the 120 cap ran 119 to 120 fps with the game's speed normal.

## Rewriter

`main+0x91b24c` is an adr-relative jump table whose index is copied after a bounds check 23 instructions away; `jump_scheduled_offsets(adr=True)` reads it ([Adr-relative jump tables with a distant guard on a copied index](../../peanuts-docs/reference/rewriter.md)).

## Open

- Frame limits 20-120 are offered through display pacing for play and cutscenes alike; the 120 cap was measured over the 822 s run (115.57 fps average, 1% low 53.33, play 119-120 fps, cutscenes 116.3-119.4 fps), while the other intermediate caps have not each been measured on a phone.
- Not tested on Qualcomm's driver with the high-frame-rate cutscene profile (the 2026-12-03 Qualcomm runs were at the game's own 60 fps pacing).
- Not tested: every minigame (one was run at 60), Turnip 27.0.0-R2 (see Tested on).
- `[RED] [nvn] shader-code pools: more than 1024 live`: past 1,024 shader-code pools the host places later ones as before, which costs memory, not the picture.
- On Qualcomm's driver, `[RED] vk: graphics pipeline library (pre-rasterization): -13` three times: those pipelines are made whole instead.