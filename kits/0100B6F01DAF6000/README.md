# Cardfight!! Vanguard Dear Days 2 (`0100B6F01DAF6000`)

## Status

- Lancarse's own engine, Nintendo SDK 17.5.3, NVN.
- Builds: 1.7.2 (`v1441792`). The preparation takes these versions only.
- Not run on a device in this app yet: only the profile checks passed.

## Patches

- frame limiter and resource loader sleep instead of yielding: the update thread's frame limiter yields without end and the resource loader looks at its empty queue every 1 ms, which kept a big core busy for the whole session on an AYN Odin 2; they now sleep until the next frame is due and 4 ms.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- Text and the ability labels: the game fills its COMPRESSIBLE textures in CPU-uncached pools with no flush. nx2android has a key for that (`tex_cpu_uncached`); here `tex_flush_upload` and `tex_dirty_upload` do that work, as for FINAL FANTASY TACTICS - The Ivalice Chronicles. If text is missing, look here first.
- Its `.lgx` files are read by the shader split's LCD1 reader, taken from nx2android too; not run on the game's files here.
