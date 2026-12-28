# Super Mario Party (`010036B0034E4000`)
<!-- games table row: sdk=9.4.0 | engine=NintendoWare Bezel Engine 1.21.1 -->

Update 1.1.0 (`v131072`), SDK 9.4.0. NintendoWare Bezel Engine 1.21.1 on NVN, by NDcube. Modules `main`, `subsdk0` (GLSLC), `subsdk1` (NintendoSDK_movie) and `sdk`; the minigames are 20 NROs (`nro/NX_Master/*.nro`, one NRR) that the game loads with `ro::LoadModule`.

## Status

- **Played on a Galaxy Tab S9+ (Snapdragon 8 Gen 2, 12 GB) on 2026-12-25**, from the `.pnk` packed from this folder, in a current-dev test build. It plays; textures occasionally arrive late, so a model shows black first and its textures pop in after. Frame times and memory peak were not measured.
- **Needs the hid vibration-session fix in Peanuts Native first.** Without it the game crashes at start-up on both drivers: it calls `nn::hid::EndForcedVibrationSession` unconditionally, the sdk wrapper opens the hid service, and the host does not serve it (`CRASH sig=11 addr=0 pc=sdk+0x3526bc`). With `Begin/EndForcedVibrationSession`, `detail::Begin/EndPermitVibrationSession`, `detail::EnqueueVibrationValue` and `detail::FlushEnqueuedVibrationValues` taken over in `hle_hid.c`, the same kit starts and plays. That fix is a separate Peanuts Native pull request; this kit does not work on a build without it.
- The profile is still provisional: memory rows and `depth_mode zero` are guesses from Mario Party Superstars (same engine family, Bezel 1.55, SDK 11.4.3), marked as guesses in `game.tsv`.
- Survey (2026-12-25, from the user's own dump): 64-bit, 39-bit address space, no system resource in the NPDM. RomFS 737 files, 2.74 GB: 458 Bezel Engine archives (`.bea`, 2.35 GB), 257 `.bfstm` streams, 20 NROs with their NRR.
- Shader split: 11,198 shaders (4,282 vertex, 6,858 pixel, 58 compute; sources archive 10,624, other 532, main 42), 39,109 variation pairs. One `[RED]` line: `main` holds 3 GLSL sources and imports `glslcCompile`, with no captured GLSLC outputs, so shaders the game compiles at run time would have no translation; none was seen in the play above.

## Open

- Many minigames use single Joy-Con motion controls; how far a tablet with an Xbox controller gets is not fully checked yet.
- Only the 1.1.0 build (`v131072`) is registered.
