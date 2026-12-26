# Godzilla: Destroy All Monsters Melee Remastered (`0100A00026D70000`)

## Status

Verified Tier B build kit for update `1.0.2` (`v65536`). Built from its unsigned `.pnk` on-device and played past the opening scene on an AYN Thor Max with Turnip T31v2 (`10.4 min` cold-cache run, `0` `[RED]` lines, `0` failed pipelines).

## The game

Godzilla: Destroy All Monsters Melee Remastered (`0100A00026D70000`), Switch update `1.0.2` (`v65536`), Unreal Engine 5.8.1 (`UnrealEngine-5_8_1` in `main`, IoStore v8, pak v12), NVN, SDK `21.4.2`. Modules: `main`, `subsdk0` (`NintendoSDK_movie`), and `sdk`. One NRO (`nro/EOSSDK-Switch-Shipping.nro`, SHA-256 prefix `ed5d7e5b835c837e`, `14,876,672` bytes) is registered through `ModuleInfo-Shipping.nrr` and answered by the host offline EOS stand-in. Add-on content `0100A00026D71001` (`v0`) is bundled cleanly inside the `.nup`.

## What players get

Verified build kit for Godzilla: Destroy All Monsters Melee Remastered `1.0.2` (`v65536`) with cold-cache PSO sync (fixing white 3D models on Character Select), offline EOS stand-in, and DLC `0100A00026D71001` support.

## Builds

| Version | `main` | `subsdk0` | `sdk` |
|---|---|---|---|
| 1.0.2 (`v65536`) | `b28a1cc08f675a437de4d399e239bbaa` | `070207ee2e345e1d67a6dcb30aacd4d9` | `a54aeb48bc09ad696a3eca7e7da37105` |

`1.0.2` (`v65536`) is the kit's package build. Base `v0` alone was not tested.

## How it was made

Built and validated against `peanuts-native` `dev` (`3194b7cdfab9`).

### Shaders

`GZPro/Content/Paks/` holds unencrypted IoStore v8 containers (`GZPro-Switch.utoc`/`.ucas` and `global.utoc`/`.ucas`, Oodle-compressed) and an unencrypted pak v12 (`GZPro-Switch.pak`, Oodle-compressed).

- Total: `6,878` shaders (`1,655` compute, `4,206` pixel, `1,017` vertex), `3,051` variation pairs, `1,655` compute shader facts, `0` conflicts.
- `ShaderArchive-IoStore-771a015d3264b974.ushaderbytecode`: `4,981` decoded shaders.
- `ShaderArchive-IoStore-7f40e074194f7bcc.ushaderbytecode`: `1,984` decoded shaders.
- `8,957` SPIR-V modules, 100% valid with `spirv-val --target-env vulkan1.3`.
- `DM_SPLIT_TARGETED=1` matches the full split byte-for-byte across all four tables (`shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv`, `pso_pairs.tsv`).

### Memory

The NPDM declares a 39-bit address space and `20 MiB` (`0x1400000`) of system resource. Uses the Unreal virtual-address layout (`mem_reserve 0x1028000000`, `mem_alias 0x1000000000`, `address_space 39`), matching `01007E301AA90000` (same SDK `21.4.2` and UE `5.8.1`). `nninitStartup` reserves a `62.00 GB` address region at `alias +1.00 GB`; on device the alias region reached a `2.03 GB` high-water mark against `app_pool 3.21 GB`.

## Checked on

- Device: AYN Thor Max (Snapdragon 8 Gen 2, Adreno 740, 16 GB RAM, Android 13 / SDK 33)
- Driver: Turnip Adreno Driver T31v2 (`@Mr_Purple_666`, `PurpleVK 27.0.0-devel`, Vulkan `1.4.368`)
- App & load method: Devnuts (`dev.nxnative.android.devnuts`, `peanuts-native` `dev` `3194b7cdfab9`), unsigned `.pnk` (`peanuts/0100a00026d70000 1.0.0`) built on-device, cold-cache run
- Build ID from the log: `B28A1CC08F675A437DE4D399E239BBAA00000000000000000000000000000000` (`v65536` / `1.0.2`)
- Played: `10.4 min` (`623.7 s`, `124` 5-s pace windows, `32,016` frames) including active gameplay, Character Select, and in-game 30/40/60 FPS modes
- Frame rate & pacing: median `52.8 fps` (`54.2 fps` in `log_digest`, max `60.5 fps`; in-game 30/40/60 FPS modes tested), frame time `p50 17.2 ms`, `p95 22.61 ms`, whole-run median GPU busy `15.80 / 16.90 ms`
- Memory & thermals: peak footprint `3,291 MiB` / GPU `3,273 MiB`, alias high-water mark `2.03 GB`, `thermal 0/0/0`
- Pipelines: `584` graphics + `123` compute (`0` failed), `421` prewarm keys (`vk_pipelines.keys`), `0` skipped draws (`DM_VK_PSO_ASYNC=0`)
- Errors: `0` `[RED]` lines

## Notes

- `depth_mode zero`: confirmed from `[dm] [nvn] depth mode near=0 (as D3D / Metal)` on boot.
- `baseline 3`: enables modern Vulkan renderer fixes (epochs 1-3).
- `recommend any pso_async=off`: fixes cold-cache white 3D models on Character Select (without it, async PSO compilation skips 568-612 draws on Character Select entry, leaving UE 5.8.1 one-shot lighting/IBL setup uninitialized).
- `pool_giveback async`: UE 5.8.1 NVNRHI creates and finalizes a 2 MiB transient pool nearly every frame; offloads `unplace()` fence waits and copies to `dm-giveback`.
- `mem_fileback off`: prevents `<9 GiB` Android devices from churning flash I/O across ~2,800 menu `SHADER_CODE` pools.
- Offline EOS stand-in: `nro/EOSSDK-Switch-Shipping.nro` is recognized as the Epic Online Services SDK and answered offline by the host (`DM_EOS_STANDIN=1` default).
- DLC `0100A00026D71001` (`v0`) is bundled in the `.nup` and passed to the game cleanly.
- No extra profile FPS cap overrides (`fps_limit_min`/`fps_limit_max`) are set; the game's own 30/40/60 FPS modes work natively.

## Open / Not checked

- Qualcomm system driver was not run.
- Base `v0` without update `1.0.2` was not tested.
- `vk_prewarm.bin` seed is not bundled; the cold-cache `vk_pipelines.keys` from Turnip T31v2 is attached to the PR evidence archive.
