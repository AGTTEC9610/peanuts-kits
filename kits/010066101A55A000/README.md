# Little Nightmares III (`010066101A55A000`)

Update 1.2.1 (the `.nup` meta block; NCM version 524288), SDK 20.5.27, NVN, Unreal Engine 4.27.2, Wwise, with `NintendoSDK_movie` for its cutscenes. The dump is one base package — no update or add-on packages in this `.nup` — holding four code modules (`main`, `rtld`, `sdk`, `subsdk0`) and a RomFS of 2,082 files, 9.44 GB, whose largest are the IoStore container `SMG031MP/Content/Paks/SMG031MP-Switch.ucas` (5.04 GB) and `SMG031MP-Switch.pak` (2.20 GB). The profile was made from the user's own `.nup`, read in place, adapted from the upstream nxnative profile of 1.2.2 (v589824), whose `sdk` and `subsdk0` build IDs are the same as this build's; **bring-up is still open** — no Android run has been made. The upstream profile reached the single-player opening on a Mac; its 1.0.0 base and later areas, co-op and add-on gameplay were not tested there either.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `modules main subsdk0 sdk` | [`game.tsv`](game.tsv) | `main`, `subsdk0` (NintendoSDK_movie) and `sdk`; load order main, subsdk*, sdk |
| `romfs_marker SMG031MP/Content/Paks/SMG031MP-Switch.ucas` | `game.tsv` | the game's IoStore container, present in every copy of this game |
| `zip_store .bnk:.json:.pak:.ttf:.txt:.ucas:.utoc:.xml:.metallib` | `game.tsv` | already-compressed media and containers (the Wwise banks, the pak and the IoStore) |
| `mem_reserve`, `mem_alias`, `mem_stack`, `app_pool` | `game.tsv` | the upstream profile's measured layout (a 62 GiB Unreal address reservation cut to fit the alias area, as in [Unreal's engine address region and its options](../../../peanuts-docs/reference/memory.md#unreals-engine-address-region-and-its-options)); refine after a real boot |
| `sys_resource 0x5000000` | `game.tsv` | the NPDM declares 80 MiB of system resource (read from this dump's `main.npdm`) |
| `depth_mode zero` | `game.tsv` | the game selects zero-to-one depth; the profile uses the same mode for pipeline prebuild |
| `fps_target 60` | `game.tsv` | the Switch device profile sets `rhi.SyncInterval=2`; the shared Unreal control finds `t.MaxFPS` and `rhi.SyncInterval` by name ([Unreal's frame limit and present interval](../../../peanuts-docs/reference/frame-rate.md#unreals-frame-limit-and-present-interval-found-by-name)) |
| `shader_groups` | `game.tsv` | the shader code archives in the pak (see Pak and shaders) |
| `status bring-up` | [`readiness.tsv`](readiness.tsv) | the launcher warns that the game may stop or draw wrongly; nothing has been tested on a phone yet |

No game-specific host hook or rewriter cut is included at this stage: the build registered here is 1.2.1, and any build-bound patch must wait for a run that shows what it fixes.

## Pak and shaders

`SMG031MP/Content/Paks/SMG031MP-Switch.pak` holds the game's shader code archives (the global `ShaderArchive-Global-SF_GLSL_SWITCH` and the game `ShaderArchive-SMG031MP-SF_GLSL_SWITCH`); as in [Unreal Engine 4.27 shader code archives (LZ4)](../../../peanuts-docs/reference/shaders.md#unreal-engine-427-shader-code-archives-lz4) their entries are LZ4 blocks the existing Unreal reader decodes, so the split needs no Oodle decoder for them (the ooz worker was still built and offered, as `pack_android.py` does on a PC).

The split reads **40,664 distinct shaders** (31,169 pixel, 8,322 vertex, 94 geometry, 1,079 compute) with no `[RED]` lines and no unreadable files: the two archives decoded to 40,024 game shaders and 1,770 global shaders (LZ4; three entries fewer than the upstream 1.2.2 survey's 40,027 and 1,770 — the one-patch difference), of which 38,898 game and 1,766 global are distinct keys; `main` contributed none. It makes 8,322 variation pairs (the vertex shaders paired with a pixel-input cover) and compute answers for all 1,079 compute shaders. The tables came from the `.nup` read in place; no game file was copied into the repository (the decoded archives and the shader package are in the work folder beside the `.nup`).

## Status

Profile, shader tables, docs and the Android game list are in place; the docs / Android game-list checks pass. A code-only pack from the `.nup` (`pack_android.py --no-shaders`) rewrote all three modules with no `[RED]` lines; the full pack with the Vulkan shader library is made beside the `.nup` in the work folder, not committed. Nothing is known yet about boot, input, rendering or performance on Android. Next: bring-up as in [03-bringup](../../../peanuts-docs/agents/03-bringup.md) and [06-dev-loop](../../../peanuts-docs/agents/06-dev-loop.md#checking-a-change-for-android) — first a Mac or headless boot, then a phone run on the system driver and a Turnip driver. The registered build is this dump's 1.2.1 (v524288); the upstream 1.2.2 (v589824, `main` build `080d6d10e92b33ab25787848ba51214c`) is not registered here, because its shader tables have not been split in this repository.
