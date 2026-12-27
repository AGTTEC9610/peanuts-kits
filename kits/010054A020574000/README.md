# Atelier Yumia: The Alchemist of Memories & the Envisioned Land (Japanese version) (`010054A020574000`)

## Status

- Koei Tecmo's KTGL (Gust), Nintendo SDK 18.3.2, NVN.
- Builds: 1.0.1 (`v65536`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `android_tbuf_2d_row`: not needed, for the same reason: the slot keeps a sampled image, which takes a 2D texture as it is.
- `shader_facts_manual.tsv`: left out; its rows make texture buffers of slots that some characters bind as 2D textures, and the row reading takes both.

## From the source profile (another app)

### Game version

- Update 1.0.1 (`v65536`, main build `8e04dbb4c7bdcffd56b61efd5d0ce23f`). The base game alone was not tested.

### Frame rate

- 30 fps in the field, the game's own pacing (as on the Switch). The title, menus and loading screens hold at 30 too. Frame work is about 33 ms a frame on the Y700.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 TB322FC (Android 16) | Adreno 830 | system Qualcomm 512.800.72 | 1.0.1 (v65536) | `v0.5.0` | plays: cold boot, Simplified Chinese first-run settings and the autosave notice, the opening, the first battle tutorial and skill use, loading a save, the field, the pause menu and the options screen |

### Quirks and known issues

- Keyguide hints are drawn from the `001_keyguide_nx` atlas as on the Switch (the `A` of the autosave notice's close button, the option hints such as `R`/`B`/`+`/`Y`): the profile's `tex_flush_upload` and `tex_dirty_upload` upload the atlas, which the game fills from the CPU in a CPU-uncached pool without a flush.
- On main the log shows a few `[RED] ... reads a dummy` lines for texture buffers bound in slots the keyguide vertex shaders `d383f5ed4a9f79d9` and `b9cddf2137cc9b62` read as 2D rows (and a few other shaders); no visible effect was seen in the tested scenes.
- Not tested: the later story, battles in depth, DLC and 60 fps.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
