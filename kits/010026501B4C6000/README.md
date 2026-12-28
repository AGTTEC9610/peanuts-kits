<!-- new profile (not in Banana Native), added 2026-12-12 -->
# Cricket 24 (`010026501B4C6000`)
<!-- games table row: build=1.0.0 (base) | sdk=16.2.3 | engine=Big Ant Studios' engine | comment=PEANUTS: Peanuts-only profile; boots and plays on the Odin 2 Portal (Turnip), 2026-12-13 -->

Base game v0 (display version 1.0.0 by the base-game convention — the dump folder carries no control data), SDK 16.2.3. Big Ant Studios' own engine on **NVN**, with Wwise audio — the engine of [Tiebreak](../010008301AA96000/README.md) and [AO Tennis 2](../010047000E9AA000/README.md). The ExeFS holds `main`, `sdk` and `subsdk0` (NintendoSDK_movie, not loaded — nothing it imports the host does not provide); `main` imports `nn::ro`: the RomFS has one NRO (`nro/party.nro`, Microsoft's PartyChat) and its NRR.

## Status

Boots and plays on the AYN Odin 2 Portal (`dev.nxnative.android`, unsigned kit, Turnip, 2026-12-13): title screen into a match, 61.8 fps under display pacing, heap 3.14 GB, no crash and no `[RED]` line in the run captured while playing. The system GPU driver is not run yet. The profile's memory keys keep their `# guess` markers: the heap check ran and passed with `mem_used 0x4800000` (run 5), but the reserve/alias sizes were never measured apart from that.

What is verified offline:

- All 8,483 split shaders translate to Vulkan SPIR-V: 14,332 modules, every one valid for `spirv-val --target-env vulkan1.3` (232 with the GL depth constant), a 387.8 MB library (1299.0 MB of SPIR-V before compression).
- `pack_android.py` built the 449.8 MiB Android pack (a full build; there is no `vk_delta.tsv`): the ExeFS modules and `nro0` are kept unchanged, the RomFS from the `.nup`'s `base` stays in the game folder, and there are 0 DLC.

## Tested on

- **AYN Odin 2 Portal** (`dev.nxnative.android`, unsigned kit, Turnip `Turnip_Adreno_Driver_T30_Mr_Purple_666_`, 2026-12-13): boots past the heap check (`mem_used 0x4800000`, heap 3.14 GB) into the title screen and a match; 61.8 fps under display pacing (`present_interval display`, `fps_limit 60`, `fps_limit_max 120`); 0 `[RED]` SRC1-blend lines after `dual_want.tsv` lists `6af2b7263c5e4b61`; no crash. The player reported high temps at 60 fps (no measurement taken); the cap can be dropped in-app. System driver: not run yet.

## Builds

| Version | Display | `main` | `sdk` |
|---|---|---|---|
| `v0` | `v0` | `67daae6d0ecd0ec66df65a3858c0a0ac` | `835c229763ce5c1816a70f875bd70ccd` |

The build IDs are the survey's. The display version `v0` is the base-game convention: the dump folder carries no control data, so the `.nup`'s NACP was never read; check it against the library record on the first device run. (The survey itself records the version as `?`.)

## Open

- The system GPU driver run (run 6): 20 pipeline-create failures and a garbled frame — Turnip only; a 30-minute run per driver is still open.
- Memory: the heap check passed with `mem_used 0x4800000` on v0 (run 5), but the v1.2.0 update grew the modules to `0x4a00000` and run 7 overflowed the pool by 1.5 MB reporting the old total — `mem_used` is now `0x4c00000`; `mem_reserve` and `mem_alias` still keep their `# guess` markers. The defaults `mem_stack` / `app_pool` are not in the profile.
- One control section is missing from the library: `data/e4/5e4095ee55f1e2` control `@0x1376c90`, whose two records give it different code areas — the split left it out (8,483 of 8,484 paired). Whether the game ever asks for it is unknown; the first run's "no shader missing" check will say.
- The first-launch shader seed: `pso_manifest.tsv` is empty until it is recorded on the Mac (`DM_PSO_MANIFEST=off DM_PSO_RECORD`).
- Frame pacing: display-pacing rows added (method A, per [FPS-METHODS.md](../../peanuts-docs/development/FPS-METHODS.md)); 61.8 fps measured, speed at 60 checked by playing only — a walk test at 30 vs 60 would confirm time-stepping formally.
- Not done: the companion (not looked at), NSP direct (the packer stage needs this split's `chained` / `bigant_shaders` readers), a 30-minute run per driver, and the release list / readiness rows.

## Files and shaders

- **Chunk chains**, as on Tiebreak: the RomFS is 103,353 hashed files under `data/<2 hex>/<14 hex>` (14.29 GB), and `shader_split.py` `chained` reads Big Ant's chains. 48,851 files are RIFF audio (0.92 GB) and 266 are Wwise banks (0.13 GB); four files carry extensions — one `.log`, one `.nx`, one `.nrr` and one `.nro` (`nro/party.nro`, kept) — and are stored by `zip_store`.
- **One shader blob.** `data/e4/5e4095ee55f1e2` (43.6 MB stored, 140.3 MB decoded) holds every shader: 8,484 NVN control sections. `bigant_shaders` pairs them as on Tiebreak; one control (`@0x1376c90`) has two records giving it different code areas, so the split left it out — the `[RED]` lines record it, and `shader_map.tsv.conflicts.tsv` holds no ruling (rulings: empty).
- Split result: `shaders: 8483 (compute 126, geometry 2, pixel 8125, vertex 230); sources data 8483; compute shader answers 126 rows; variation pairs 460`. The CS and GS answers are in `shader_facts.tsv`; `shader_pairs.tsv` holds the 460 within-blob vertex/pixel pairs; `shader_files.tsv` names the one blob for the targeted split.
- Pack: the library hash is `v-cbe3ef255d8a`, inputs `0ed7a846f279`, chain `077302b21a05` (the pack log's `library:` line); the library is 387.8 MB and every module passes `spirv-val --target-env vulkan1.3`.
- **Dual-source blend:** `dual_want.tsv` lists `6af2b7263c5e4b61` (pixel #2499), the SRC1-blend shader the host named in run 4 ("the second source reads as zero"); the run-5 capture shows 0 such lines.