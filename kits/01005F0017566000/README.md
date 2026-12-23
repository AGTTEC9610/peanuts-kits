# Shin chan: Me and the Professor on Summer Vacation -The Endless Seven-Day Journey- (`01005F0017566000`)
<!-- games table row: sdk=11.4.3 | engine=Unity 2019.4.24f1 IL2CPP, FMOD -->

## Status

Two Android runs on the head build, continuing the test app's save, reached the opening Earth intro and the station opening scene. One ran on the Qualcomm system driver and one on Turnip v26.3.0-R6-OneUI; each started from a fresh shader cache. Neither run showed a CRASH, a `[RED]` line, a missing shader or a visibly wrong picture in the scenes reached. The author also played manually on the same Tab S9+ (Turnip v26.3.0-R6-OneUI) for 13.7 minutes (24,600 frames) at a locked 30.0 fps with no dropped frames and no crash; GPU busy p50 was 4.3 ms per frame.

Display pacing (`present_interval display`, `fps_limit 60`, `fps_limit_max 60`, experimental): 60 fps by default, measured on the Tab S9+ on 2026-12-16; Game owned keeps the game's own 30 fps (present interval 2). The Turnip session report measured 30.0 fps average and 22 fps 1% low over 1 minute (2 stutters, SoC peak 58 C). The system-driver run ended before a session report was written; its 300-frame windows measured a 30 fps median (minimum 25.8 fps) over 0.8 minute. These windows include loading and opening sequences; they are not a gameplay measurement.

## Tested on

- Samsung Galaxy Tab S9+ (`SM-X810`, Snapdragon 8 Gen 2 / SM8550, Adreno 740, 12 GB, Android 16 / SDK 36), test app `dev.nxnative.android.peanutstest` built from commit `b8dbb623ac92` (log `DM_BUILD_COMMIT=b8dbb623ac92`, app version `0.1-bringup`), pack from base game `v0`.
- System driver: Qualcomm Technologies Inc. Adreno Vulkan Driver, driver build `3df4c357f0` (`I515341007c`, `1769513954`, Driver 676.1), Vulkan 1.3.128, driver ID 8. Fresh cache; `temp/01005F0017566000` was removed before the run. Evidence: `01005F0017566000-system-system.log` and `keys-system-system.keys`.
- Turnip v26.3.0-R6-OneUI: Mesa 26.3.0-devel (`git-a995eaeda4`), driver ID 18, Vulkan 1.4.363, conformance 1.4.6.1. Fresh cache; `temp/01005F0017566000` was removed before the run. Evidence: `01005F0017566000-turnip-oneui.log` and `keys-turnip-oneui.keys`.
- Both runs used the existing test-app save and advanced the opening with on-screen A. The logs show `PN_BUILD_ID=CD0C53533D6C8642A64D6BC08F01942A00000000000000000000000000000000`, the shared firmware font path, `[nvn]` frame counts and no `not in the shader library` line. An earlier head-build run (`1e888653f34c`) also passed the language selection, title screen and opening dialogue; its screenshots and logs remain in the work folder.

## Builds

| Version | Package | Display version | Main NSO build ID | Other modules |
|---|---|---|---|---|
| Base `v0` | `v0` | 1.0.0 | `cd0c53533d6c8642a64d6bc08f01942a` | `subsdk0=507f19d1240d09d00992248e8a0fd77e`, `sdk=2d369d9999e3e10e665106f840ffff9b` |

Only the base game was supplied; no update or add-on package is in the dump. The `sdk` build is fully rewritten with the two existing AddressRegionManager node-area cuts in `dm/tools/sdk_patches.tsv` (`+0x34e0c8` and `+0x34e164`), 1 GB to 62 MB. `main` and `subsdk0` have no cuts or fixups beyond the base rewriter.

## Frame rate

Display pacing: `present_interval display`, `fps_limit 60` (the default), `fps_limit_max 60`, `fps_limit_present 1` (experimental, as the game speed was not timed). The game asks for present interval 2 (its own 30 fps); `DM_FPS_TARGET=60` alone did not apply (no frame step and no engine limit the host writes), so the host paces presents on the display tick and the frame limiter holds the cap. Measured by the author on the Tab S9+ (120 Hz panel, Turnip v26.3.0-R6-OneUI) on 2026-12-16 with `DM_PRESENT_INTERVAL=display` and `DM_FPS_LIMIT` in `env-01005F0017566000.txt`, before the rows were added:

- 60 fps cap: 59.8-60.1 fps, 16.7 ms frame time, GPU busy p50 5.9 ms, GPU at 295/719 MHz, thermal headroom 0.59. The author reported smooth play, a 48 fps low with no visible stutter, and normal dialogue timing. A timed walk test for game speed was not measured.
- 120 fps cap (with `DM_PRESENT_HZ=120` and `DM_VSYNC_HZ=120`; without them the present tick stayed at 60 Hz and the rate held at 60): 119.5-120.2 fps, 8.3 ms frame time, GPU busy p50 4.0 ms, but the GPU clock floor sat at 100 % (719/719 MHz), thermal headroom rose to 0.78, and the author measured about 11 W. In one scripted dialogue the wait before the next line ran long while the idle animations kept playing, which the 60 fps run did not show; 120 is not offered until that is explained.

The bring-up runs below used the game's own 30 fps.

| Driver | Session report average / 1% low | Log median fps | Frame time p50 | Frame time p95 (median over 300-frame windows) | Slowest frame | Frame loop |
|---|---|---|---|---|---|---|
| System Qualcomm 676.1 | not written | 30 (minimum 25.8) | 33.33 ms | 34.38 ms | 163.04 ms (frame 8, 2.47 s) | 0.8 min |
| Turnip v26.3.0-R6-OneUI | 30.0 / 22 fps | 30 | 33.33 ms | 34.34 ms | 150.69 ms (frame 682, 25.06 s) | 1.0 min |

## Shaders and files

- RomFS: 1,113 files, 1.12 GB, including 1,092 UnityFS bundles; Unity 2019.4.24f1 IL2CPP on NVN with FMOD. The Unity shader objects and the 11 GLSLC outputs in `main` give **3,918 shaders**: 1,966 vertex, 1,931 pixel, 20 compute and 1 geometry. Sources: `data` 3,907, `main` 11; 20 compute answer rows and 9 variation pairs.
- The full split took 11.76 s and wrote `shader_files.tsv` (404 of 1,113 RomFS files hold shaders). The targeted split took 11.79 s; its `shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv` were byte-for-byte identical to the full split's and to the profile's.
- The Android shader library built from `split/pkg` holds 3,918 of 3,918 shaders (20/20 compute, 1/1 geometry, 1,931/1,931 pixel, 1,966/1,966 vertex). `modules 4458, every one valid for spirv-val --target-env vulkan1.3`; library 19.4 MB (62.9 MB of SPIR-V before compression); 163 vertex modules padded for their pixel partners. Pack: 143.6 MiB, 100.8 s on the first translation.

## Memory

The Windows heap check could not run, so the memory rows are still guesses:

- `mem_reserve 0x140000000`, `mem_alias 0x118000000`: the survey's values for this NPDM's virtual address memory (16 MB system resource, 39-bit address space); untested against a heap check.
- `app_pool 0x80000000` (2 GB): a guess for a Unity 2019.4 game on this SDK, because the default 3.21 GB pool leaves too little alias space. Not measured on this game.
- `mem_stack` is left at its 0x10000000 default; `sys_resource 0x1000000` and `address_space 39` are facts read from `main.npdm`.

Both drivers reached the frame loop with this layout; no memory error or crash was seen in the runs above. The log footprints (median / max) were 906 / 940 MiB on the system driver and 974 / 998 MiB on Turnip; these are not a measured profile value.

## Open

- The final bring-up runs reached the opening Earth intro and station opening scene; the author's manual session played 13.7 minutes past the opening. Saving and loading, later scenes and full gameplay remain untested.
- Frame-loop bring-up runs lasted 0.8 minute (system) and 1.0 minute (Turnip), including loading and opening sequences; the manual session ran 13.7 minutes on Turnip. A 10-minute gameplay Tier B run on the system driver and the target of a gameplay smoke route were not reached.
- The memory rows are unmeasured guesses (no heap check on Windows and no memory measurement). The profile keeps the game's old default gates (no `baseline` row); the current defaults were not checked.
- `smoke.tsv` was written from the manual system and Turnip runs and has not yet been replayed by `peanuts/scripts/device_smoke.py`.
- Turnip v26.3.0-R6-OneUI and the system driver were run; other Turnip builds and the other language options were not tested.
