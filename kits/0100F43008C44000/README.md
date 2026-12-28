# Pokémon Legends: Z-A (`0100F43008C44000`)
<!-- games table row: sdk=19.3.11 | engine=Game Freak's Trinity engine | graphics=NVN · [AYN Thor](#peanuts-native-on-android) | comment=PEANUTS -->

## Status

Ladders, landings and rolls work at every fps cap from 20 to 120 on the Retroid Pocket 6. The default is 30 fps.

## Builds

Update 2.0.2 (v393216) over the base game, SDK 19.3.11 (NVN 55). Game Freak's Trinity engine with Havok 2022.2 on NVN. Modules `main` and `sdk`. Started from the provisional profile the NSP script wrote from its survey (`games/profile_guess.py`). Playable on the iPhone at 30 fps with a memory footprint of about 2 GB; on the Mac brought up through the language select, character creation, the opening and the first minutes of play in Lumiose City at a steady 30 fps.

## What it needs

| Setting | Where | Why |
|---|---|---|
| Allocator address space 12 GB → 3.94 GB | the host's StandardAllocator cap (`hle_svc.c`), every build | `StandardAllocator::Initialize(nullptr, 0x300000000)` does not fit a phone; see [Memory](#memory) |
| Node area cut 1 GB → 62 MB | `packer/sdk_patches.py` SDK-wide rules, `sdk` build `df7a3960…` (`sdk+0x1423fc` / `+0x142468`) | the alias region must hold the node area and the allocator's region |
| 5 GB guest layout: `mem_reserve 0x140000000`, `mem_alias 0x110000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | [`game.tsv`](game.tsv) | the 4.25 GB alias region holds 62 MB + 4 GB (SDK 19 puts the region 4 MB aligned right after the node area); the 5 GB block Tears of the Kingdom runs in |
| `mem_map_limit` (on for every game) | host default | the SDK keeps the pages of `nninitStartup`'s probe mapped until a map fails; the pool is enforced as on Horizon, so it gives them back |
| Integer output rows `b767103838f729ca`, `c509e77bef5b4249` | [`shader_facts_manual.tsv`](shader_facts_manual.tsv) | no PC version, so the translator declares every output float; these two pixel shaders (variations 0 and 3 of one BNSH in the `imgui.trsha` pack, the `env_ikkaku` system shaders) write an integer ID (255, or one taken from the game's uniforms) to output 1, an `R8_UI` target; Metal refused them on the character creation screen |
| `pad_layout simple` | `game.tsv` | the 2D gamepad layout |
| `depth_mode zero` | `game.tsv` | the game sets near = 0 with `nvnDeviceSetDepthMode`; see [Pipeline bases made before the game runs](#pipeline-bases-made-before-the-game-runs) |

`render_cond` (the default for every game) changes nothing in this game.

## Memory

- With virtual address memory (a 16 MB system resource), `nninitStartup` (`main+0x1b2e650`) initializes its StandardAllocator over 12 GB of address space, `StandardAllocator::Initialize(nullptr, 0x300000000)` (`main+0x1b3e3ec`), as the Switch's 64 GB alias region allows.
- **Resolved: `StandardAllocator::Initialize` aborted in `nninitStartup`** (`main+0x1b2e690`). The alias region had to hold the SDK's 1 GB node area and that region, 13 GB, more than a phone gives a process (one 6 GB reservation). Two cuts made it fit the 5 GB block: 4 GB of address space for the allocator (a cut on `main`, since replaced by the host's cap: below) (the pool, 3.2 GB, bounds what it maps; its largest block is `nninitStartup`'s own probe of pool − used, 3.15 GB, allocated and freed at once) and Engage's node area cut. SDK 19's AddressRegionManager puts the region right after the node area (+0x3fe2c000 before the cut), not 1 GB aligned as Engage's SDK did, so a 4.25 GB alias region holds both. `QueryMemoryInfo` reporting more than 4 GB would take the game's big-memory path (heaps of allocatable − 4.27 GB instead of − 2.76 GB).
- **Current: the host's StandardAllocator cap, for every build; the `main` cut and its matched rule are gone** (the profile has no `patches.py`; [StandardAllocators over 12 to 62 GB of address space](../../peanuts-docs/reference/memory.md#standardallocators-over-12-to-62-gb-of-address-space)). The gate at `StandardAllocator::Initialize` gives the 12 GB request 3.94 GB, what the 4.25 GB alias region has room for. It had already lowered the cut's 4 GB to 3.94 GB since it came in. Without the gate the uncut `main` aborts at `sdk+0x134214`, as before the cut. Checked on 2.0.2 with the route into Lumiose City and a walk there (380 s, frame 11,100), headless from a fresh save with the same keys, against the same build with the cut: the same frames reached, `[RED]` kinds and alias region use, screenshots of the same scenes (only animation and fade timing differ). The base game 1.0.0 ships the same `sdk` (`df7a3960…`) and makes the same call, so the cap covers it too. The NSP script's region check on v0 packed alone (a derived profile, 2026-10-28): 12 GB through `StandardAllocator::Initialize`, returning to `main+0x19e8760`, 1.55 GB mapped in its first 15 s in `nnMain`, which the host gives 3.94 GB on the iPhone layout; no abort. It has not been played since the matched rule went.
- **Resolved: the base game 1.0.0 (v0) aborted in `nninitStartup`** (GitHub issue #266; `nn::diag` abort at `sdk+0x134214`, called from `main+0x19e8760`, the v0 place of `main+0x1b2e690`). The NSP script packs a folder holding only the base game from a derived profile, and the allocator cut was registered for 2.0.2's `main` only. v0's `main` (`7222e13e…`) makes the same call at `main+0x19f84b4` in a function (`main+0x19f8480`) that `nso_fnmap.py` matches exactly to 2.0.2's `main+0x1b3e3b0`, with the same `nso_match.py` fingerprint; its `sdk` is 2.0.2's (`df7a3960…`), so the node area cut and the 5 GB layout apply to it unchanged. The cut was then also in `MATCH_CUTS` ([Function-matched cuts](../../peanuts-docs/reference/rewriter.md#function-matched-cuts-for-unregistered-builds)); the host's cap now does it for every build (above). Measured on the Mac (M4 Pro, v0's own RomFS, the 2.0.2 shader libraries, headless, no input): without the cut the abort; with it `nnMain`, the startup map refused once at a full pool as on 2.0.2, then 90 s to frame 2418 at 30 fps, with no crash and no shader key missing from the map. The reporter's v0 run reached Lumiose City at 30 fps on an M1. v0 is not a `build` row: the shader tables are 2.0.2's, so v0 is packed from a derived profile with its own shaders either way. **Open:** v0 has not been played with input on this Mac, packed through the NSP script, or tested on an iPhone.
- **Resolved: the alias region's mapped total ran past the application pool in the first minute.** `nninitStartup` allocates and frees everything allocatable (pool − used, 3.15 GB, mapped at the top of the region) and the SDK keeps the freed pages mapped; later allocations map new pages at the bottom until a map fails, and only then does it unmap the cached block and retry. The host never refused a map, so the block stayed mapped beside the 0.4 GB the game used. **Current:** with `mem_map_limit` (`hle_svc.c`) a map past the pool fails with ResultLimitReached, and the used memory `GetInfo` reports counts the mapped pages, as on Horizon (without that, the startup probe itself, sized as total − used, was refused). Measured: one refused 4 MB map, the 3.15 GB unmap, the same map again.
- **Current:** a memory pool created while the game maps and unmaps its 4 GB region was sometimes refused once by `newBufferWithBytesNoCopy`, then accepted. `mtl_pool_add` retries up to 12 times with a short back-off and prints `[RED] memory pool … created at retry N` (one of the red lines on the Mac route); on a final failure it logs the VM regions around the pool.

## Services

The import list against the hooks (the survey's `nso_syms.py` table, then `main`'s undefined `nn::` symbols that no `HLE_FORCE` names) left 86 candidates; most only fill the game's own structures (error and web argument builders, `prepo` report buffers, `swkbd` configuration, the audio resampler, `nn::async`). Those that reach a service were hooked before they were met where the answer is clear: `time::ToPosixTime` with an explicit rule (the host's zone, as for `ToCalendarTime`), `album::SaveCurrentScreenshot` (no album: fails), `err::ShowApplicationError` (logged) and the `ShowShopAddOnContentList(UserHandle)` overload. Then one boot each ([Listing a game's unhooked imports before they are met](../../peanuts-docs/reference/services.md#listing-a-games-unhooked-imports-before-they-are-met)):

- **Resolved: abort in `sm::Initialize` under `crypto::GenerateCryptographicallyRandomBytes`** (the first call in `nnMain`, `main+0x1734b4`): the bytes come from the csrng service; the host fills them from its entropy source, the same stream as `getentropy` (`hle_os.c`).
- **Resolved: a null read in `audio::GetAudioOutBufferCount` on Wwise's sink wakeup thread** (`sdk+0x1e7ed0`, from `main+0x30faae8`): after every release event Wwise asks how many buffers are still queued and marks the sink starved at 0; the SDK's version read the audout session the host never made. It answers from the host queue: appended and not yet played to the end (`hle_audio.c`).
- **Resolved: NVN state read back through getters** (red `NVN unimplemented function called` lines for `nvnColorStateGetBlendEnable`, `nvnBlendStateGetBlendFunc`, `nvnPolygonStateGetCullFace`, `nvnDepthStencilStateGetDepthTestEnable`, `nvnBufferBuilderGetSize`, `nvnTextureBuilderGetWidth`, …). Trinity builds its pipeline states from state objects it reads back; the red-reporting stub returned whatever was in x0, the object's address, so a blend enable or depth test read as on and a texture builder's width as an address. The getters read the packed state objects (`hle_nvn.c`); the multisample setters the host lacked are recorded in fields `ms_st` already had.
- **Resolved: `nvnCommandBufferFenceSync` unimplemented, every `SyncWait` timed out at once.** The game fences once per frame from a command buffer and waits on it; a record (`OP_FENCE_SYNC`) now fences the sync at replay.
- `WaitForAddress` type 3 (Horizon 18's 64-bit "wait if equal") was added for SDK 19 (`hle_thread.c`); this game does not call it.

## Files and shaders

- Almost everything is in one archive, `arc/data.trpfs` (4.4 GB, 13,181 packs, 238,546 files, 17.7 GB unpacked; the profile's `romfs_marker`), indexed by `arc/data.trpfd`; both are FlatBuffers. The descriptor's root table holds the file hashes (u64, sorted), the pack names (`arc/<the first file's path without its slashes>.trpak`), one info table per file (its pack index) and one per pack (size, file count). The file system starts with `ONEPACK\0` and the u64 offset of its own root table: the pack name hashes and the pack offsets. The name hash is not a plain FNV-1a 64 of the descriptor's name, so a pack is named through its first file's hash. A pack is a table of file hashes and file tables `{1 compression i8, 2 level u8, 3 length u64, 4 data}`; compression 3 is Oodle (every file but 15,528 small stored ones), and every Oodle stream is Mermaid (header `8C 0A`, `CC 0A` for an uncompressed chunk) ([01, Compressed RomFS content](../../peanuts-docs/agents/01-extract.md#compressed-romfs-content)).
- Oodle is linked into `main` and there is no Mermaid decoder with a licence fit for this repository, so the shader split runs the game's own `OodleLZ_Decompress` in the Mac host's tool mode (`engine/host/hle_oodle.c`, `DM_OODLE_SERVE=1`). The host finds it in `main` by the one function that references its name string and calls it as the game does (`main+0x1a9b7bc` on 2.0.2: fuzz safe, no CRC check, thread phase 3). The split's full scan (every file decoded) takes 5 minutes with 12 workers on a 12-core Apple M6.
- Shaders: 28,603 BNSH (11,633 vertex, 16,845 pixel, 125 compute) and 26,051 variation pairs (`shader_split.py` `trpfs_jobs` / `trinity_shaders`): the material shaders in `system_resource/gfx2/shader/NX64/env_ikkaku` (`material/standard.bnsh`, `material/transparent.bnsh`, `system/light.bnsh`, and the `special/imgui.trsha` pack with the engine's system shaders), particle effects (`.ptcl` / `.trtml` in `ik_effectdata`, 19,842 of the shaders), UI layouts (`__ArchiveShader.bnsh` in the `.truiv` packs of `uidata`) and the 40 BNSH in `main`. The layout archives' control sections are 104 KB long, and their stage descriptors run 456 bytes past the control's own length (control +0x20), with bytes that differ between copies of one shader; `same_shader` compares copies only up to the control's own length.

## Rendering

Each item was found from a red line or a pass dump on the way through the language screen, character creation and the first minutes in Lumiose City. The general host changes are listed under [Found on this game](#found-on-this-game).

- **Resolved: characters collapsed into a spike (transform feedback skinning).** The character preview drew one thin spike. Trinity skins on the GPU with transform feedback: a vertex-only program (28 such shaders, e.g. `681cc42e48c0bbc0` in the `special/imgui.trsha` pack; skin indices in attribute 12, weights in 13) runs under `SetRasterizerDiscard` between `BeginTransformFeedback` / `EndTransformFeedback` and writes positions (location 0 xyz, 12 bytes a vertex) and packed normal and tangent bits (locations 1 and 2, x only, 4 bytes) into three feedback buffers; the character draws then read those buffers as vertex streams 0–2 (`RGB32F`, `RGB10A2SN`, `RGB10A2SN`). The host ignored all of it, so the streams kept whatever was there. The pass dump gave it away: a pass of 19 draws with a vertex shader and no fragment shader (`fs=-`) before the character pass. Every buffer in this game holds one output from x on (strides 12/4/4, 12/12/12, 12/4, 12).
- **Resolved: a crash in the driver's compute encoder end, two minutes into a new game** (`SIGSEGV` in `-[AGXG18GFamilyComputeContext_mtlnext performEndEncoding]`, from `rp_begin_ex_` or in its `dealloc` on the encoding thread, about frame 3390 on the Mac, with the encoding thread on and off). Metal validation (`MTL_DEBUG_LAYER=1 MTL_DEBUG_LAYER_ERROR_MODE=nslog`) named it: "Command buffer already has an open command encoder". The transform feedback draw (`tf_draw`) opened its encoder while the copy encoder (`g_blit`) was open; it now ends it first (GitHub issue #101).
- **Resolved: a layered pass whose pipeline could not be built.** Two full-screen vertex shaders (`57246f9a04af8529`, `b29f08619f379a83`: one triangle per instance, layer = instance + offset, 20 pixel shaders read the layer) write `render_target_array_index`, and the translator writes a point size in every vertex shader: no input primitive class fits both.
- **Resolved: `fragmentFunction main0 cannot be used to build a pipeline state`** (a Metal validation assertion) on one imgui pixel shader that reads a texel buffer: SPIRV-Cross declares the optional function constant `spvLinearTextureAlignmentOverride` there.
- **Integer fragment outputs:** the two `shader_facts_manual.tsv` rows above. A scan for outputs built from integer operations was not trusted: the translated code keeps float bits in integer variables (register reuse), so it cannot tell an integer output from raw float bits stored into a float target.
- **Current: a 2D texture in a cube slot** (a placeholder for an environment map; one of the red lines on the Mac route) has no cube view: the zero cube is bound instead (`tex_fit`).
- **Resolved: a black world once the opening reached Lumiose.** The game builds its 32×32×32 colour grading LUT with `b29f08619f379a83`, one instance per depth plane, each writing its plane through `render_target_array_index`, and tone-maps the frame through that LUT. Without a layered render pass every plane went to plane 0 and the rest stayed black.
- **Resolved: striped lighting.** Every lit surface had black and white bands that followed depth. The deferred lighting pixel shader (`ead6e2a32540b19a`, 31 bindings) first reads the depth-stencil buffer through a view whose `nvnTextureViewSetDepthStencilMode` is `STENCIL`, tests stencil bit 6 and discards; the host ignored the mode and bound depth, so the test read bit 6 of the depth value's float bits. Inputs ruled out on the way: the G-buffer albedo, the normals (12-bit pairs packed into 3 bytes, noisy by design), the screen-space shadow mask, the scaled depth copies and conditional rendering.
- **Resolved: characters' legs folded back from the hips once they walked.** From the first step on, the player's legs stuck straight out behind her at hip height, and the rival's forward in a later cutscene; standing still looked right. The bone palette the game computes on the CPU was already bent. The cause was six occlusion queries a frame, one 36-vertex box each (`a793f436dcabd350`, base instance 61, 62, …), drawn against mip level 2 of the depth pyramid: every query came back with 0 samples, and the game took its characters for hidden and posed their legs that way. Forcing every result to visible fixed the legs, and depth testing with ALWAYS did not. The box shader picks its transform with (instance index − base instance) + `c0[0x644]`, where the NVN driver keeps the base instance; the host left `0x644` at 0, so every box was box 0. 793 of the game's vertex shaders read that word. How it was found: the raycasts were logged with scratch observation gates (all correct), then `DM_HLECOUNT` showed nothing walking-specific, then the counter reports.
- **Resolved: a min-reduction sampler averaged.** The game builds that depth pyramid with `SamplerBuilderSetReductionFilter 1` (`151607c7a92386cc` samples the level above at an explicit LOD), which the host used to average.
- **Resolved: image atomics past their buffer.** From about frame 5300 of the route (the scene after the story opening's first cutscene), the fragment shader `2bd5037003980716` does an atomic max into a 480x270 r32ui 2D array; sent to the 64 KB dummy buffer, the atomics ran about 1.4 MB past it. They wrote into zero-copy pools over the game's heap (pointers in the game's objects and the host's program objects got their upper 4 bytes replaced, and the game or the replay crashed) and into unmapped addresses (`kIOGPUCommandBufferCallbackErrorPageFault`, after which macOS ignores the process's command buffers and the picture freezes). An iPhone 17 freezing that way was reported in GitHub issue #101. Under `MTL_SHADER_VALIDATION=1` the scene played. Three runs of the whole route then reached frame 12,300 with no GPU error.
- **Resolved: invalid coordinates could exceed even an image-sized scratch buffer.** [PR #178](https://github.com/seedds/nxnative/pull/178) reports 1,836 invalid stores into a 3 MiB buffer on Z-A 1.0.0 on M1 Max, including offsets around 16 GiB. Its development build reduced those reports to zero, and the tester reported no freeze without shader validation. The shared [bounds fix](../../peanuts-docs/reference/shaders.md#bounds-of-image-atomics) is applied here; that development result does not establish gameplay or device validation of this revision or of update 2.0.2. The earlier scratch-size fix above addresses a separate insufficient-capacity case. Both scratch cases are gone since the atomics are native (next entry).
- **Current: the atomic max runs on texture 302 itself** (native texture atomics, [Image atomics](../../peanuts-docs/reference/shaders.md#image-atomics)), so its results reach the passes that read the image; before, they went to a scratch buffer that nothing read. Chain `0ce4b5e8aefb` builds all 28,603 shaders. Update 2.0.2 from a fresh save on the docs' route, headless on the Mac under Metal API validation (2026-10-27): `image atomics on image slot 1, texture ID 302 (target 4, block-linear, 2211840 bytes)`, then on to frame 12,000 with no validation error, GPU fault or new red line. The picture of that scene was not compared, and the iPhone freeze of GitHub issue #149 is not re-checked.
- **Current validation (2026-10-25):** with the bounds fix and strict descriptor-format/bindless-handle checks, chain `467efdfd0b62` rebuilt all 28,603 shaders for Mac and iPhone with zero failures and no undecoded bindings. After rebuilding the host, update 2.0.2 ran for 240.1 seconds / 6,987 frames around the station from an isolated copy of the save, with movement and camera changes, shader validation disabled, and no observed freeze, GPU page fault, missing shader or atomic-binding rejection. The log confirmed the new chain and the 480x270, three-layer image using 3 MiB scratch. This is a Mac smoke test, not confirmation of the reported iPhone/version cases or the station-to-world transition. Artifacts are in the NSP folder's `0100F43008C44000-work/pr178/` (shader libraries and `gameplay/`).

## Pipeline bases made before the game runs

- **Resolved: the Mac app's bundled pipeline archive was built for the wrong depth mode** (GitHub issue #614, MacBook Air M4, Mac app at `38b8907`). The game calls `nvnDeviceSetDepthMode` with near = 0 (`[nvn] depth mode near=0` in the Mac report and in both iPhone logs of issues #149 and #292), and the profile had no `depth_mode`, so the NSP script's prebuild made the bundled archive's 1.2 GB of bases for near = −w (`main0` vertex entries). The host follows the game's mode and found none of them: `pipeline archive bundled with the app: made for … depth near=-w … this run needs … depth near=0 … the device builds the bases it does not hold`. Every base then compiled on the Mac while playing (`archive lookups … found none 6`, `bases compiled 3 / 258.6 ms` up to frame 1200), one cause of the hitches on new moves and effects that the report describes. **Current:** `depth_mode zero`, as Legends: Arceus, Scarlet and Violet set; it changes only the bases made offline (the shader input digest and the libraries are unchanged), so an app or IPA packed again gets an archive the game uses. **Open:** not yet re-measured with a repacked app; shader library loads (`shader libraries 12` in the report's 105 ms frame) are not covered by the archive. The report's other symptom, frame intervals alternating 33 / 50 ms in fullscreen with the GPU at 23–25 ms a frame (`old frames dropped by merging 157` per 300 ticks, gone while macOS screen capture runs), is not explained by this; see [Frame latency 2 for the display link in fullscreen](../../peanuts-docs/reference/frame-rate.md#frame-latency-2-for-the-display-link-in-fullscreen).

## Mac routes

- A fresh save reaches play in Lumiose City with `DM_KBD=Taylor DM_KEYS="f450:A,f1200:LRight~1,f1600:A,f1900:Down,f2000:Down,f2100:A,f2400:A*80/90"`.
- A save made there continues with `DM_KEYS="f300:A*3/150"` (play from about frame 600), and `LUp~12` then walks along the platform.
- A 5-minute walk: GPU about 6 ms a frame, no crash.

## Peanuts Native on Android

<!-- PEANUTS begin -->
The x86-64 Linux builder can pack update 2.0.2 with Mega Dimension (add-on 2). The Oodle worker decoded the Trinity packs and reproduced all 28,603 profile shader keys. The resulting Vulkan library passed SPIR-V validation for all 41,920 modules.

The targeted split reads packs of the resource types recorded in the shader map. Some packs pair shaders whose first appearance was in another pack. Selecting only first appearances missed these pairs. On 2.0.2 the targeted scan read 2,472 of 13,181 packs and reproduced the full scan’s tables, including all 26,051 variation pairs, and all shader package hashes. With eight workers the full split took 19.7 seconds and the targeted split took 13.2 seconds. Fresh builds from the same NUP took 540.2 seconds with the full split and 528.9 seconds through the normal targeted PC route. An incremental rebuild took 1.85 seconds. Both fresh builds produced the same per-file hashes for the runtime pack, including the Vulkan library. Only the two rewriter progress logs differed.

### Frame rate cap

On main build `b1f12fd919eae86ab8a978317677e64b` the frame controller (`main+0x1b29660`) hands eleven clock channels a
period from a table of five. The action clock (`main+0x13b0c8`) then reads channel 0's duration and rounds it up to a
class, 60, 30, 20, 15 or 12 fps, which it keeps in `main+0x3f27fa0` and `main+0x3eef758`. Action states add 1 or 2 ticks
an update by that class. Movement and UI timelines scale by a table of the five rates. A few lengths are 15 or 30 frames.

These agree with the clock only at 16.7 and 33.3 ms. At a 40 cap each 25 ms update counted as 33.3 ms, so 32 ticks,
about the length of the state at `main+0x5556a4` (by its phases and offsets a climb), took 400 ms instead of 533, and
356 ms at 45. Alternating one and two ticks fixes the lengths, but the event at `main+0xdb2b74` compares its counter
with 0x56 exactly and is stepped over in half of the starting phases. All of this follows from the class, so the plan of
kit 1.1.5 ([#1247](https://github.com/igawa6/peanuts-native/pull/1247)), which gave the clock channels the right period,
still ran these parts at the wrong speed.

While the cap is held the plan keeps one steady period, the cap's, in all five entries of a private copy of the table (below
the cap see [the next part](#below-the-cap)). The action clock now stores
the ticks really owed, with the remainder carried, and the real rate. The counters, rate tables, frame lengths and three
timeline players read those, and the two exact comparisons fire on the update that reaches or passes them. The animation
step at `main+0x1015374` divides by the 30 fps period its data is authored at, so it reads the stock table. At 60 and 30
the values are the game's own, apart from the landing check and, at 60, the fixed steps below. Game owned runs the
original controller.

A landing (`main+0xdb2dfc`) is played again, once, if the animation still reports the falling pose `ed_jumpdown_loop` 6
ticks after touchdown (`main+0xdb2e90`). On the Retroid Pocket 6 landings repeated when those 6 ticks took less than 100
ms, which fits a pose that blends out over about 100 ms. Ticks are whole numbers, so at a 45 cap the count can reach 6
after 88.9 ms, in a third of the starting phases. The plan checks at 7, so more than 6 real ticks have always passed. At
30 and 60 fps the check runs one update later than in the game.

Some code never looks at the frame rate at all and takes one fixed step per update, sized for 30 fps, so it ran twice as
fast at 60 and 1.5 times as fast at 45. The plan gives these the real step; at 30 they are unchanged:

| Where | What | Step per update |
|---|---|---|
| `main+0xc2b1fc`, `main+0x6726f8` | two camera shake updates (a third, `main+0x55c120`, already used real time) | 1/30 s |
| `main+0x21a688`, `main+0x21a91c` | a timer in Pokémon movement, one second on and one off; its end test allowed for a 1/30 s step only | 1/30 s |
| `main+0x26c1b54` | the correction of a thrown object's start velocity for its first step | 1/30 s |
| `main+0x64da6c`, `main+0x64db00` | a gauge in the UI | 1/30 s |
| `main+0xa75708`, `main+0x2d273f4`, `main+0x2d274bc` | numbers that count up or down; they still end on the exact value | 1 frame |
| `main+0x2d38794`, `main+0x2d38b1c` | a wait for a UI animation | 1 frame |
| `main+0xaf868c`, `main+0x2d6ab64` | a wait of 10 updates in four menus | 1 update |
| `main+0x25e998` | how long an object must stand still to count as stopped (2 or 4 updates, by the class) | 1 update |

The last two of the table never wait for fewer updates than in the game, so below 30 fps they last longer than 1/3 and 1/15 of a second.

In the 60 fps class an AI move also starts 5 or 6 updates later than in the 30 fps class (`main+0x8b5154`). That delay
is now scaled to the cap, about 83 or 100 ms as at 60.

About a dozen yes/no branches still read the class, through `main+0x9d3d94`, `main+0x9d3da8` and `main+0x1e75be4` or
directly (`main+0x308928`, `main+0x8b4ef8`, `main+0x5557c8`). Between 30 and 60 fps they now take the game's 60 fps
side, where kit 1.1.5 took the 30 fps side. Apart from the AI delay, none was found that counts updates. `main+0x5557c8`
picks the end count of the state at `main+0x5556a4`: 32 or 38 ticks at 30 fps and 34 or 40 at 60, so between them it now
runs 2 ticks (33 ms) longer than at 30. Five adjust a time by about a frame (`main+0xde15e4`, `+0xde1b5c`, `+0xde20a4`,
`+0x1dfab34`, `+0x1dfac04`).

The search covered every reader of the class, every use of a 30 or 60 fps constant and every field that is stepped by a
constant once per update, found by static analysis, so code reached in an unusual way can still be missing. The physics
steps already use the real duration. The game's Lua scripts add up real seconds in their timed waits, and both calls that
ask for the class (`main+0x2953320`) ignore the answer. One event, the lab warp, waits 15 updates behind a fade to black;
that is in the game's data and stays.

#### Below the cap

Kit 1.1.6 gave the game the cap's period on every update, also when the device was slower than the cap. The game then ran in
slow motion: 45 fps under a cap of 60 was 75 % of its speed, 60 fps under a cap of 120 half of it. The controller
(`main+0x1b296d8`) now reads the counter (`cntvct_el0`) on every update and follows the real time:

- It smooths the real time between updates over about 16 of them, and keeps the real time the game has not been given yet.
- While that is under 1/16 s the cap counts as held, and every step is exactly the cap's period, as before. Late frames are
  made up for by the ones after them, and one short hitch changes nothing.
- Past that the step is the smoothed time and a 64th of what is owed beyond one step and 1/64 s. It moves an eighth of the way
  there on each update, so uneven frames don't make uneven steps. A step longer than what is owed is cut by a quarter of the
  difference, so the game doesn't run on too fast when the frames get faster.
- The cap counts as held again when the smoothed time is within 1/128 of it and less than 1/32 s is owed.
- A gap of more than 1/8 s, such as a load, is left out.
- A step is never shorter than the cap's period and, at caps above 30, never longer than 32.9 ms, so the class stays the 60 fps
  one. Under about 30 fps the game slows down, less than before. At caps of 30 and less nothing changes.

| Cap | Real rate | Game speed, 1.1.6 | Game speed, 1.1.7 |
|---:|---:|---:|---:|
| 60 | 55 fps | 91.7 % | 100 % |
| 60 | 45 fps | 75.0 % | 100 % |
| 120 | 76 fps | 63.3 % | 100 % |
| 120 | 60 fps | 50.0 % | 100 % |
| 60 | 28 fps | 46.7 % | 92.1 % |
| 30 | 27 fps | 90.0 % | 90.0 % |

The two functions that pick the rendering resolution by the GPU's time (`main+0x113054`, `main+0x113408`) keep reading the cap's
period. With the longer one they would accept a slower GPU and stop lowering the resolution.

#### Caps above 60

At 60 and below, these are the game's own:

- The end of a ladder's rung and of the climb over the edge (`main+0x5556a4`) is checked before the update's own ticks are added. At
  caps above 60 the first update is shorter than a tick, so with steps that vary a rung could end a few milliseconds before its 200
  ms animation. The checks at `main+0x555810` and `main+0x555a14` ask for one more tick there.
- Seven counts of updates now go up on at most sixty updates a second: `main+0x126358`, `+0x389658`, `+0x95f76c`, `+0x960c44`, `+0xab0e48`,
  `+0x1002490` and `+0x1cdbd60`. The last one stops the game itself (`abort`) after 600.
- Two turns took a fixed part on every update, a tenth of the angle left (`main+0x1e1da80`) and 3 degrees (`main+0x1d8dc3c`). They
  now take the part that belongs to the step.

The controller and period table hooks build on the timing variants of [FPSLocker Warehouse](https://github.com/masagrator/FPSLocker-Warehouse/blob/main/OTHER_WAYS.md)
and [Fl4sh's timing mods](https://github.com/Fl4sh9174/Switch-Emulator-Ultrawide-FPS-Mods), checked against the executable.

Checked by running the stock and patched instructions of the patched sites in a CPU emulator. At 30 and 60 fps they
agree, apart from the landing check, one constant (0.016666 against 1/60) and, at 60, the fixed steps above. Those were
run at 12 caps from 20 to 144 fps: real time at each from 30 up, and no change at 30. From 36 to 144 fps 32 ticks take
520 to 556 ms, both events fire once from every starting phase tried, and 20 seconds count 1,199 or 1,200 ticks.

For kit 1.1.7 the same was done with the counter stepped by the emulator: with the cap held, 53 caps from 15 to 120 fps gave the
same steps, ticks and rates as kit 1.1.6 on every update; the table above is measured this way with even frames. With uneven
frames around one rate, from 45 fps up, the speed stayed within 0.7 % of real time and a step changed by at most 7.2 % from one
update to the next. With a hitch of 110 ms every 2 seconds it was 98 % and 7.7 %. Rates that swing between the cap and half of it
within a second or less were the hardest: 91 to 98 %, and up to 11.5 %. When the frames come back to the cap after one second at
10 fps, the game catches up by 0.13 seconds at a cap of 60 and 0.17 at 120, and a step changes by up to 16 %.
No rung or climb over the edge ended early.

## Tested on

### Retroid Pocket 6, Adreno 740, Android 17, Turnip Peanuts P1-Fix

Before this change the player reached the last rung at a 45 fps cap and fell back down. At 40 a second soft landing
played about 0.25 to 0.5 seconds after touchdown, even on a drop without a climb. An earlier version of the plan, with whole
ticks while climbing and alternating steps at 40, fixed both but left rolls unreliable at 40.

With this plan ladders and rolls worked and drops landed once at every cap, in one run of 8.5 minutes: 45 (2 minutes),
40 (35 seconds), 30 (2 minutes), 20 (75 seconds), then 60 and up to 120 (2 minutes together, at 55 to 63 rendered fps).
Frame generation was off and the player's visual mods were on. The log selects all 402 plan words and has no `[RED]` line.

Kit 1.1.7 was played with a cap of 120 while the device rendered 78 to 91 fps, and the game ran at its normal speed. Earlier kits
ran in slow motion whenever the cap was not reached. The log selects all 482 plan words and has no `[RED]` line. The runs above are
of earlier kits.

The AYN Thor timings below predate this work.

### AYN Thor, Peanuts Native 0.1.6

Turnip v26.2.0 R5 on the Adreno 740 (Vulkan 1.4.352) rendered character creation, the opening and Lumiose Station. The player walked along the train, approached an NPC with the Talk prompt and continued the station autosave after relaunch. The game reported downloadable content ready at the title screen and mounted Mega Dimension at add-on index 2. The DLC story was outside this route. Stereo audio opened and a 2,000-callback station sample recorded zero underruns. The Thor's Qualcomm system driver (`0x802a4035`) aborted in the opening, so the Android profile recommends Turnip on that GPU and driver.

The Performance panel applied all seven caps live during the same stationary station scene. Frame generation was off. The table uses 90 consecutive renderer intervals per row. The panel reported 59.85–60.00 Hz. The final return to 30 measured 29.9 FPS.

| Requested FPS | Rendered FPS | Median frame (ms) | 95th percentile (ms) |
|---:|---:|---:|---:|
| 20 | 19.9 | 50.1 | 50.6 |
| 30 | 29.9 | 33.4 | 35.0 |
| 40 | 40.0 | 25.0 | 25.1 |
| 45 | 41.7 | 23.8 | 25.3 |
| 60 | 41.8 | 23.8 | 25.2 |
| 90 | 42.5 | 23.4 | 25.0 |
| 120 | 42.1 | 23.6 | 24.9 |

Two wall-clock seconds of forward input from the same station autosave brought the player to the same pair of platform NPCs at the 20 and 120 settings. Game owned was separately selected and relaunched. The 30 FPS default was restored.

A cold launch processed all 221 seed records in 7.0 seconds before guest entry. Turnip created all 221 pipelines. The preparation screen, title and controllable station all rendered. Entering the station still created one transform-feedback pipeline on the frame path (34.5 ms). Relaunching read 4,204,637 bytes of driver cache, skipped the blocking preparation screen and finished background prewarm in under 0.1 seconds.

One shared 40-profile dev APK was used for all device runs. Its per-title test environment supplied the corrected first-frame timing value and the captured seed. The release asset merge reproduced the seed byte for byte, and the generated release catalog contained the corrected value and driver recommendation.
<!-- PEANUTS end -->

## Frame order

The end-of-frame function (`main+0x1813990`) waits for the previous frame's fence, then submits the frame it just recorded
and presents it. A finished frame is held back until the end of the previous one is seen, and that is sometimes seen late.
[`patches.tsv`](profile/patches.tsv) changes the order to submit, present, acquire, wait, fence. The game still starts the next
frame only after the wait, so its two frame contexts are reused no earlier than before.

Measured on a Retroid Pocket 6 (Turnip, Mesa 27.0.0-devel `2648b2059f`), standing still at one spot, 12 s windows of the two
orders by turns in one run (the old order made in the app by waiting for the previous frame before the present):

| Cap | Order | Average | 95th percentile | 99th percentile | Frame to frame |
|---|---|---:|---:|---:|---:|
| 120 | old (3 windows) | 77.2 fps | 20.7 ms | 22.0 ms | 6.6 ms |
| 120 | new (4 windows) | 78.1 fps | 15.4 ms | 17.3 ms | 1.7 ms |
| 60 | old (3 windows) | 60.3 fps | 23.8 ms | 26.2 ms | 4.8 ms |
| 60 | new (4 windows) | 60.4 fps | 17.6 ms | 18.6 ms | 0.8 ms |

The refreshes each frame stayed on screen were the same with both orders at that spot.

The game's present function (`main+0x18a46a0`) also frees command memory retired two presents earlier, which now happens before
the wait for the previous frame. The app has replayed that frame by then, because a present waits until the one before it has
left the replay thread (`DM_VK_WORKER_FRAMES=1`, the default). With 2 or more the replay could read freed command memory: do not
raise it for this game.

## Build performance

- **Resolved: a chain-only update rebuilt the offline pipeline archive.** The mechanism: [archive reuse across chains](../../peanuts-docs/reference/shaders.md#offline-pipeline-archive-rebuilt-after-a-chain-only-update).
- **Measured, 2026-10-31, one run each:** Apple M2 Max, macOS 26.6, Xcode 27.0, Mac app build with `--allow-other-metal`. A temporary comment in a chain tool changed the chain version and no shader output, so both runs compiled from the same 26,029 bases and library bytes. A chain change that alters a library in the archive still rebuilds it.

| Archive stage after the chain update | Time |
|---|---:|
| Old key: `metal-tt` ran again | 462.78 s (7m43s) |
| Content key: archive reused | 10.10 s |
| Saved | 452.68 s (7m33s), 97.8% |

- **Current:** this game's profile does not set `pso_mtl4`, so its default iOS build makes no offline archive and gains nothing from this stage. No gameplay run used the reused archive; `regress.py check` compared its 28,603 shaders only, since the game has no `smoke.tsv`.

### Shader extraction reuse

- **Resolved: a translation-only update repeated the shader split.** The mechanism: [shader extraction reuse](../../peanuts-docs/reference/shaders.md#shader-extraction-reruns-after-translation-only-updates).
- **Measured, 2026-11-01, one run each:** same machine and toolchain, with this game's 2.0.2 NSPs and DLC unchanged and the same comment-only kind of chain edit. The old extractor's fresh package was byte-identical to the reused one.

| Split after the chain update | Time |
|---|---:|
| Old key: the split ran again | 276.04 s (4m36s) |
| New key: package reused | 0.64 s |
| Saved | 275.40 s (4m35s), 99.8% |

- **Current:** this game's packs go through its own Oodle decoder in the Mac host, so an update that also changes another host source still splits again. The host itself is rebuilt for each chain, about 16 s of that stage in a full build.

## Found on this game

General host changes first needed here; each applies to every game:

- **Pipelines made again while playing at every start** on Qualcomm's driver before 512.800 (Smoother next start, `vka_pso.c` `sw_*`; PEANUTS): [Pipelines made again while playing at every start](../../peanuts-docs/reference/rendering.md#pipelines-made-again-while-playing-at-every-start-android).
- **Shader extraction reuse after translation-only updates:** [Shader extraction reruns after translation-only updates](../../peanuts-docs/reference/shaders.md#shader-extraction-reruns-after-translation-only-updates).
- **Offline pipeline archive reuse across chains:** [Offline pipeline archive rebuilt after a chain-only update](../../peanuts-docs/reference/shaders.md#offline-pipeline-archive-rebuilt-after-a-chain-only-update).
- **The pool enforced as on Horizon** (`mem_map_limit`, `hle_svc.c`): [the profile keys](../README.md#keys), [Maps past the application pool fail as on Horizon](../../peanuts-docs/reference/memory.md#maps-past-the-application-pool-fail-as-on-horizon).
- **Trinity packs decoded with the game's own Oodle** (`trpfs_jobs` / `trinity_shaders`, `hle_oodle.c`, `DM_OODLE_HOST` / `DM_OODLE_MODULES`, set by the NSP script for any game with `ONEPACK` files): [BNSH in Trinity packs](../../peanuts-docs/reference/shaders.md#bnsh-in-trinity-packs), [01, Compressed RomFS content](../../peanuts-docs/agents/01-extract.md#compressed-romfs-content).
- **SDK 19 calls:** csrng bytes, `GetAudioOutBufferCount` from the host queue, NVN state getters, `WaitForAddress` type 3, `OP_FENCE_SYNC`: [Cryptographically random bytes](../../peanuts-docs/reference/services.md#cryptographically-random-bytes), [AudioOut buffer count from the host queue](../../peanuts-docs/reference/audio.md#audioout-buffer-count-from-the-host-queue), [State read back through NVN getters](../../peanuts-docs/reference/nvn-objects.md#state-read-back-through-nvn-getters), [WaitForAddress type 3](../../peanuts-docs/reference/threads.md#waitforaddress-type-3-64-bit-wait-if-equal), [Fence syncs recorded in command buffers](../../peanuts-docs/reference/nvn-objects.md#fence-syncs-recorded-in-command-buffers).
- **Transform feedback** (`tf_layout`, `vs_tf` / `main0_tf`, `TF_SLOT`, `OP_TF_BIND` / `OP_TF_STATE` / `OP_RAST_DISCARD`, `tf_draw`, `pend_add` kind 4), the **feedback encoder ending `g_blit`**, **layered pipelines** (`vs_layer`, `layer_out`), **function constants specialized** (`shader_load`), the **zero cube for a 2D texture** (`tex_fit`), **layered passes** (`g_rp_layered`, `g_pass.layered`), **stencil-mode views** (`tex_by_id`, `X32_Stencil8`; every depth-stencil texture with pixel-format-view usage, `tex_desc`, PR #106, `t_stencil_view`), **the base instance in the driver segment** (`encode_args`, `c0[0x644]`; `nvn_refl.m` treats any declared driver-segment binding as read), **reduction samplers** (`samp_by_id`) and **pool creation retries** (`mtl_pool_add`): [Transform feedback captured by a vertex entry point](../../peanuts-docs/reference/rendering.md#transform-feedback-captured-by-a-vertex-entry-point) and the other entries of [rendering.md](../../peanuts-docs/reference/rendering.md) that name this game.
- **Image atomics into a scratch buffer as large as the image** (`atom_scratch`, since replaced by native texture atomics on the image): [Image atomics](../../peanuts-docs/reference/shaders.md#image-atomics).
- **Bounds checks before image-atomic pointer construction and matched image/buffer admission:** [Bounds of image atomics](../../peanuts-docs/reference/shaders.md#bounds-of-image-atomics).
- **The host's StandardAllocator cap** (`hle_svc.c` "StandardAllocator's address space", the `stdalloc_cap` key): [StandardAllocators over 12 to 62 GB of address space](../../peanuts-docs/reference/memory.md#standardallocators-over-12-to-62-gb-of-address-space).
- **The address region table and the NSP script's region check** (`patch_nso.py` "Address regions", `hle_svc.c`, `DM_REGIONS`): its allocator region, 4 GB through `nn::mem::StandardAllocator::Initialize`, returning to `main+0x1b2e690` in `nninitStartup` (the function at `main+0x1b3e3b0` that sets the size tail-calls the SDK), opened to its end by the startup block, which is why the check judges a region by who lays it out: [Measuring address regions and commits](../../peanuts-docs/reference/memory.md#measuring-address-regions-and-commits).

## Open

- **iPhone GPU page faults** (GitHub issues #149, iPhone 16 Pro, and #292, iPhone 17): the picture freezes 30–60 s into the opening or in 3D cutscenes (the gate into Lumiose after the station, the stolen-bag scene, the hotel balcony) with `kIOGPUCommandBufferCallbackErrorPageFault`, after which iOS ignores every submission. Both logs come from builds before native texture atomics (they print `image atomics … not followed, the atomics go to a scratch buffer`), so they ran the scratch path that [Image atomics](#rendering) replaced. Not reproduced on the Mac; not re-checked on an iPhone since. The Metal 4 commit feedback names no pass, so the faulting pass is unknown.
- The driver-segment word `0x640`, added to the vertex ID by 58 shaders, stays 0 until what the driver puts there is known.
- Transform feedback: only plain array draws are captured; indexed, indirect or instanced ones give a red line. Feedback layouts other than one output per buffer from x on get a red line and no capture entry point.
- `c85de3713170e519` ORs bit fields into output 0 and has not been seen with an integer attachment (no row).
- The development notes list "the render condition the host does not evaluate" among the Mac route's red lines; `render_cond` (now the default) changes nothing here.
- `game.tsv`'s header says "Plays on the Mac"; AGENTS.md and the development notes say it is playable on the iPhone.

- <!-- PEANUTS --> The [targeted shader split](../../peanuts-docs/development/android/SHADERS.md#targeted-split) uses [1 observed RomFS files](shader_files.tsv) out of 22 on 2.0.2. A full split took 15.8 s and the targeted one 9.7 s on a PC; the targeted tables match the full scan's and the profile's byte for byte.
