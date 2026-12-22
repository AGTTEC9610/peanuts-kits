# The Legend of Heroes: Trails to Azure (`0100FBE015910000`)

<!-- PEANUTS: a Peanuts Native profile and note (Banana Native has none for this title). -->

Western release (NIS America), update 1.2.8 (v393216) over the base game, SDK 22.2.8. Direct3D 11 through DXVK 1.9.1 (dxvk-native, linked into `main`) on Vulkan, as in [Trails from Zero](../01001920156C2000/README.md). Modules `main`, `subsdk2` (NintendoSDK_movie) and `sdk`.

## Status

Plays on Android: boot, the title, Continue, the field, about a dozen battles, a movie, menus, saving and Home and back, at 60 fps with sound and no crash. Needs #<engine PR> (`vka_guest.c`: the game makes two Vulkan devices and destroys the first).

| Run (AYN Thor, 2026-12-18, this profile with the engine PR's change, host 9b45908b) | Length by the frame-time lines | Frame time |
|---|---|---|
| Turnip 27.0.0-R2 | 37,289 frames, about 10.5 minutes | p50 16.62, p95 18.38 ms; longest 201.00 ms outside the trip Home (5,143.74 ms, the frame that spans it) |

The game's own pacing holds 60 with no `[RED]` line (the profile offers no cap; the game frame rate's readings: lowest 42.9 in 42). The battle files were loaded 12 times. Saving wrote 10 times; Home and back resumed. A movie decoded 261 packets into 261 frames. Audio had 0 underruns.

## Tested on

- AYN Thor: Snapdragon 8 Gen 2 (Adreno 740), Android 13.
- Driver: Turnip 27.0.0-R2 (Mesa 27.0.0-devel, Vulkan 1.4). The system driver not run on this build (it played on 0.1.11 with the engine change, 2026-12-04: 17,682 frames, p50 16.62 ms, no crash).
- The Peanuts test app (`dev.nxnative.android.peanutstest`), pack built on Linux.

## Builds

| Version | Module | Build ID |
|---|---|---|
| 1.2.8 (v393216) | `main` | `c451a5adcc2ebb581d40c1bfc51ddfcd` |
| | `subsdk2` (NintendoSDK_movie) | `f8d104d0506dd81b8ded236fe0f9e9f2` |
| | `sdk` | `7c061c742df3aab3f0d5522ea5cb89a2` |

## What it needs

| Setting | Where | Why |
|---|---|---|
| `guest_vulkan` | `game.tsv` | `main` imports only `vkGetInstanceProcAddr` and looks up the rest through it; DXVK makes its SPIR-V at run time from the DXBC in `pcshader/`, so the pack needs no shader library |
| `modules main subsdk2 sdk` | `game.tsv` | `subsdk0` and `subsdk1` (NVIDIA's Vulkan and OpenGL drivers) are not loaded |
| `mem_reserve 0x140000000`, `mem_alias 0x50000000`, `app_pool 0xCD500000` | `game.tsv` | [Trails from Zero](../01001920156C2000/README.md)'s: `nninitStartup` has the same steps and takes its heap from the pool the host reports. The log says a 3.14 GB heap in the 3.25 GB region. The survey's 4.375 GB alias region was not tried here |
| `sys_resource 0x1000000` | `game.tsv` | the NPDM's 16 MB of system resource |

## Open

- Game speed (10 game seconds in 10 s) and the memory peak not measured.
- The system driver not run on this build.
- `mem_stack 0x10000000` and `app_pool 0xCD500000` are Trails from Zero's values, not measured on this game.
- Not run on the Mac or an iPhone. No dual-screen companion. The Asian release (`010085B01388A000`) is another title, not covered.
