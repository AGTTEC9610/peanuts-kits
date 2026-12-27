# Fate/Samurai Remnant (`01003AE01AA76000`)

## Status

- Koei Tecmo's KTGL, Nintendo SDK 15, NVN.
- Builds: 1.3.2 (`v851968`). The preparation takes these versions only.
- Reported there as **experimental**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `android_fetch1d`: not needed; an untyped 1D fetch is always read as rows here, and `vka_tbuf.c` gives it a buffer texture's bytes as such rows.
- `android_tbuf_2d_row`: not needed, for the same reason: the slot keeps a sampled image, which takes a 2D texture as it is.
- `shader_facts_manual.tsv`: left out; its rows make texture buffers of slots that some characters bind as 2D textures, and the row reading takes both.
- `patches.py`: left out (a frame step for a host feature there, see Open).

## From the source profile (another app)

### Game version

- Update 1.3.2, with the DLC installed.

### Frame rate

- 30 fps, as on Switch. The game paces itself at 30 fps with present interval 1.
- In the boss fight and in town the GPU needs 26–31 ms a frame, even at the lowest dynamic-resolution scale. Frames still land at about 30 fps (p50 33.4 ms).

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Odin 2 (Snapdragon 8 Gen 2) | Adreno 740 | KIMCHI turnip v26.0.0_R8 | 1.3.2 | `v0.5.0` | plays: the opening, the first fights, the boss fight and the town |

### Quirks and known issues

- Battery use is high: about 6 W in town and in the boss fight. The GPU is busy for the whole frame at its top clock. No single render pass is wasteful: the 210 passes of a boss-fight frame add up to 26.5 ms.
- These optimizations would lower power but also lower image quality, so the profile does not use them:
  - A dynamic-resolution floor below 0.70. A 0.50 floor saved only 3-7 ms in the heaviest battle and looked blurry.
  - Smaller shadow maps. The 1024x2048 shadow pass takes 3 ms a frame.
  - A lower GPU clock cap. Frames would drop below 30 fps.
- Turnip's render modes (`TU_DEBUG=sysmem`, `gmem`, `forcebin`) did not lower power on the title menu: 4.07–4.21 W against 3.85–4.06 W with the default. The profile keeps the default.
- Skipping attachment loads and stores does not lower GPU time. In a handheld battle, a live A/B with `DM_VK_X_DEPTH=1` (depth neither loaded nor stored) and `DM_VK_X_COLOR=1` (colour not loaded) gave 28.8 and 27.8 µs of GPU time per draw, against 26.7 µs with both off. Render targets already use UBWC compression (each carries 2–3% of metadata), and the main pass uses 32-bit formats (RGBA8, B10G11R11, D24S8).
- Players will see short freezes, mostly in battles. The first time a scene, attack or mix of characters shows, the game builds its new pipelines, and each one can hold a frame for about 0.5 s on Turnip. The skinning shaders make a new variant for each mix of characters, so new freezes can come up well into the game. The app records each pipeline in its own `vk_pipelines.bin` and builds it in the background at boot on later runs, so the same scene does not freeze again. Before `DM_VK_SYNC_PIPE_MS` and `DM_VK_SYNC_PIPE_SPAN_MS`, one freeze could last up to 2 s.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- The game's own dynamic resolution never lowers its scale. nx2android multiplies it by a scale of its host (a frame step in `patches.py`, `DM_DYN_SCALE`); that is not carried over, so heavy battles can fall below 30 fps. The resolution setting of the app is the way to lower the load.
