# High On Life (`0100C1101EE5A000`)

Squanch Games, Unreal Engine 4 (IoStore `.ucas`/`.utoc` + `.pak`, uncompressed `.ushaderbytecode` shader archives), SDK 18.3.2, NVN, Wwise sound, Bink 2 movies.

## Status

**Plays on Android (Samsung Galaxy S24 Ultra, Turnip 27.0.0-R2) with `ue_texture_pool 1500` (and `dm/host/hle_uemalloc.c` 64 KiB alignment for UE4 allocations > 128 KiB).**

- **60 fps cap (Turnip 27.0.0-R2, `0100C1101EE5A000-20261220-195403.log`, 34 min):** 45.3 fps average (1% low 23 fps), 85,930 frames counted, frame time p50 16.45 / 20.15 / 33.23 ms, p95 19.11 / 28.43 / 71.57 ms, worst 1655.38 ms; memory footprint 2,127 / 2,424 / 2,821 MiB, GPU memory 672 / 1,686 / 1,917 MiB.
- **60 fps cap with `DM_UE_TEXTURE_POOL=1500` (Turnip 27.0.0-R2, `0100C1101EE5A000-20261221-003210.log`, 5 min):** 46.6 fps average (1% low 20 fps), frame time p50 16.49 / 19.08 / 27.66 ms, p95 19.04 / 27.75 / 65.12 ms, worst 955.27 ms; memory footprint 2,072 / 2,326 / 3,612 MiB, GPU memory 629 / 1,310 / 1,735 MiB.
- **Texture streaming pool (`ue_texture_pool 1500`):** raises `r.Streaming.PoolSize` from the game's 600 MB default to 1,500 MB.
- **Boot requirement (`hle_uemalloc.c`):** without 64 KiB alignment for UE4 allocations > 128 KiB in `dm/host/hle_uemalloc.c`, `main` (`950fb0c3d58d6a7b7cca1f1aab28797f`) crashes at `main+0x413e2a0` (`SIGSEGV` reading `0x6f434f0028` after masking a 4 KiB-aligned host allocation with `~0xffff`).

## Tested on

- **Samsung Galaxy S24 Ultra (`SM-S928B`)**, Snapdragon 8 Gen 3 (Adreno 750), 10.8 GiB RAM, Android 17 (SDK 37):
  - **Turnip `27.0.0-R4` (docked, learning shaders, 60 fps limit, `0100C1101EE5A000-20261226-202324.log`, 506 s / ~8.4 min):** 51.06 fps average (1% low 30.30 fps), median p50 frame time 16.77 ms (worst 1020.67 ms), memory footprint 1,955–3,416 MiB (update `1.0.3` / `v196608`).
  - **Qualcomm Adreno Vulkan Driver `762.1` (docked, learning shaders, 60 fps limit, `0100C1101EE5A000-20261226-205501.log`, 626 s / ~10.4 min):** 47.86 fps average (1% low 29.85 fps), median p50 frame time 20.66 ms (worst 1017.07 ms), memory footprint 1,176–2,014 MiB (update `1.0.3` / `v196608`).
  - **Turnip `27.0.0-R2`:** playable across 34-minute, 16-minute, and 5-minute runs (update `1.0.3` / `v196608`).

## Builds

| Version | Module | Build ID |
|---|---|---|
| 1.0.3 (`v196608`) | `main` | `950fb0c3d58d6a7b7cca1f1aab28797f` |
| 1.0.3 (`v196608`) | `subsdk0` | `ca1378cdd05a63438ef12ee7fbd5ca9c` |
| 1.0.3 (`v196608`) | `sdk` | `f118ae1c2e7728471aaf1a0d58484968` |
| 1.0.0 (`v0`) | `main` | `6438fa6bf0790636dc367d4024769c3e` |
| 1.0.0 (`v0`) | `subsdk0` | `ca1378cdd05a63438ef12ee7fbd5ca9c` |
| 1.0.0 (`v0`) | `sdk` | `f118ae1c2e7728471aaf1a0d58484968` |

## Files and shaders

- RomFS (`v196608`): 349 files, 8.48 GB (`Oregon/Content/Paks/Oregon-Switch.ucas` / `.utoc` / `.pak`, 165 `.bk2` movies, 173 `.uasset` files).
- Shaders are stored in uncompressed `.ushaderbytecode` archives (`ShaderArchive-Global-SF_GLSL_SWITCH`, `ShaderArchive-Oregon-SF_GLSL_SWITCH`).
- Merged `v0` + `v196608` split: 20,529 shaders (1,115 compute, 97 geometry, 11,549 pixel, 7,768 vertex); `shader_optional.tsv` lists 744 version-exclusive keys (278 `v0`-only, 466 `v196608`-only). Targeted splits match both `v0` (20,063 shaders) and `v196608` (20,251 shaders).

## Open

- Base build `1.0.0` (`v0`) has not been booted on device yet (only `1.0.3` / `v196608` was tested).
- 30 fps cap frame times and game speed have not been measured separately.
- `mem_reserve` / `mem_alias` remain the survey's 64 GB guess; no Mac run.
- No companion for this title.
