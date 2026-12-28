# FIFA 23 Legacy Edition (`01001C8016B4E000`)
<!-- games table row: sdk=13.3.5 | engine=EA's FIFA engine (fifarna) -->

Update `v196608` (display version 1.0.3), SDK 13.3.5. EA's FIFA engine for the Switch (the RNA renderer "fifarna"), rendering with **NVN**, 64-bit. Modules `main` and `sdk`; `subsdk0` (GLSLC) is not loaded, as `main` takes nothing from it the host does not supply.

## Status

**Plays.** Needs three fixes in the app, each found on this game:

- `nn::oe::DisableCrashReport` answered by the host. Without it the game stops at start (null read at `sdk+0x36ee40`).
- `eabig.py` finding an EASF key whose name is written low bits first. Without it the split finds no shaders.
- `DM_VK_IMG_REG_WRITE` off, which `baseline 4` takes. Without it letters are missing in the menus ("MATCH TYPE" as "MATC  TYPE").

Runs on 2026-12-21, on a test build of Peanuts Native `dev` (`f46466aa0`) with those three fixes:

- **15 minutes of play** in menus and matches, no crash. 48,700 frames; median frame time 16.9 ms (59 fps), slowest frame 140 ms, memory footprint 962 to 1,552 MiB. Text, faces, kits, crowd and sound were right.
- **30 fps scenes:** goal replays, celebrations and substitutions run at 30 fps because the game sets present interval 2 for them.
- **Missing letters, before and after:** one recorded input replayed twice on the same build. With `DM_VK_IMG_REG_WRITE=1` letters are missing; with `0` all are drawn. Menus ran at about 59 fps both times.

The boot route (`smoke.tsv`) starts from an empty save, passes the first-run screens and ends in the first training drill. Two runs in a row got there without a crash, at frame 3,600 after about 70 s.

## Tested on

- Samsung Galaxy S20 FE: Snapdragon 865 (Adreno 650), 6 GB, Android 13.
- Turnip T30 (`26.3.0-T30-1.4.359`). The phone's own driver is Vulkan 1.1, below what the app needs, so it did not run.

## Builds

| Module | Build ID |
|---|---|
| `main` | `4b713267a882da35b4789a5e45823ac4` |
| `sdk` | `43211771ed39e7fcef03d88e27091831` |

Only `v196608` (1.0.3) is listed.

## Shaders

386 shaders (compute 12, pixel 187, vertex 187), all NXSHADER effects in `data/fifarna/shader.big` and `shaderboot.big` inside `datax.big`. Both are EASF-encrypted. The targeted split reads 1 of the 64 RomFS files, and its four tables are the full split's byte for byte.

## Memory

A 5 GiB block with a 1 GiB alias region leaves 3.5 GiB for the heap `main` sets; with `address_space 39` the game still gets the Switch's 64 GB alias region. `mem_used` is from the size of the rewritten modules.

## Open

- `image_raw32 on` is taken over from FIFA 18, the same renderer. Faces and kits are right with it; the game was not run without it.
- Online modes cannot work: Peanuts is always offline.
- Not run on another phone or another driver.
