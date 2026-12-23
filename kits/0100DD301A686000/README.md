<!-- PEANUTS: Android profile for LOLLIPOP CHAINSAW RePOP. -->
# LOLLIPOP CHAINSAW RePOP

The base title ID is `0100DD301A686000`. The Android profile targets the base game (`v0`, display version 1.0.0), main build `c40c13800dac7038bb5d994950dd8483`. The game uses Unreal Engine 5.3.1 with NVN and Chaos physics. It loads `main`, `subsdk0` (movie) and `sdk`.

## Status

Boots and plays on a POCO F7 with Turnip Gen8 V39 (2026-12-15). The title and menus hold 30 fps (33.3 ms frames, about 5.5 ms of GPU). Prologue gameplay is CPU-bound: about 17-18 fps at the 30 fps cap with default settings (55-60 ms frames, 13-14 ms of GPU). With Use fast cores and frame generation on, the same area ran at 27 fps of game frames presented as 54. Portuguese subtitles and voices work.

A clean 10 min 20 s session without mods (a clip of it and its log are attached to the pull request) went from boot through Game Start into the first stage's gameplay (school street, parking lot, rescue-classmate and kill-zombie objectives), ending at frame 13597 with no crash or error; the player backgrounded the game. With frame generation and background pipelines on, the log's median was 20.9 game fps presented as 39.9, GPU busy p50 11.4 ms; the overlay showed 84-99 C, so heat in fast action is the open risk.

Frame rate: the profile offers only the game's own 30 fps cap, measured above. No 60 fps cap is offered: it was not measured and the game does not hold 30 in gameplay on this phone yet. Game speed against real time was not measured.

## Tested on

- POCO F7 (Snapdragon 8s Gen 4, Adreno 825, 12 GB RAM, Android 15), Turnip Gen8 V39: built from the base dump in the app (targeted split matched the profile tables), reached the title, menus and prologue gameplay, played past the opening scene. Memory about 9.3 of 11.0 GB total, game about 1.7-2.3 GB.
- Same phone and driver, clean session without mods, 10 min 20 s session, clip and log attached (build `c40c13800dac7038bb5d994950dd8483`): boot, Game Start, first-stage gameplay past the opening scene, no crash. Frame generation and background pipelines were on; median 20.9 game fps presented as 39.9.
- The Qualcomm system driver was not run.

## Builds

- `v0` / 1.0.0 (base game): main `c40c13800dac7038bb5d994950dd8483`, subsdk0 `ff0149d0b5e882b87c2f06a981302b130`, sdk `3053b22935e32ddf15ef81997603e5c2`. This is the package build; the shader tables were split from it.

## Open

- Later chapters and the whole game were not played; only the prologue area.
- Online modes were not checked; the game is played offline.
- The Qualcomm system driver was not run.
- Game speed against real time (10 game seconds in 10 s) was not measured.
- The Android smoke route was written from the session clip and log; the harness has not run it yet.
- Heat: 84-99 C on the overlay during the 10 min 20 s clean session on the POCO F7 (thermal status stayed green, headroom 0.83); sustained performance over a longer session is unverified.

## Memory

The NPDM declares 80 MiB of system resource. The profile uses the Unreal 5.3 Android memory partition of Demon Slayer 2 (UE 5.3.2, IoStore), which ran this game without a low-memory kill.

## Shaders

Global shaders in the Unreal pak and material shaders inline in the IoStore export bundles under `lollipop/Content/Paks` (`pakchunk0-Switch.utoc`/`.ucas` plus `.pak`, `global.utoc`/`.ucas`), read by the split with the existing Oodle worker, as Demon Slayer 2. The split found 13,074 shaders (991 vertex, 11,536 pixel, 547 compute). The on-device targeted split of the same dump produced the same tables; the profile's `shader_files.tsv` lists the RomFS files it reads.
