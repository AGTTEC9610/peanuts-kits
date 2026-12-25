# Shantae: Half-Genie Hero (`0100AE0003424000`)
<!-- games table row: sdk=1.4.0 | engine=WayForward's engine -->

Update 1.0.5 (`v327680`) over the base game, SDK 1.4.0. WayForward engine on NVN. Modules `main`, `subsdk0`, `subsdk1`, `subsdk3` (the SDK movie library), and `sdk`.

## Status

- Plays on Android through the title screen, H.264/AAC cutscenes (`1280x720` via `subsdk3` and `c2.qti.avc.decoder`), menus, Scuttle Town hub, platforming stages, all 3 DLC expansions (`0100AE0003425001`--`003`), suspend/resume lifecycle, and atomic saves (`data0.sav`).
- Frame rate (Game owned): **60 fps** (`59.5`--`60.0 fps` on `59.50 Hz` panel, `present_interval 1`) at 1080p.
- Audio runs cleanly at 48 kHz with 0 underruns across 328,000+ callbacks.
- Memory peak: `837 MiB` resident footprint (`2.62 GB` guest heap inside `2.75 GB` heap region).
- All 786 Vulkan shaders compile cleanly with 0 failed pipelines (`134` graphics pipelines built in-session).

## Tested on

- **Retroid Pocket 6** (Snapdragon 8 Gen 2, Adreno 740, 12 GB RAM, Android 13 / SDK 33, Docked 1080p, `sgsr1`):
  - **Turnip-8Gen3-Peanuts-2648b2059f** (`Mesa 27.0.0-devel git-2648b2059f`, Vulkan `1.4.367`, `peanuts-native-0.2.1-dev`, commit `f11daab14a91`): 21.2-minute run (`73,500+` frames) covering boot, intro movies, gameplay, suspend/resume, 6 atomic save commits, and all 3 DLC expansions (`0100AE0003425001`--`003`) with 0 crashes.
  - **Turnip 27.0.0-R2** (`Mesa 27.0.0-devel git-2648b2059f`, Vulkan `1.4.367`, `peanuts-native-0.2.1-dev`, commit `f11daab14a91`): 18.8-minute run (`65,100` frames) covering boot, intro movies, gameplay, and 8 atomic save commits with 0 crashes.

## Builds

- `v327680` (`1.0.5`): `main=b1a687ee102974e59a64c59713f4a164`, `subsdk0=85f01562f5fa8aa1cee70809786b6e5f`, `subsdk1=975b303e6d97d7515c192c3c58c0a144`, `subsdk3=0b6bd1e9e81dfb72e744e26603025b7a`, `sdk=46882af30774194a1c436e2a5cd3d909` (786 shaders in `_wfshaders.pak` and `main`).

## Open

- Base `1.0.0` (`v0`) build IDs, Qualcomm system driver validation, and iOS / macOS runtime validation.
