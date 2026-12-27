# Atelier Ryza 2: Lost Legends & the Secret Fairy DX (`01004D5023B32000`)

## Status

- Koei Tecmo's KTGL (Gust), Nintendo SDK 18, NVN.
- Builds: 1.1.0 (`v65536`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `fps_ceiling 30`: no such key here; the game's own pacing decides, and Settings can cap the rate at 30.
- `android_fetch1d`: not needed; an untyped 1D fetch is always read as rows here, and `vka_tbuf.c` gives it a buffer texture's bytes as such rows.
- `android_tbuf_2d_row`: not needed, for the same reason: the slot keeps a sampled image, which takes a 2D texture as it is.
- `shader_facts_manual.tsv`: left out; its rows make texture buffers of slots that some characters bind as 2D textures, and the row reading takes both.

## From the source profile (another app)

### Game version

- Update 1.1.0 (v65536, main build `77ba4bbaf3564f33da84d3c8ad351d0c`). The base game alone was not tested.

### Frame rate

- 30 fps, as on the Switch. The game itself asks for 30 fps in the field. Its title, loading and menu screens ask for 60, and the profile holds them at 30 (`fps_ceiling 30`).
- In the field the GPU needs 24-26 ms a frame and is about 72% busy at its top clock, so 60 fps is out of reach.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Odin 2 (Android 13) | Adreno 740 | Mesa Turnip KIMCHI v26.0.0_R8 (`--vulkan-driver`) | 1.1.0 (v65536) | `v0.5.0` | plays: the title, a new game's opening, Load Game, the field; no graphical or audio glitches |

### Quirks and known issues

- On a first launch, the shaders of a place build behind its loading screen.
- 8 shaders print a `[RED]` "reads texture slot N as a texel buffer but a texture of target 1 is bound" line in the log (`269f64bd2d41279f` slots 0 and 1, `786729fa8e95596d` slots 16-18 and 20, `d9d6d8a8e907d78f`, and slot 20 of `61214045037cfe52`, `0442cee8af5b7903`, `4c4527d6b21ececc`, `3440f5a75b174028`, `e64ee125c53ad81c`). The game binds a compressed 512x512 or 4x4 texture there, not a buffer. The characters draw right, so these look like stale or placeholder bindings. No visible effect was found.
- The log has a `yield watchdog` red line once a run, about a minute after launch: the main thread yields about 60,000 times a second for 30 s. Frames stay at 30 fps and nothing looks wrong.
- In one scene Patricia's hair was drawn pink. It went back to normal after a restart of the game, and it did not come back after a clean reinstall. The cause is unknown.
- Experimental: played for a bit over an hour (title, a new game, Load Game, the first ruins, battles and synthesis).
- Not tested: the later story and the DLC.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
