# Cardfight!! Vanguard Dear Days 2 (`0100B6F01DAF6000`)

## Status

- Lancarse's own engine, Nintendo SDK 17.5.3, NVN.
- Builds: 1.7.2 (`v1441792`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `fps_ceiling 30`: no such key here; the game's own pacing decides, and Settings can cap the rate at 30.

## Patches

- frame limiter and resource loader sleep instead of yielding: the update thread's frame limiter yields without end and the resource loader looks at its empty queue every 1 ms, which kept a big core busy for the whole session on an AYN Odin 2; they now sleep until the next frame is due and 4 ms.

## From the source profile (another app)

### Game version

- Update 1.7.2.

### Frame rate

- 30 fps, 60 with the 60 fps box.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, Android 13) | Adreno 740 | Turnip | 1.7.2 (v1441792) | `v0.4.0` | playable |
| AYN Odin 3 (Snapdragon 8 Elite, Adreno 830, Android 15) | Adreno 830 | MrPurple T30 (Turnip) | 1.7.2 (v1441792) | `v0.5.0-162` (`a4b132f`) with `DM_VK_FMT_4444=1` | playable: tutorial battle field draws in full |

Tested on the AYN Odin 2 with a Turnip driver, and on the AYN Odin 3 with the MrPurple T30 Turnip driver.

### Quirks and known issues

- Before `DM_VK_FMT_4444=1`, the tutorial battle field lost its gray zone frames, R circles and damage/trigger/deck boxes on the AYN Odin 3 (MrPurple T30). The tutorial's first frame uploads an RGBA4 texture (format 0x39) whose image was made in an invalid VkFormat, and the GPU dropped that whole submission, with the copies of the board's object records.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- Text and the ability labels: the game fills its COMPRESSIBLE textures in CPU-uncached pools with no flush. nx2android has a key for that (`tex_cpu_uncached`); here `tex_flush_upload` and `tex_dirty_upload` do that work, as for FINAL FANTASY TACTICS - The Ivalice Chronicles. If text is missing, look here first.
- Its `.lgx` files are read by the shader split's LCD1 reader, taken from nx2android too; not run on the game's files here.
