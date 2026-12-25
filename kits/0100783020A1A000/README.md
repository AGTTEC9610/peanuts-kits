# Kynseed (`0100783020A1A000`)

<!-- PEANUTS: a Peanuts Native profile and note (Banana Native has none for this title). -->

Update 1.0.0.55 (v327680). Import needs the base game and the update together: the update's RomFS patches the base's, and the importer refuses the update alone. The resulting `.nup` carries the update's own full exefs and RomFS, so no base copy is kept. The base alone imports as version 0, whose `main` build ID (`320655591c0bd60b...`) is not the profile's, so it is not supported. SDK 19.3.14. MonoGame over NVN. Modules `main` and `sdk` only; no `subsdk`, no NRO files.

## Status

Plays at 55–60 fps from a new game through 32 minutes of play on Turnip T30, and through the opening scene on Turnip 27.0.0-R2 and the system driver.

## Tested on

Retroid Pocket 6, Android 13, Adreno 740.

- System driver (Qualcomm Adreno Vulkan, build 69e13475cb), an earlier host build with a since-dropped `audren_nowait` key: about 70 s at 56.6–60.7 fps, no stall, no crash.
- Walking the town for about 90 s on the system driver with no audio-renderer key: 18 five-second windows at 55.0–60.0 fps (mean 59.5), p99 frame interval 18.4 ms, no stall, no crash. The game's renderer opens with 0 effects, so the host does not hold its updates and the per-update waits that stalled an earlier host never run (`audren: renderer 0: 0 effects, its updates are not held`; catch-up renders 0).
- Turnip T30 (Mr Purple, 26.3.0-T30-1.4.359, Mesa git `62ac221a33`), the soak: 32 minutes of continuous play (115,019 frames), 383 five-second windows at 56.1–60.0 fps (mean 59.95), none under 55. No crash and no Vulkan or device-lost line. Audio: 4 underruns in the first 2,000 callbacks, none in the rest; the renderer's render time was 0.18 ms mean and 3.76 ms at most against its 5 ms budget, with no catch-up renders. Save and load work (owner).
- Turnip 27.0.0-R2 (StevenMXZ release v39, Mesa git `2648b2059f`): the smoke route, 2.5 minutes from an empty save to the opening scene: 30 windows, mean 59.75 fps, lowest 53.9 in the first (title load), p99 frame interval about 21 ms. No crash and no Vulkan or device-lost line; the renderer's render time peaked at 5.5 ms against its 5 ms budget, with no catch-up renders.

The profile is generated from the survey by `dm/games/profile_guess.py`, with the shader tables from `shader_split.py`. `shader_files.tsv` (31 of the 3,576 RomFS files hold shaders) is from a full split (3 s); the targeted split (2 s) of the same build gives `shader_map.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv` byte for byte.

## Builds

| Module | Build ID |
|---|---|
| `main` | `f059f0a7fd3108f454ba17a7f742cf69` |
| `sdk` | `871fb219c95d507fd5b45f667d51f9c1` |

## What it needs

[`game.tsv`](profile/game.tsv). `mem_used` is measured; the other memory values are the survey's guess:

| Setting | Where | Why |
|---|---|---|
| `sys_resource 0x0` | `game.tsv` | the NPDM declares no system resource, so no virtual address memory, as [Celeste](../01002B30028F6000/README.md) |
| `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | `game.tsv` | the 4 GB layout of the sibling MonoGame profiles; `main` sets a heap of at most the pool minus 65 MB (a 3,328 MB heap region) |
| `mem_used 0xcc24000` | `game.tsv` | the rewritten modules are 200 MB, over the default 64 MB: the game sizes its heap as pool − used − bss, and the first run aborted in `nninitStartup` with `[mem] SetHeapSize 0xc9200000 + modules 0xc824000 > app pool 0xcd500000`. The value is `profile_guess.mem_used`'s, as for [Celeste](../01002B30028F6000/README.md) |
| `shader_groups` for `/Data/`, `/Audio/`, `/Graphics/`, `/Content/`, `/PlaceholderGraphics/` | `game.tsv` | the guess lists every RomFS top folder; the shaders are in `Content` and `main` |

## Files and shaders

- RomFS: 3,576 files, 0.67 GB: `Audio/SFX` (1,149 `.wav`), `Data/*` (maps, text, routines, cutscenes), `Graphics/*` (263 PNG), and 42 `.xnb` files in `Content`.
- **Current:** `shader_split.py` found 101 shaders (58 pixel, 43 vertex): 37 from the 31 MGFX effects in `Content/*.xnb`, 64 from MGFX effects in `main`. 86 variation pairs, no `[RED]` line. The effects are MGFX **version 10**, which the reader did not handle: [MGFX version 10 effects](../../peanuts-docs/reference/shaders.md#mgfx-version-10-effects-monogame-381).
- The 11 other `.xnb` files in `Content` are sprite fonts, not effects.

## Open

- Frame rate: no `fps_*` or `present_interval` row, so the app offers no cap (Game owned only, `FPS-METHODS.md` method J) and the game runs at the 60 Hz panel's rate: 56-60 fps in every window read. Whether the game steps by elapsed time (a 3-second walk landing in the same place at caps of 30 and 60) was not tested, so no row (method A, display pacing) is claimed and no cap is offered. The 90 and 120 Hz rates were not checked.
- Not run: a long soak on Turnip 27.0.0-R2 or on the system driver (the system driver has about 90 s of play, R2 the 2.5-minute route; T30 stands for the long run), memory (PSS) at a heavy spot, fps from SurfaceFlinger (the figures above are the host's own windows). Memory values beyond `mem_used` are the survey's guess.
- `baseline 3` (the newest default gates) is set but not yet played on a device: the runs above predate it.
- SDK 19 differences are unmeasured.
- No companion known for this title.
