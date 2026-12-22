# Romancing SaGa 2: Revenge of the Seven (`010045301B86C000`)

Update 1.1.0 (v196608) over the base game, SDK 16.2.6. Square Enix, Unreal Engine 4.27.2 (`UnrealEngine-4_27_2` in `main`), NVN. Modules `main`, `subsdk0` (NintendoSDK_movie) and `sdk`.

## Status

Plays on Android on Turnip (Gen8 V39-patched and 27.0.0-R2): a new game, several battles and saves, 10 minutes past the start each time, with no crash, no graphics errors seen by the player and no `[RED]` line besides the expected "not yet on Android" stubs. Mostly 60 fps, with dips to 40-50 and hitches of up to 1.5 s, which the player saw between scenes; of the R2 run's 79 frames over 100 ms only 4 made new pipelines, so they are not shader compiles. On Qualcomm's own driver textures flicker and the game crashed at 131 s (Open): use Turnip.

| Run (AYN Thor) | Peanuts | Length | Result |
|---|---|---|---|
| Turnip 27.0.0-R2, 2026-12-13 | smoke build e15a0472 (dev ee8e05f1 plus this profile and its review changes, `mem_stack` / `app_pool` at their defaults) | 35,689 frames, 624 s | no crash, stopped by the player; pipeline cache started empty; 119 timing windows, p50 median 16.65 ms, p95 median 21.53 ms, worst p95 57.65 ms; 79 frames over 100 ms, longest 1,487.5 ms; process PSS peak 3,830,378 kB (3.65 GiB), RSS 3,968,360 kB |
| Turnip Gen8 V39-patched, 2026-12-04 | test build 9c849334 (abd711af plus this profile and unrelated Trails changes) | 34,573 frames, 611 s | no crash, stopped by the player; last 300-frame windows p50 16.61-19.32, p95 21.31-28.75 ms; 102 frames over 100 ms, longest 1,516.7 ms |
| System driver, 2026-12-04 | the same as the Gen8 run | 6,273 frames, 131 s | pipeline cache started empty; flicker, then a driver crash; no battle reached; last windows p50 16.64-17.25, p95 18.29-33.64 ms |

The player said the game speed felt normal at 60 fps. It was not measured, so the profile offers no frame-rate key.

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), Android 13.
- Drivers: Turnip 27.0.0-R2 (Mesa 27.0.0-devel, git-2648b2059f, Vulkan 1.4.367, driver version 0x6863063), Turnip Gen8 V39-patched (Mesa 27.0.0-devel, git-2648b2059f, Vulkan 1.4) and the system driver (Qualcomm Adreno Vulkan Driver, build 69e13475cb, driver version 0x802a4035).
- The Peanuts test app (`dev.nxnative.android.peanutstest`) for the 2026-12-04 runs, a smoke build (`dev.nxnative.android.peanutssmoke`) for the R2 run and `smoke.tsv`; packs built on Linux.

## Builds

| Module | Build ID |
|---|---|
| `main` | `d7a32c718e9d63639fa1cc7ef29b836d` |
| `subsdk0` (NintendoSDK_movie) | `220d36873cbb6d5dc39a9a37127ea80d` |
| `sdk` | `a5cb2175cad2ca2afdd4c13577dbd079` |

## What it needs

| Setting | Where | Why |
|---|---|---|
| `mem_reserve 0xF0000000`, `mem_alias 0xC8000000` | `game.tsv` | the layout of [DRAGON QUEST III HD-2D Remake](../01003E601E324000/README.md), the same engine release and the same `sdk` and `subsdk0` builds. Measured: alias region mapped up to 1.50 GB of 3.12 in both Turnip runs, Unreal heap up to 1.01 GB (Gen8) and 0.75 GB (R2), no failed reservation or heap call; process PSS peak 3.65 GiB in the R2 run. The stack and application pool are left at their defaults (the R2 run) |
| `sys_resource 0x6400000` | `game.tsv` | the survey's reading: the NPDM declares 100 MB of system resource |

## Files and shaders

- The content is in IoStore containers (`.utoc` / `.ucas`). The shaders are in `pakchunk0-Switch.pak`: `ShaderArchive-Game_Chunk0` (25,196 shaders), `ShaderArchive-Game_Chunk1` (1,784) and `ShaderArchive-Global` (1,411), all LZ4, so no Oodle decoder is needed.
- 26,811 unique shaders: 5,740 vertex, 19,706 pixel, 1,362 compute, 3 geometry.
- Full split with `DM_SPLIT_FILES` 51.0 s, targeted split (`DM_SPLIT_TARGETED=1`) 5.0 s, the four tables the same byte for byte (Linux PC). `shader_files.tsv` is empty: every game shader comes from the decoded archives.

## Frame rate

Its Switch device profile sets `rhi.syncinterval=2` (30 fps) with `r.VSync=1`. The profile has no frame-rate key; the app's default cap of 60 applied (`DM_FPS_TARGET=60`) and the host wrote `rhi.SyncInterval` 1, so both runs were at 60.

## Smoke route

`smoke.tsv` starts from a save in the castle hall (the player's own, kept on the build machine and handed over with `device_smoke.py --saves`): Continue, "The Story Thus Far", Gerard in control at about 25 s, a short walk. It cannot start from a new game: naming Gerard opens the software keyboard about 32 s in, which only `DM_KBD` answers, and a route cannot set it.

`device_smoke.py` on 2026-12-15 (Turnip 27.0.0-R2, dev 5acca05b plus this profile, ABBA with a warm-up run): PASS, every run past its reach (frame 2400 by 60 s), 50.0 to 50.4 fps and p95 21.8 to 22.3 ms standing in the hall, no `[RED]`.

## Open

- **Qualcomm's driver (build 69e13475cb): textures flicker in the menu and the world.** Turnip draws both cleanly. Cause not found.
- **Qualcomm's driver: SIGSEGV at 131 s**, `vulkan.adreno.so+0x1ed124`, a read at `0xa8`, from `vkCmdPushDescriptorSetKHR` on `vk-enc`: the address of [TRIANGLE STRATEGY](../0100CC80140F8000/README.md)'s crash. `push_desc_qcom_old off` was not tried here.
- `depth_mode`: the game sets near = 0 in both logs (`[nvn] depth mode near=0`); `depth_mode zero` is not in the profile because it was not tested.
- Game speed and frame-rate caps not measured; the cause of the hitches not looked at.
- Audio: 102 `underrun` lines in the R2 run's 624 s; not checked by ear.
- Movies (47 `.bk2` files) not checked as such. Later play, Home and back not checked.
- No dual-screen companion.
