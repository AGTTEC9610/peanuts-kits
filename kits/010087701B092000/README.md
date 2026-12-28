# Persona 5 Tactica

The base title ID is `010087701B092000`. The Android profile targets update 1.1.0 (`v262144`), main build `b6333790be11542c03ff0ae1d550f34b`. The game uses Unity 2021.3.23f1 (IL2CPP) with NVN and Nintendo SDK 16.2.0. It loads `main`, `subsdk0` (NintendoSDK movie), and `sdk`.

## Status

Verified playable on Android with Turnip 27.0.0-R2 at both default 30 fps and selectable 60 fps (`1.00x` real-time pace), with on-device Direct NSP Prepare, software keyboard name entry (`swkbd`), live `60 -> 30 -> 60` switching, and active 3D tactical combat tested with zero graphical glitches.

## Tested on

- **AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, Android 13) - Turnip 27.0.0-R2 (`0x6863063`):**
  - On-device Direct NSP Prepare (base `v0` + update `v262144`, zero `.nup` copy): completed in `3 min 36 s` (`44,277` of `44,277` shaders, `0` missing).
  - First-boot shader prewarm compiled `18,987` shader parts cleanly (`0` failed, cached on disk).
  - 28-minute session (`86,700` logged frames, `> 13 min` active controllable tactical gameplay in Marie's Kingdom Battle 1: difficulty selection, `swkbd` protagonist naming, Cafe Leblanc opening, party movement, half-cover shields, Ranged Attack targeting/firing, camera rotation, Pause Menu, live `60 -> 30 -> 60` switching) with zero crashes and zero visual glitches.
  - SurfaceFlinger `--latency` at 60 fps (`fps_cap=60`, active camera/movement): `60.01 fps` (`33.26 s`, `1,997` frames, `p50=16.67 ms`, `p95=16.67 ms`, `p99=16.67 ms`, `max=16.67 ms`, `100.0%` 1x on `60.00 Hz` panel, `0` stalls > 100 ms).
  - SurfaceFlinger `--latency` at 30 fps (default, active camera/movement): `30.00 fps` (`33.16 s`, `996` frames, `p50=33.33 ms`, `p95=33.33 ms`, `p99=33.33 ms`, `max=33.33 ms`, `100.0%` 2x, `0` stalls > 100 ms).
  - 1.00x real-time game speed at 60 fps confirmed via paired 1.0 s camera rotation at 60 fps vs reverse 1.0 s rotation at 30 fps returning to the exact starting camera angle.
  - Pipelines / audio / memory: `292` graphics + `113` compute pipelines (`0` failed), `584,000` audio device callbacks (`0` underruns), peak footprint `3,512 MiB`, GPU busy `p50/p90 5.8/5.8 ms` (`recording-to-end p90 8.4 ms`) at 60 fps.
- **AYN Odin 2, Turnip 27.0.0-R2, 2026-12-11, app built from `dev` `63283eb60` with this profile:** base and update 1.1.0 imported and prepared by the app (`44,277` shaders, about 7 minutes), New Game on an empty save to control in Kingdom Battle 1 at 851 s, then Kingdom Battles 1 and 2, of which about 11 to 12 minutes moving and fighting. `29.99 fps` over 783 s at the 30 fps cap, longest gap 167 ms; 3.8 to 4.3 GB PSS; 4 underruns in 35 minutes; no crash. A/V sync was not measured (no sync lines in the log).
- **AYN Odin 2 (Snapdragon 8 Gen 2, Adreno 740, Android 13) - Qualcomm system driver (`1a285a84ae`):**
  - Booted cleanly to the full 3D Phantom Thieves castle title screen at `60.2 fps` (`300/300` frames on the grid, `0` dropped, `p99=16.67 ms`, `62` graphics + `40` compute pipelines, `0` failed, `1,570 MiB` footprint, zero visual glitches).

## Builds

- Update `1.1.0` (`v262144`): `main=b6333790be11542c03ff0ae1d550f34b`, `subsdk0=ff0149d0b5e882b87c2f06a981302b13`, `sdk=3053b22935e32ddf15ef81997603e5c2`.
- Full shader split: `44,277` shaders (`5,056` compute, `1` geometry, `19,612` pixel, `19,608` vertex; `18,987` variation pairs; `38,142` streaming, `6,124` data, `11` main).
- Targeted Fast Prepare (`DM_SPLIT_TARGETED=1`): matches full split byte-for-byte (`19.1 s` targeted vs `70.0 s` full on PC).

## Open

- No run yet of the `.pnk` made from this kit, and no smoke route (`smoke.tsv`): the recorded run is linked in the pull request that added the kit.
- Qualcomm system driver: title screen only, gameplay not run.
- Only update `1.1.0` (`v262144`) is profiled; base `1.0.0` is untested.
