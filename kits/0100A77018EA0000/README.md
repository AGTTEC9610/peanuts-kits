# Dragon Quest Monsters: The Dark Prince

Unity **2020.3.32f1**, Nintendo SDK 13.3.5, 64-bit (the NPDM declares AArch64), rendering with **NVN**. Base game only, display version 1.0.0.

## Status

**Playable in Rosehill cabin and village at an average 30.00 fps on AYN Thor**, with the host native-wait pause fix (#1214, now on `dev`) and the raised 16 GiB alias region (`mem_alias 0x400000000`). The runs below used our #1214 branch as of 2026-11-30, not the form that landed on `dev` (0f686644d changed when a native wait counts as paused).

Dual-driver AYN Thor runs (2026-11-30, Snapdragon 8 Gen 2 / Adreno 740, 11.0 GiB RAM, Android 13 SDK 33; build combining `dev` + #1214 + this profile; base `v0` imported and prepared on the device in **9m 50.5s / 590.5 s** across 1,990 files / 35,020 shaders; fresh pipeline cache per driver):

- **Turnip 27.0.0-R2:** 11.0 min uninterrupted SurfaceFlinger gameplay capture (19,747 presents, 0 gaps) across logos, language select, title screen, New Game, `swkbd` name entry, cutscenes, Rosehill cabin and village. Average **30.00 fps**, not locked (15 s median 30.0 / min 30.0; frame intervals p50 33.94 ms, p95 42.42 ms, p99 42.43 ms, max 50.9 ms; 6.81% over 34 ms: on the 120 Hz panel 33.94 ms is 4 refreshes and 42.42 ms is 5, so about 1 frame in 15 is held one refresh long). Shader prep took 29.5 s (17,482 programs, 0 failed). Peak `VmHWM` **3,068,216 kB** (2,996 MiB). Exercised 25+ `oe` focus notifications, a live Docked/Handheld opmode switch (`oe` notification 31), Android Home/background to foreground resume across 88 threads, and autosave creation (`SaveData`, `Psaro / Rosehill / 0:08:13`). 0 thread-suspension stalls, 0 crashes.
- **Qualcomm system driver (`69e13475cb`):** 10.5 min uninterrupted SurfaceFlinger gameplay capture (18,906 presents, 0 gaps) after reloading the autosave created on Turnip (`Continue -> Load Game`). Average **30.00 fps**, not locked (15 s median 30.0 / min 30.0; frame intervals p50 33.94 ms, p95 42.42 ms, p99 42.43 ms, max 50.9 ms; 11.25% over 34 ms, about 1 frame in 9 held one refresh long). Inline/async shader compile (138 graphics + 3 compute). Peak `VmHWM` **2,116,780 kB** (2,067 MiB). 0 thread-suspension stalls, 0 crashes.

Note on the cabin bed-spawn flash: a brief 1-frame yellow wash when first moving away from the bed spawn was traced to the 3rd-person camera clipping through the lit golden brazier/torch standing directly behind the spawn point (reproduced identically with `DM_VK_PSO_ASYNC=0`; outdoor Rosehill village captures showed 0 rendering flicker bounces).

## Tested on

| Phone | Chip / GPU | Android | Driver | Runtime | Result |
|---|---|---|---|---|---|
| AYN Thor | Snapdragon 8 Gen 2 / Adreno 740 | 13 | Turnip 27.0.0-R2 | `dev` + #1214 + this profile (`mem_alias 0x400000000`) | 11.0 min gameplay, average 30.00 fps, peak `VmHWM` 2,996 MiB, Home/resume + opmode switch + autosave OK |
| AYN Thor | Snapdragon 8 Gen 2 / Adreno 740 | 13 | Qualcomm system (`69e13475cb`) | `dev` + #1214 + this profile (`mem_alias 0x400000000`) | 10.5 min gameplay, average 30.00 fps, peak `VmHWM` 2,067 MiB, autosave reload OK |
| AYN Thor | Snapdragon 8 Gen 2 / Adreno 740 | 13 | Turnip 27.0.0-R2 | `dev` `63283eb60` + this profile, 2026-12-11 | base imported and prepared by the app (6 min 39 s), New Game to control at 1,063 s, about 36 minutes of play in control (29 moving around the Plains, 7 in about 14 battles), 29.35 fps over 3,054 s, p99 42.45 ms, PSS 3.57 GB, no crash |

## Builds

The base application is `0100A77018EA0000`, CNMT version `0`, display version **1.0.0**. On-device Prepare on AYN Thor completed in **9m 50.5s** (590.5 s) across 1,990 files / 35,020 shaders. The module build IDs are:

| Module | Build ID |
|---|---|
| `rtld` | `567cdd4c5251494c5cd70822e3ccc740` |
| `main` | `221c19c45e821e7ce155f734e979a800` |
| `subsdk0` | `d0f13015e5badf2243d60a2bc9b978dd` |
| `sdk` | `3644a6760469451cabc99f00c540acc2` |

The SDK module identifies Nintendo SDK 13.3.5.

## Memory

With the provisional generated layout (`mem_reserve 0x140000000`, `mem_alias 0x118000000` = 4.38 GiB), the game booted past startup, mounted RomFS and save data, initialized NVN, and rendered 100 frames before `Loading.PreloadManager` crashed deterministically (`CRASH sig=11 addr=0x1fffe0 pc=main+0xed32b8`, `x0=0`, `x8=0x200000`) as alias VA usage reached `+4.26 GiB` of `4.38 GiB`.

Raising the alias region to 16 GiB (`mem_alias 0x400000000`, `mem_reserve 0x440000000`, matching `01000EA014150000`) eliminated the crash. Measured with `DM_REGIONS` across a 29-minute Turnip 27.0.0-R2 session:

- **327 regions**, **`max_end = 0x1a123f000` (6.52 GiB VA span)**
- **`total_mapped = 0x8242f000` (2.04 GiB physical)** within the 3.21 GiB `app_pool` (`0xCD500000`)
- Peak RSS (`VmHWM`): **2,996 MiB** (3,068,216 kB) on Turnip 27.0.0-R2; **2,067 MiB** (2,116,780 kB) on Qualcomm system driver (`69e13475cb`).

## Shaders

`Data/globalgamemanagers` and the extensionless UnityFS shader bundles report Unity 2020.3.32f1. For example, `Data/StreamingAssets/AB/2d/shader` holds a serialized file with two Shader objects (class 48) of type hash `a30e3dcf6c6d25153d6f64e5e41caf4e`, the Unity 2020.3 layout `unityfs.py` already reads; no new reader or title-specific decoder is needed.

The reader consumed all 131 Shader objects in the 2D, character and effects shader bundles to their declared ends (2, 42 and 87 objects). Those three bundles hold 2,225 serialized subprogram records before deduplication; this is not a runtime coverage count.

The full base-game split found **35,020 unique shader keys**: 17,479 vertex, 17,483 pixel, 2 geometry and 56 compute. Of these, 35,009 first appeared in `Data/` and 11 in `main`. The split recorded 17,482 vertex/pixel pairs and found shaders in 1,990 RomFS files, listed in `shader_files.tsv`.

## Open

- **Qualcomm's driver on current `dev`.** Its only run used the #1214 branch, not the form that landed. Turnip was run again on `dev` (Tested on, 2026-12-11).
- **Sound sync.** The game's log has no sync lines and nobody listened, so A/V sync is not measured.
- **The kit file.** No run yet of the `.pnk` made from this kit, and no smoke route (`smoke.tsv`): the recorded run is linked in the pull request that added the kit.
- **Fast Prepare full-vs-targeted comparison on `dev`.** `shader_files.tsv` and the tables come from the full split of 2026-11-21. A full split with `dev`'s `shader_split.py` and `DM_SPLIT_FILES`, then a targeted split (`DM_SPLIT_TARGETED=1`) into a separate folder with the four tables compared, is still to do.
- **Handheld mode.** Only exercised via the live Docked/Handheld opmode toggle; a full handheld-mode gameplay session has not been run yet.
- **Frame rate.** Gameplay averaged 30.00 fps with frames held one refresh long (see Status); whether the game's own interval or the host's pacing holds them is not checked, and higher frame-rate caps/patches have not been investigated.
- **Only the base 1.0.0** is in the profile; no update was looked at.
