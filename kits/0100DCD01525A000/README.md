# Persona 3 Portable (`0100DCD01525A000`)
<!-- games table row: sdk=14.3.0 | engine=Atlus in-house (CRI middleware) -->

Update 1.0.2 (`v131072`), SDK 14.3.0. Atlus's own engine with CRI middleware
(CRIWARE), on NVN: the same port family as Persona 4 Golden
([`010062B01525C000`](../010062B01525C000/README.md)), whose `sdk`
(`2aef2cff…`) and `subsdk0` (`c781dd63…`, NintendoSDK_movie) are the same
builds. Modules `main`, `subsdk0` and `sdk`. No rewriter cuts, patches or
host rules.

## Status

Plays on an AYN Thor on both drivers: boot, the opening movies, the first
story scenes, free movement and a battle, at 60 fps, with no
crash and no `[RED]` line.

| Driver | Played | fps median / 1% low | frame time p50 / p95 / slowest | dropped | memory peak (app / GPU) |
|---|---|---|---|---|---|
| Turnip 27.0.0-R2 (Mesa 27.0.0-devel git-2648b2059f) | 12 min, about 9 in control | 59.9 / 51 | 16.68 / 17.06 / 79.4 ms | 3 of 45,588 | 1,121 / 558 MiB |
| Qualcomm 676.53 (`0x802a4035`, Vulkan 1.3.128) | 10 min with a battle | 59.9 / 51 | 16.68 / 17.07 / 74.2 ms | 2 of 35,988 | 1,002 / 557 MiB |

The game paces itself at 60 fps; no frame rate cap is offered.

## Tested on

- AYN Thor (Snapdragon 8 Gen 2, Adreno 740, 12 GB, Android 13), Peanuts
  Native `0.2.2.1-dev` (`f46466aa0adb`) test app with this profile built in
  and a pack made on the PC. Build ID from the log: `4725D4306CFADAF3`.

## Builds

- 1.0.2 (`v131072`): `main` `4725d4306cfadaf3a3d3fe7c3671dafc`. The base
  1.0.0 build is not registered.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `mem_reserve 0x100000000` | [`game.tsv`](game.tsv) | `main` asks for a 3 GB heap at boot (`SetHeapSize 0xc0000000`). Persona 4 Golden's `0xe0000000` leaves a 2.75 GB heap region: the call fails (`SetHeapSize OOM: req 0xc0000000 > cap 0xb0000000`) and the game aborts in `sdk+0x8d97c` with Result `0x1003`. `main` carries 149 MB of bss, against P4G's 471 MB |
| `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | `game.tsv` | P4G's layout, which holds through the tested play |
| `sys_resource 0x0`, `address_space 39` | `game.tsv` | from the NPDM |
| `shader_groups /sysdat.cpk/=sysdat` | `game.tsv` | every shader is a BNSH entry under `sysdat.cpk/shaders` |
| `romfs_marker data/umd0.cpk` | `game.tsv` | the RomFS is CPKs: `data/umd0.cpk`, `data/umd1.cpk`, one `umd0.cpk` per language and `sysdat.cpk` |
| `pad_layout full` | `game.tsv` | the game uses the full controller; touch is untested |

## Shaders

- 30 shaders: 12 vertex, 17 pixel and 1 geometry, all BNSH entries under
  `sysdat.cpk/shaders` (`P4G/`, `system/`, `system/posteffect/hdr/`). All 38
  modules are valid for `spirv-val --target-env vulkan1.3`.
- No shader pairs and no compute shaders: `shader_pairs.tsv`, `pso_pairs.tsv`
  and `shader_facts.tsv` hold only their headers.

## Smoke route

[`smoke.tsv`](smoke.tsv): a fresh save through the opening, with the presses
recorded on the Thor (`DM_REC`), about two minutes of the opening.

## Open

- Not checked: touch controls, suspend and resume, docked output, anything
  past the start of the game, and the `.pnk` loaded through Library › Kits.
