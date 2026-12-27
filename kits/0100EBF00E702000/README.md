# STAR OCEAN First Departure R (`0100EBF00E702000`)

## Status

- Engine not recorded, Nintendo SDK 8.2.1, NVN.
- Builds: 1.0.0 (`v0`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Base game 1.0.0 (v0, main build `5ec132f471291b7e3e667e77487195b9`). No update was tested.

### Frame rate

- 60 fps with no dropped frames on the AYN Odin 2: title, menus, the movies, the opening house and the town of Kratus.
- The frame loop takes 3.6 to 4.9 ms of the 16.7 ms frame (median), and the GPU 1.3 to 2.7 ms. The GPU is about 5% busy at 220 MHz, so the port needs no dynamic resolution.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Odin 2 (Android 13) | Adreno 740 | Mesa Turnip KIMCHI v26.0.0_R8 (packed by default) | 1.0.0 (v0) | `v0.5.0` | plays: the title, a new game, the opening house and Kratus |

### Quirks and known issues

- The movies play in a 16:9 window inside a starfield frame, and the anime scenes show stair-step edges. Both look like the game's own frame and source video; they were not compared with the Switch.
- The game draws all text on the CPU into one RGBA4 texture. A Vulkan driver that cannot sample `VK_FORMAT_A4B4G4R4_UNORM_PACK16` shows dark boxes for text and logs a `[RED]` line about texture format 0x39.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- The UI text is an RGBA4 texture; the replay here has had that format from the start.
