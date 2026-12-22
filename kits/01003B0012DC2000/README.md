# Shin Megami Tensei III Nocturne HD Remaster (`01003B0012DC2000`)
<!-- games table row: build=1.0.3 (v196608) | sdk=10.4.1 | engine=Unity 2019.4.10f1 IL2CPP, FMOD -->

## Status

Plays on an AYN Thor with Turnip 27.0.0-R2: 12 minutes from a fresh save, through the opening into free movement, no crash and
no `[RED]` line. At the game's own 30 fps: 30.0 fps median (51 readings, 25.9 to 39.3), frame time p50 33.35 ms, p95 34.7 ms
(median of 75 windows of 300 frames), game speed 100 %. 47 stutters over the run, most while new pipelines were made on a fresh cache.

## Tested on

| Device | Driver | Build | Run |
|---|---|---|---|
| AYN Thor (Adreno 740, Android 13) | Turnip 27.0.0-R2 (Mesa 27.0.0-devel git-2648b2059f) | 1.0.3 (v196608), build ID `F8098979DBC7F34E` | 12 min from a fresh cache, 2026-12-21 |

Not run yet: Qualcomm's system driver.

## Builds

| Version | Display | main build ID |
|---|---|---|
| v196608 | 1.0.3 | `f8098979dbc7f34e8b79194345305ec4` |

## Shaders

Unity Shader objects in the RomFS's UnityFS bundles and assets, read by `shader_split.py`: 74,375 shaders
(compute 54, geometry 5,121, pixel 34,481, vertex 34,719), all from `/Data/` except 10 in `main`.
`shader_files.tsv` lists the 317 of 1,548 RomFS files a full split found shaders in, so Prepare scans only those: on a PC a
targeted split of 1.0.3 gave the full split's `shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv` byte for byte
(full 33 s, targeted 29 s, both reading the `.nup`).

## Memory

`mem_reserve 0x3B0000000`, `mem_alias 0x318000000` (a 12.38 GB alias region) and `mem_stack 0x80000000` (2 GB, reserved without commit).
In the 12-minute run the game mapped up to +3.25 GB of the alias region and no allocation was refused; the process's memory footprint
peaked at 2,882 MiB, GPU memory at 565 MiB. The survey's smaller guess (`0x140000000` / `0x118000000`) was not tried.

## Open

- A run on Qualcomm's system driver.
- Frame times past the first area.
