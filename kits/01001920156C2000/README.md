# The Legend of Heroes: Trails from Zero (`01001920156C2000`)

<!-- PEANUTS: a Peanuts Native profile and note (Banana Native has none for this title). -->

Update 1.5.8 (v458752) over the base game, SDK 22.2.8. Direct3D 11 through DXVK 1.9.1 (dxvk-native, linked into `main`) on Vulkan. Modules `main`, `subsdk2` (NintendoSDK_movie) and `sdk`.

## Status

Plays on Android: boot, the opening, Crossbell, the field, about five battles, menus, saving and Home and back, at 60 fps with sound and no crash. Needs #<engine PR> (`vka_guest.c`: the game makes two Vulkan devices and destroys the first).

| Run (AYN Thor, 2026-12-15, this profile with the engine PR's change, host 3c4ad8db) | Length by the frame-time lines | Frame time | Memory peak (PSS) |
|---|---|---|---|
| Turnip 27.0.0-R2 | 37,740 frames, about 10.5 minutes | p50 16.62, p95 18.38, longest 226.34 ms | 1.24 GB |

The game's own pacing holds 60 with no `[RED]` line (the profile offers no cap; the game frame rate's readings: median 60, lowest 47.9). Saving wrote 10 times; Home and back resumed. The phone throttled once for heat.

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), Android 13.
- Driver: Turnip 27.0.0-R2 (Mesa 27.0.0-devel, Vulkan 1.4). The system driver not run on this build.
- The Peanuts test app (`dev.nxnative.android.peanutstest`), pack built on Linux.

## Builds

| Version | Module | Build ID |
|---|---|---|
| 1.5.8 (v458752) | `main` | `98e40ed2f1636e1012850145fda41100` |
| | `subsdk2` (NintendoSDK_movie) | `f8d104d0506dd81b8ded236fe0f9e9f2` |
| | `sdk` | `7c061c742df3aab3f0d5522ea5cb89a2` |

## What it needs

| Setting | Where | Why |
|---|---|---|
| `guest_vulkan` | `game.tsv` | `main` imports only `vkGetInstanceProcAddr` and looks up the rest through it; DXVK makes its SPIR-V at run time from the DXBC in `pcshader/`, so the pack needs no shader library and no `shader_files.tsv` |
| `modules main subsdk2 sdk` | `game.tsv` | `subsdk0` and `subsdk1` (NVIDIA's Vulkan and OpenGL drivers) are not loaded |
| `mem_reserve 0x140000000`, `mem_alias 0x50000000` | `game.tsv` | the game asks for a 0xC9400000 (3.15 GB) heap; this leaves a 3.25 GB heap region. With the survey's 4.375 GB alias region `SetHeapSize` failed and the game aborted in `nninitStartup` (`main+0x1fe8dc`) |
| `sys_resource 0x1000000` | `game.tsv` | the NPDM's 16 MB of system resource |

## Open

- The longest frame (226.34 ms, once in 10.5 minutes) not explained.
- Game speed (10 game seconds in 10 s) not measured.
- The system driver not run on this build.
- `mem_stack 0x10000000` and `app_pool 0xCD500000` are the survey's values, not measured on this game.
- Not run on the Mac or an iPhone. No dual-screen companion.
