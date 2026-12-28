# Rayman Legends: Definitive Edition (`01005FF002E2A000`)

Base game with update 1.2 (v131072), SDK 1.3.1. Ubisoft's UbiArt Framework on NVN. Modules `main`, `subsdk0` (the SDK's NVN), `subsdk1` (`nn::sf`), `subsdk2` (libcurl), `subsdk3` (the SDK's movie library) and `sdk`.

The profile is upstream nxnative's ([PR #1540](https://github.com/seedds/nxnative/pull/1540)), where the game plays on the Mac (title, intro movie, first level, with sound). Those observations are upstream's.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | [`game.tsv`](game.tsv) | upstream's layout: `main` sets a heap of at most the pool − 64 MB |
| `sys_resource 0x0` | `game.tsv` | the NPDM declares no system resource |
| `modules main subsdk0 subsdk1 subsdk2 subsdk3 sdk` | `game.tsv` | every module `main` imports from; `subsdk3` plays the movies (`video/*.mp4`) |

## Files and shaders

- RomFS: 17 files, 2.90 GB. Three IPK archives (`bundle_nn.ipk` is 2.6 GB), nine movies in `video/`, one localisation file.
- 5,893 shaders (pixel 5,276, vertex 617), all in `bundle_nn.ipk`'s `enginedata/shaders/compiled/nx/` (`renderpct`, `afterfx`, `font`, `movie`): whole GLSLC outputs in zlib `.fxb` entries (GLSLC outputs in UbiArt IPK archives, `docs/reference/shaders.md`). The split here gives the key count upstream reports.

## Audio

- SDK 1.3.1 has no audio renderer in the process; the host serves `audren:u` ([An SDK with no renderer of its own](../../../docs/reference/audio.md#an-sdk-with-no-renderer-of-its-own)).
- The game calls `HardwareOpusDecoder`'s members by name (A hardware Opus class's members called directly, `docs/reference/audio.md`).

## Android

Tested on a Retroid Pocket G2 (8 GB, Android 15):
- On a test build of Peanuts Native (`0.1.11-dev` generic host `libnxhost.so`) with Turnip 26.3.0-devel (`PurpleVK`, driver ID 18, `DM_VK_DRIVER`): booted through the controller applet, UbiArt logo, intro movie (`subsdk3`, `audren:u`, and Opus decoding) and title screen at `60.0 fps` (`0.3-2.4 ms` GPU, `1,553 MiB` footprint, `0` failed pipelines, `0` stubs).
- On the earlier three Banana Native bring-up runs (2026-12-02, Qualcomm system driver, Turnip, Qualcomm again):

Qualcomm's driver (driver ID 8, 512.762.31):
- From a fresh save: the title, the autosave notice, the intro movie, the prologue and the first level; about 3 minutes at 60 fps. In the first level GPU busy 6 to 7 ms a frame, about 200 draws.
- Memory: 1.45 GB resident at most, 1.2 to 1.3 GB in the first level. Android did not stop the game.
- The log's only `[RED]` line is `nvnDeviceWaitForError` looked up by name, twice at boot, as upstream reports. No shader was missing from the library.
- Sound: the renderer service and the movies' `AudioOut` run; a few underruns at the start of each output (4, 44 and 15 callbacks), none afterwards. The player reported good sound by ear.
- Parts of the picture are missing (third run): the title's sky and parts of its logo (from one screenshot to the next), and in the main gallery a strip of the floor and a piece of the curtain, all black. Turnip draws the same places right. The first world's gallery and the start of the first level showed none of it in one screenshot each. Cause not looked into.
- The first frame comes after about 9 s; 24 long frames in the run, the others 16 to 146 ms.

Turnip (driver ID 18, PurpleVK 26.3.0-devel git-62ac221a33, `DM_VK_DRIVER`):
- From the save of the first run: the title, the main gallery, the first world's gallery and the start of its first level, drawn right in the screenshots taken; about 6 minutes at 60 fps. GPU busy 4.5 ms a frame at the title, 4.5 to 5.9 ms in the galleries, 6 to 8 ms in the first level.
- Memory: 1.84 GB resident at most in the log, against 1.31 GB in the log of the Qualcomm run; about 550 MB of it is the driver's mapped memory, which Qualcomm's driver does not show there (5 MB).
- The same two `[RED]` lines, no others. Underruns at the start only (3 and 28 callbacks). Sound by ear not reported for this run.

Not checked: the levels past the first one, the later worlds, several players, the touch levels, the online challenges, a game left running for long.

## Open

- Missing parts of the picture with Qualcomm's driver (Android above).
- Upstream, with an earlier build, skipping the intro movie (Plus, then A) once left a grey screen that took no input.
- The prewarm list (`pso_manifest.tsv`) is empty.
