# SUPER ROBOT WARS X (`010026800E304000`)
<!-- games table row: sdk=6.4.2 | engine=Bandai Namco engine, CRIWARE | comment=Peanuts-only profile -->

Update 1.0.1 (v65536) over the base game, SDK 6.4.2. Bandai Namco engine with CRIWARE on NVN. Modules `main`, `subsdk0` (the SDK movie library) and `sdk`.

## Status

- Plays on Android through the title screen, CRI USM / H.264 cutscenes (`1920x1088` via `subsdk0` and `c2.qti.avc.decoder`), menus, auto-dialogue, tactical map, battle animations, DLC mounting, and transactional saves (`est005-ssbicn.bin`, `est005-stg-001/`, `est005-sys/`).
- Frame rate (Game owned): **60 fps** (median 16.8 ms, p95 18.7 ms, 10 game seconds take 10 s) on menus, dialogue, and tactical maps (`present_interval 1`), stepping down to **30 fps** (median 33.6 ms, `present_interval 2`, `main+0x6de2f0`) during battle animations as authored on Switch.
- Audio runs cleanly at 48 kHz with 0 underruns across 312,000+ callbacks.
- Memory peak: ~1.05 GB resident footprint (`2.00 GB` guest heap inside `2.25 GB` heap region).
- Known issue: finishing a battle after ~38 minutes of play triggers `SIGILL` at `sdk+0x2c6e00` (`lr=sdk+0x2d0d0c`, backtrace `main+0x626ea8 ...`), hitting an unimplemented `nnSdk-6_4_2-Release` function stub.

## Tested on

- **Retroid Pocket 6** (Snapdragon 8 Gen 2, Adreno 740, 12 GB RAM, Android 13 / SDK 33, Docked 1080p):
  - **Turnip 27.0.0-devel** (`peanuts-native-0.2.1-dev`, commit `6081e464ef24`): 38-minute run covering boot, cutscenes, dialogue, tactical map, battles, save/load, and DLC (42-43 C thermals; ended at end-of-battle `SIGILL` `sdk+0x2c6e00`).
  - **Qualcomm Adreno Vulkan Driver 512.676.53** (`0x802a4035`, system driver, commit `6081e464ef24`): 4.5-minute run (`15,882` frames) covering boot, menus, auto-dialogue, and map/battle transitions at 59.5 fps with 0 failed pipelines (`21` graphics pipelines).

## Builds

- `v65536` (`1.0.1`): `main=4873aa2e8514685ff1c15530aaabf65f`, `subsdk0=16577266bb9797abf6029f85025f6d35`, `sdk=184751379007f9c50fc96ba4d26a5dca` (66 shaders: 44 pixel, 22 vertex; 20 of 250 RomFS files in `shader_files.tsv`).

## Open

- End-of-battle `SIGILL` at `sdk+0x2c6e00` (`lr=sdk+0x2d0d0c`) in `nnSdk-6_4_2-Release` runtime HLE.
- Base `1.0.0` (`v0`) build IDs and iOS / macOS runtime validation.
