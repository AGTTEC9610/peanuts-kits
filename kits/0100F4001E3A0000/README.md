# Ys Memoire: The Oath in Felghana (`0100F4001E3A0000`)
<!-- games table row: sdk=15.3.2 | engine=Nihon Falcom -->

Base title ID `0100F4001E3A0000`, update 1.0.1 (`v65536`), SDK 15.3.2,
Nihon Falcom engine, NVN. Modules: `main`, `subsdk0` (NintendoSDK_movie), `sdk`.

## Status

Playable on Android in both 720p Handheld (`DM_OPMODE=0`) and 1080p Docked (`DM_OPMODE=1`, default) (tested 2026-12-19 on Retroid Pocket 6, Snapdragon 8 Gen 2 / Adreno 740, `Turnip-8Gen3-Peanuts-2648b2059f`): title screen, 1080p H.264 opening/event movies (`NintendoSDK_movie` via `c2.qti.avc.decoder`), Opus BGM/voice/SE audio (`nn::codec` `HardwareOpusDecoder` routed to `sdk` software `OpusDecoder`; 58,000 fullband packets decoded, 0 failed), saving/reloading (9 commits), and field/combat gameplay run at a locked 59.5-60.0 FPS (`interval 1`, 616-643 MiB RSS, 0 audio underruns) across 46,089 frames (~13 min).

## Tested on

- **Retroid Pocket 6** (Qualcomm Snapdragon 8 Gen 2, Adreno 740, `Turnip-8Gen3-Peanuts-2648b2059f`, Android 13): 720p Handheld (`DM_OPMODE=0`) and 1080p Docked (`DM_OPMODE=1`) both run at 59.5-60.0 FPS through opening movies, Redmont town, and field combat; Qualcomm system driver and Mac/iOS hosts not tested.

## Builds

- Update `1.0.1` (`v65536`): `main=109b5f2fd26e1a2b46ce8dff22a928f5`, `subsdk0=368f01d5cb42f06cd125dc739d036719`, `sdk=8618895246b420329b77746b960a66ab`.

## Files and shaders

The merged RomFS contains 9,591 files (2.84 GiB). All 36 shaders (14 pixel, 22 vertex, 22 variation pairs) are raw GLSLC compiler outputs (`0x19866891`) under `nx_shader/` and translate with zero failures (`spirv-val --target-env vulkan1.3`). `shader_files.tsv` lists the 37 `.shd` files for targeted splitting.

## Open

- Qualcomm system driver testing and deeper story progression.
