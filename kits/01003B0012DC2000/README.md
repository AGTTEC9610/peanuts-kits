# Shin Megami Tensei III Nocturne HD Remaster (`01003B0012DC2000`)
<!-- games table row: sdk=10.4.1 | engine=Unity 2019.4.10f1 IL2CPP, FMOD -->

## Status

Provisional: packed, not yet booted on a device.

## Tested on

Nothing yet.

## Builds

| Version | Display | main build ID |
|---|---|---|
| v196608 | not confirmed | `f8098979dbc7f34e8b79194345305ec4` |

## Shaders

Unity Shader objects in the RomFS's UnityFS bundles and assets, read by `shader_split.py`: 74,375 shaders
(compute 54, geometry 5,121, pixel 34,481, vertex 34,719), all from `/Data/` except 10 in `main`.

## Memory

`mem_reserve`, `mem_alias` and `mem_stack` are not measured on this game yet. The survey's smaller alias region is
refused by the allocator of other Unity 2019.4 games on SDK 10, so the profile starts from the larger region and
Horizon's own 2 GB stack region.

## Open

- First boot on the AYN Thor, system driver and Turnip.
- The display version of v196608, from a log.
- Memory peak and the alias region it maps.
- Frame times and game speed at each cap.
- Smoke route.
