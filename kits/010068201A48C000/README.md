<!-- PEANUTS: a Peanuts Native profile and note (Banana Native has none for this title). -->
# The Mortuary Assistant (`010068201A48C000`)
<!-- games table row: sdk=17.5.8 | engine=Unity 2022.3.28f1 IL2CPP, FMOD | comment=PEANUTS: a Peanuts Native profile; tested on Android (POCO X7 Pro, PanVK) -->

Update 1.0.8 (v524288) over the base game. SDK 17.5.8. Unity 2022.3.28f1 IL2CPP on NVN, FMOD audio (9 banks). Modules `main`, `subsdk0` (the movie module, `NintendoSDK_movie`) and `sdk`. No DLC.

## Status

**Plays on Android (POCO X7 Pro, Mali-G720, PanVK).** Opens and runs; three runs on the 9 GB / 8.375 GB layout with no crash (4,109 / 2,175 / 1,200+ frames, each ended by the user). FSR 1 on: GPU busy 21-40 ms/frame vs 120-140 ms off, game mostly 40-50 fps. Frame generation does not help: the game already runs near 60 Hz most of the time, so there is no free refresh slot for a generated frame (1 generated frame in a whole run). Area changes freeze the game for ~1.5 s: the host's pool give-back blocks the game thread (see [Memory](#memory) and issue #1012). Game Turbo (adding the test APK to Xiaomi's game list) made no difference in the heavy scene.

## Tested on

- Android: POCO X7 Pro (Dimensity 8400 Ultra, Mali-G720 MC7, 12 GB RAM), Android 15, Peanuts Native 0.1.9-1 test APK, PanVK faux123 v1.1.9 (Mesa 26.3.0-devel), FSR 1, game language pt-BR. Played from the title through the opening (embalming room, gurney prompt "USAR MACA" in PT-BR).
- Not tested: no Adreno phone; no iOS.

## Builds

- 1.0.8 (v524288): `main=0bf8861e…`, `subsdk0=29b829cc…`, `sdk=71b1a025…`. The base game's modules are older builds (`main` `1b68039d…`, `subsdk0` `75c83c09…`, `sdk` `2587a39a…`); only the merged 1.0.8 copy is packaged.
- The update does NOT carry the whole game: `data.unity3d` (651 MB) exists only in the base RomFS, so the `.nup` must be built with `--keep-base`.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `address_space 39` | [`game.tsv`](game.tsv) | the NPDM declares a 39-bit address space (main.npdm META +0xc = 0x37, type 3), so the alias region is the Switch's own 64 GB; `mem_reserve` / `mem_alias` stay at the defaults as the base layout (see [Memory](#memory)) |
| `app_pool 0xCD500000` | `game.tsv` | the 4 GB Switch application pool (3,285 MiB), the default every profile but Engage's reports |
| `sys_resource 0x200000` | `game.tsv` | the NPDM declares 2 MB of system resource |
| Node area cut 1 GB → 62 MB | `packer/sdk_patches.py`, the SDK-wide function-matched rules | SDK 17's AddressRegionManager takes about 1 GB of the alias region as its node area first; this `sdk` build (`71b1a025…`) has no `CUTS` row, so it relies on the SDK-wide rule matching its constructor — confirm at rewrite time from the rewriter's log; see [Memory](#memory) |
| `shader_groups /Resources/=engine /StreamingAssets/=assets /Data/=data` | `game.tsv` | engine built-ins (`Resources/unity_builtin_extra`) go to engine, the Addressables bundles in `StreamingAssets/aa` to assets, the rest of `Data/` to data |

## Memory

- The NPDM declares 2 MB of system resource, so `IsVirtualAddressMemoryEnabled` is true: `nninitStartup` hands application pool − used memory to StandardAllocator as virtual address memory, and `main` sets a heap (survey, `profile_guess`).
- **Fixed: the alias region was too small.** The first build used the 5 GB / 4.375 GB defaults and crashed deterministically on the phone (SIGSEGV addr=0x3fffe0, pc=main+0x3dd58c, same instruction and backtrace in two runs, at ~830 and ~1,800 frames, right after the alias region reached +4.27/4.38 GB). Raising `mem_alias` to 8.375 GB and `mem_reserve` to 9 GB (the South Park values) removed the crash: three runs on that layout (4,109 / 2,175 / 1,200+ frames) passed both crash points with no crash. The NPDM declares a 39-bit address space (main.npdm META +0xc = 0x37, type 3), so the profile now states `address_space 39` ([The Switch's alias region for a 39-bit address space](../../peanuts-docs/reference/memory.md#the-switchs-alias-region-for-a-39-bit-address-space)), the alias region is the Switch's own 64 GB, and the South Park values are dropped back to the defaults; no run on that layout yet.
- **Area-change hitches are the host's pool give-back, not the game.** On area change the game frees ~200 pools at once and the host returns them one by one waiting for the GPU, blocking the game thread for ~1.5 s (run log, frame 831: whole frame 1,663 ms, give-back 1,659 ms, 0 new pipelines, 0 texture uploads, ~0 file reads). Tracked in issue #1012; no app setting changes it.
- **Resolved: the SDK node area cut.** SDK 17's AddressRegionManager takes about 1 GB of the alias region as its node area first (the same node area as Ace Attorney's SDK 17.5.3 build, which has a `CUTS` row shrinking it to 62 MB). This game's `sdk` build (`71b1a025…`, the same build FANTASIAN Neo Dimension ships) has no row, so the SDK-wide function-matched rules in `sdk_patches.py` had to match its constructor — they did (5 cuts in `sdk.cuts.tsv`, see [Pack](#pack)), no `CUTS` row needed.
- Peak use during later areas remains open.

## Files and shaders

- Update 1.0.8's modules: `main` build `0bf8861e…`, `subsdk0` `29b829cc…`, `sdk` `71b1a025…`. The base game's modules are older builds (`main` `1b68039d…`, `subsdk0` `75c83c09…`, `sdk` `2587a39a…`); only the merged 1.0.8 copy is packaged.
- The RomFS has 72 files, 1.61 GB: `Data/` holds the player's serialized files (`globalgamemanagers`, `level0`–`level12`, `sharedassets*.assets`), `Data/Managed/` the IL2CPP metadata, `Data/StreamingAssets/aa/` the Addressables bundles (`catalog.json`), `Data/Resources/unity_builtin_extra` the engine built-ins. `data.unity3d` (651 MB) exists only in the base game's RomFS; the update's RomFS is a new set without it — the split reads base + update together.
- **The update does not carry the whole game.** Its RomFS lacks `data.unity3d` (and the base's `resources.resource` / `sharedassets*.resource` files), so the `.nup` must be built with `nximport_cli nup --keep-base`: without it the importer drops the base package and the game loses its main data file. The base + update `.nup` is 2,722,848,778 bytes.
- **Shaders: 36,923** (vertex 18,266, pixel 18,270, compute 327, geometry 60); sources data 36,348, engine 564, `main` 11; compute shader answers 327 rows; variation pairs 18,272. The split of the base + update RomFS from the `.nup` found no `[RED]` line and no unreadable file.

## Pack

- Pack built 28 Nov 2026 from the `.nup` (base + update 1.0.8, `--keep-base`): `dumps/TMA-work/010068201A48C000-work/android-pack`, 310.3 MiB. All **36,923 shaders translated and valid** (`cs 327/327, gs 60/60, ps 18,270/18,270, vs 18,266/18,266`); 40,206 modules valid for spirv-val `--target-env vulkan1.3`; no `[RED]` line. The 60 geometry shaders translated without a problem. Shader library `shaders/v-c1eff1d2d8c1/dmsh_vk.lib`, 222,538,197 bytes (751.3 MB of SPIR-V before compression).
- The SDK node-area cut applied by function match, no `CUTS` row needed: `AddressRegionManager node area 1 GB → 62 MB` matched at 0x139468 / 0x1394fc in sdk 71b1a025, and the `AllocateAddressRegion` alignment patch matched at 0x139654 / 0x13965c / 0x139660 (5 cuts in `sdk.cuts.tsv`).
- **RomFS layering is handled by the host, not the pack.** The pack's `romfs` line names only the update package (`...nup:update/524288/romfs`), but the host (`engine/peanuts/peanuts_nup.c`, `LAYERS = 2`) opens the base package as a second layer: a path the update lacks (such as `Data/data.unity3d`) is looked up in the base. That is why the `.nup` must keep the base package — without `--keep-base` the game would lose its main data file at runtime.
- `main` has 11 GLSLC compiler output magics (0x19866891): the Unity player's own shaders, beside the game's; `shader_split.py` takes those that are whole outputs.
- The game imports `nn::ro` (loads NRO modules at run time), but the RomFS has 0 `.nro` files and 0 `.nrr` files.

## Language

- PT-BR is in the update: the 1.0.8 `catalog.json` lists `TextAssets/Portuguese/` (72 entries) and `resources.assets` holds real Portuguese text (`VOLTAR`, `OPÇÕES`, `NOVO TURNO`). The base game is English + French only. Text only; the language follows the console language, and Peanuts already offers pt-BR in its per-game language selector. Confirmed in-game: the gurney prompt reads "USAR MACA" and the menus are in PT-BR (video + screenshots from the phone runs).

## Rendering and input

- Heavy scene: 294-482 draws, 15-19 render passes, GPU busy 120-140 ms/frame with FSR off, 21-40 ms/frame with FSR 1 on. Light scenes run at 60 fps. First-person, slow-paced; Xbox controller not tested (touch + on-screen controls used on the phone runs).

## Open

- Play into later areas and measure the memory peak there.
- A run on an Adreno phone (the Mali run counts for no tier).
- The area-change hitches need the host fix in issue #1012.
