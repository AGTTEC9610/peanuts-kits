# Taiko no Tatsujin: Drum 'n' Fun! (`01002C000B552000`)

Western release, update 1.4.12 (v2555904) over the base game, SDK 8.2.0 (the base program's content is built with SDK 4.5.0). Bandai Namco's NU library (`nu::`, NUS3 sound, Lumen layouts) on NVN. Modules `main` and `sdk`; the `sdk` build is one several other profiles have.

## Status

**Provisional.** Boots from a fresh save to the menus and into songs on Turnip. Run 5 is the kit in the released app; runs 1 to 4 were made with a test build of the app, before the profile was a kit. What they do not cover is in [Open](#open).

- **Run 5 (2026-12-25, Peanuts Native 0.2.3, the pack rebuilt on the phone from a `.pnk` of this kit, Turnip A22 TUNED v5, existing save, the unofficial add-on of [Tested on](#tested-on), resolution scale 0.75):** a session of 31 minutes, about ten songs by the log, six of them with a new record in the save. No crash, no red line, 0 failed pipelines. 98 of 107,666 frames dropped; 117 of 119 fps readings at 59 or more (the other two are the start); 119 frames over 34 ms, the longest 385 ms at the start. Footprint up to 2,209 MiB (the host's reading, not PSS). 4 audio underruns in 900,000 callbacks. The save was read back and written. The `.pnk` was a local 0.1.0 with the same `profile/` and `shaders/` files as 1.0.0; only `kit.toml` differs.

- **Run 1 (Turnip 26.3.0-devel, with the add-on of [Tested on](#tested-on)):** from a fresh save through the EULA, the Joy-Con notice, the title screen (`L + R`), mode select, character select (`DON-chan`, `KATSU-chan`, `Squid`, `Kirby`, and all 8 `NOV.` DLC characters unlocked) and into a song at `60.0 fps` (frame time p50 `16.64 ms`, GPU `0.8` to `1.0 ms`, `1,938 MiB` footprint, `0` failed pipelines, `0` dropped frames, `0` stubs). Needs `MountSaveDataReadOnly` on the title's own `program_id` ([peanuts-native#1653](https://github.com/igawa6/peanuts-native/pull/1653), in the app since 0.2.3), or the save is not read back and every character stays locked.
- **Run 2 (2026-12-12, Turnip 26.3.0-devel, same add-on, menus and the 2-player join screen only):** about 200 s, `58.1` to `60.2 fps` over 51 five-second readings (`60.0` in 26), GPU busy p50 `1.2 ms`, 25 audio underruns in 102,000 callbacks (5 of them at boot), no red line, no Vulkan error. The game disconnects every npad between its screens; a controller that reports its D-pad as a hat needs [peanuts-native#1652](https://github.com/igawa6/peanuts-native/pull/1652) (open) to connect again with the D-pad alone.
- **Run 3 (2026-12-12, Turnip 27.0.0-R2, same add-on, handheld mode (`DM_OPMODE=0`), existing save, no pipeline cache of this driver at the start but 4 pipeline keys of earlier runs prewarmed):** 30 minutes of play in one process, no crash, no red line, no Vulkan error, 0 failed pipelines. 107 of 107,683 frames dropped; frame time p50 16.65 ms, 132 frames over 34 ms, GPU busy p50 1.9 ms (median of the 5-second windows). Two 5-second readings under 59 fps after boot: one is the app put in the background for 4 s, the other a group of long frames (up to 86 ms) at 18:45. Total PSS of the game process, one `dumpsys meminfo` sample a minute: 2.64 to 2.77 GiB, level from the second minute on. 358 audio underruns in 900,000 callbacks (582 ms of padding in 30 minutes, spread evenly); the player heard no click or gap. The pack was prepared on 2026-12-03, not from the current chain.
- **Run 4 (2026-12-12, Turnip 27.0.0-R2, no add-on in the game's folder, the profile's docked start (no `DM_OPMODE`), fresh save, 4 pipeline keys of earlier runs prewarmed):** about 14 minutes, 49,500 frames: the title, both agreements, the menus and part of a song on Normal, left in its pause menu. No crash, no Vulkan error, 0 failed pipelines; the red lines are the one that says the add-on the pack names is missing and one about a refused test switch. 13 of 49,488 frames dropped; 164 of 165 five-second readings at 59 fps or more (lowest 57.9); frame time p50 16.66 ms; 204 audio underruns in 412,000 callbacks.
- **Smoke route (2026-12-12, same setup as run 4):** the presses of [`smoke.tsv`](profile/smoke.tsv), sent with `DM_KEYS` from an empty save, reached the song's notes in 2 of 2 runs of 240 s, past frame 14,100 each, at 60.0 fps over the song with no frame dropped. Played by hand over adb, not with `device_smoke.py run`, and not on a Mac.

## Tested on

- Retroid Pocket G2: Adreno 735, 8 GB, Android 15.
- Turnip A22 TUNED v5 (Mesa 27.0.0-devel `git-2b375c25fc`, driver ID 18, Vulkan 1.4.368): run 5.
- Turnip 27.0.0-R2 (Mesa 27.0.0-devel `git-2648b2059f`, driver ID 18, Vulkan 1.4.367): runs 3 and 4 and the smoke route.
- Turnip: PurpleVK 26.3.0-devel (`git-62ac221a33`, driver ID 18, Vulkan 1.4.359), through `DM_VK_DRIVER`: runs 1 and 2. The Qualcomm system driver was not tried.
- Runs 1 to 3 and 5 had add-on `01002C000B553099` (add-on 153) loaded. It is a custom, unofficial add-on, not one of the game's own DLC. Run 4 and the smoke route ran without it (the pack still names it). Official DLC was not tried.

## Builds

| Module | Build ID |
|---|---|
| `main` | `138a063437cb14abf8bc5a5470565bfa` |
| `sdk` | `3ae34e689d7a35f13cbf42bfd672af8b` |

Update 1.4.12, `v2555904`; the profile's `build`, `package` and `shader_versions` rows all say `v2555904`.

## What it needs

| Setting | Where | Why |
|---|---|---|
| `mem_reserve 0x140000000`, `mem_alias 0x108000000` | [`game.tsv`](profile/game.tsv) | the heap `nninitStartup` sets, see `game.tsv`'s Memory comment. `nu::` takes address regions and commits pages as it goes (`main+0x5f88f0`) |
| `sys_resource 0x1000000` | `game.tsv` | the NPDM declares 16 MB of system resource |

`app_pool` and `mem_stack` are the defaults.

## Files and shaders

- RomFS: 17,590 files, 4.50 GB, under `Data/NX`.
- 36 shaders (14 vertex, 17 pixel, 5 compute), whole GLSLC outputs: 20 in `main`, 10 in `taikoShaderList.nushdb`, 6 in `lumenShaderList.nushdb` (loose SSBH databases).
- `shader_files.tsv` from a full split with `DM_SPLIT_FILES` (7.7 s on a Mac): those two `.nushdb` files. A targeted split (`DM_SPLIT_TARGETED=1`) reads 2 of the 17,590 RomFS files in 0.9 s and writes `shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv` byte for byte as the full split does.

## Audio

`main` imports `HardwareOpusDecoder`'s constructor, which the host binds to the software class (`hle_codec.c`), and plays through `nn::audio`'s audio output. The player reports that hits and music stay in sync as on a Switch (judged by ear and hand on the Retroid Pocket G2, not measured); the underruns of run 3 were not audible.

## Android

- The profile starts docked. Touch (handheld only, as on the Switch) should come from Game settings › Picture › **Console mode** › Handheld, which passes `DM_OPMODE=0` (`ScreenMode.java`); not yet tried on a device. Run 1 used `DM_OPMODE=0` in an env file.
- Its Joy-Con motion mode needs a gyroscope the Retroid's controller does not expose to Android.

## Open

- A run of the released 1.0.0 `.pnk` itself (run 5 used the same files as a local 0.1.0), and one with this kit and no add-on.
- Fps from SurfaceFlinger.
- A long run in docked mode, and one from an empty `temp/01002C000B552000` folder, with its `vk_pipelines.keys`.
- The cause of the short audio underruns of runs 2 to 4 (run 5 had 4).
- The Qualcomm system driver.
- The smoke route on a Mac, and through `device_smoke.py run`.
- The Console mode row for touch, on a device.
- The prewarm list (`pso_manifest.tsv`) is empty.
