# Red Dead Redemption (`01007820196A6000`)
<!-- games table row: build=v458752 | sdk=15.3.2 | engine=Rockstar RAGE | comment=PEANUTS: Peanuts-only profile -->

Update v458752, SDK 15.3.2 (`nnSdk-15_3_2`, `NintendoSDK_NVN-15_3_2`), NVN. Rockstar's RAGE with the Switch port's own layer. Modules `main` and `sdk`. The update package holds the whole game: its ExeFS and the complete RomFS (138 files, 11.24 GB), so the base game's files are not read.

## Status

Boots, plays the opening and reaches player control on Turnip and on Qualcomm's own driver (with push descriptors off there, below). Device results: see [Tested on](#tested-on).

## Tested on

- AYN Thor (Adreno 740), game 1.0.7 (base v0 + update v458752, imported from NSZ and prepared in the app), Docked, 1x, SGSR 1, frame cap 60, 2026-12-03.
  - Turnip 27.0.0-R2 (Vulkan 1.4.367): language screen, EULA, title, new game, the opening cutscenes, then about 11 minutes of play in Armadillo (walking, running,
    vaulting, the first mission). 30.0 fps (the game's cap) walking and running, longest frame 42.4 ms (SurfaceFlinger); peak resident memory 1.65 GB, total PSS
    2.07 GB. Sound: no underruns in play (a few during the boot logos), the sound's lead stayed within -25 to -103 ms of the frames.
  - Qualcomm's driver (512.676, build 69e13475cb), with `push_desc_qcom_old off`: the whole opening, then about 11 minutes of play in Armadillo (walking,
    running, the saloon objective, mounting and riding the horse). 30.0 fps walking and running, longest frame 42.4 ms (SurfaceFlinger); peak resident memory
    1.64 GB, total PSS 2.04 GB. Sound: no underruns in play, the sound's lead within -93 to +20 ms of the frames (mean -25 ms).
    With push descriptors on, the opening crashed at the station clock in 6 of 6 starts.
- AYN Thor, the 60 fps rows ([Frame rate](#frame-rate)), with #1738 and an earlier form of the audio follower change (#1945: no frames counted at all), Turnip 27.0.0-R2, imported from NSZ and prepared in the
  app, a new game on Normal, 2026-12-05. At the 60 limit: 18.2 minutes on foot around Armadillo (the station, the saloon, the corrals), presented median 57.9 fps,
  10th percentile 54.0, lowest 45.6 (the device at 91-97 C, CPU capped at 50-55 %). At the 30 limit (the panel): 12.3 minutes around the corrals and barns,
  median 29.7 fps. Game time against real time (the `TIME` counter read twice, 30 s apart): 0.994 at 60, 1.004 at 30. Sound: tempo 1.000 throughout, no
  underruns in play at either limit (58 over the load and the opening cutscene at 60).
- AYN Thor, the 60 fps rows with `audio_clock own` as it landed (#1945), Turnip 27.0.0-R2, `dev` `63283eb60` with this profile, imported and prepared in the app, 2026-12-11: a new game on
  Normal, about 31 minutes of play in and around Armadillo at the 60 limit (on foot, on horseback, shooting). Median 58.9 fps, 10th percentile 55.4, lowest 51.2; frame time median
  16.98 ms, p99 25.48 ms, longest 42.5 ms. Game time against real time: median 1.001. The sound sat about 60 ms behind the picture without drifting, one underrun in play. No crash.

## Push descriptors on Qualcomm's driver before 512.800

`push_desc_qcom_old off` (game.tsv): with push descriptors the driver's `vkResetCommandBuffer` faults (`SIGSEGV` at `0x02000000000000f0`, scudo `deallocate`) at the
same shot of the opening (Armadillo station, the platform clock), about 3 minutes in. The pointer it frees comes from the driver's own per-command-buffer state
and is not a heap pointer, so that state was overwritten inside the driver. It does not depend on the host's recording: it crashed the same way with
`DM_VK_PUSH_DELTA=0` (whole pushes only), `DM_VK_ENC=0` (no encoder thread), `DM_VK_CHUNK=0 DM_VK_CHUNK_PASS=0` (one command buffer per submission), and under the
Khronos validation layer, which reported no lifetime, in-use or threading error. With `DM_VK_PUSH_DESC=0` or the profile key it plays past the shot and on.
Turnip runs the same shot with push descriptors. The key changes nothing on Turnip or on Qualcomm 512.800 and later (peanuts-docs/reference/rendering.md).

## Frame rate

The Switch release runs at 30 fps. Android offers Game owned, 30 and 60 (`fps_modes 30,60`), 60 by default (`fps_limit 60`).

- **The game steps by measured time.** RAGE's `TIME::Update` (`main+0x1b4190`, the object at `main+0x4daa42b8`, vtable slot 3) takes the system tick delta since
  the last frame (ticks × 1/19.2 MHz), times the time scale, clamped to 0.0001-0.1 s, into the frame's seconds (`main+0x4daa42c0`, 334 load sites), and adds
  that to the game time (`main+0x4daa42f4`, 1,088 load sites). Its fixed-step branch (1/60 s) needs flags at `+0x6a` / `+0x6c` that only the constructor and the start-up clear; a
  second fixed 1/60 s (`main+0xc1a3e0`) follows a command-line parameter that a retail start does not pass. Physics (`main+0x1402634`) splits the frame's seconds
  into 2 substeps and picks its level 2-6 from the measured step (thresholds `main+0x189dd80`), so it follows the frame rate too.
- **The cap is `rage::grcDevice::sm_FrameLock`** (`main+0x20dba20`). `main+0xbd9618` sets it at start: 2, or 0 with the `-novsync` parameter. The NVN device's
  config takes it as the window's present interval (`main+0xbd9c88`, set by `main+0x38ea0`: the host logs `the game sets present interval 1 → 2`). The engine also
  keeps its own 60 fps path on it, each reader telling 2 from the rest: dynamic resolution's GPU target (`main+0x1396454`: 15.71 ms instead of 31.42 ms), a frame-time
  scale (`main+0xc1a23c`: 16.73 ms instead of 33.46 ms), Scaleform's UI sync (`main+0x4127e0`, "Flash/UI sync changed"), the scripts' `fs_GetIs30FPS`
  (`main+0x44454c`), and two more (`main+0xaeec8c`, `main+0x12c9680`).
- **The row** `fpslocker … vsync_u32 @0x20dba20` writes 60 / the cap there every frame (1 at 60, 2 at 30, the game's own value), after the game's one write at start;
  `present_interval display` lets the host pace presents at the cap instead of the window's interval 2. From masagrator's FPSLocker Warehouse config for this
  build (`patches/01007820196A6000/37531419DA7654EC.yaml`, "1.0.4-1.0.7", ALL_FPS). Its other part, a hook on the dynamic-resolution target
  (`main+0x139647c`, 0.94248 × the frame time), is left out: at 30 and 60 it gives the targets the game computes itself.
- 20 fps is not offered: `sm_FrameLock` 3 is not 2, so every reader would take its 60 fps path. Game owned writes nothing.
- **What still counts frames.** Of the 130 readers of `TIME`'s frame counter (`+0x5c`, `main+0x4daa4314`), 108 store it or test it for equality
  (once-per-frame guards, the same at any rate). 11 compare a frame difference with a constant, so they take half the time at 60: 1 to 6 frames (staleness
  checks), 60 frames (`main+0x11c8e8c`), 301 frames (`main+0x1105f24`) and 107,999 frames (`main+0x10fee14`, a HUD challenge counter). Two fixed 1/30 s steps
  remain: `rage::fragInst` turns a force into an impulse with 1/30 s (`main+0x370ac0`) for its breaking check (`main+0x3708f0`), and `rdr2::CutsAnimMgrEntity`
  returns 1/30 s (`main+0xc90530`). `fs_GetIs30FPS` returns `sm_FrameLock == 2`, so the scripts see false at 60; what the scripts do with it was not read.
- The time step was read from the code; on the Thor the game time kept real time at both limits ([Tested on](#tested-on)).
- `audio_clock own` (#1945): the audio follower counts each presented frame as 1 / the frame rate of game time unless the profile says the game keeps real time;
  RAGE does (above), and the host cannot tell. Counted that way, a Thor that does not hold 60 reads the game as slow: the same 60 fps rows on the Thor (46-55 fps)
  gave a sound lead of median 188 ms, up to 392 ms, and 28 underruns in 16 minutes. With the key each frame counts the real time since the one before, at most
  1/15 s, as the host does by itself for an elapsed-time frame step or an Unreal main (`DM_AUDIO_CLOCK=frames` counts by the frame rate again).

## Builds

| version | main build ID | sdk build ID |
|---|---|---|
| v458752 | `37531419da7654ec3f5b586693f7f331` | `8618895246b420329b77746b960a66ab` |

## Files and shaders

- RomFS: 134 RAGE `RPF6` archives (`.rpf`), two Bink movies (`.bk2`) and the `.pkdswitch` / `.pkiswitch` pair. An `RPF6` archive's table of contents and name table are encrypted; its members are plain zstd frames.
- Shaders are `rgxd` effect files: each program is a GLSLC output record `{0x19866891, code size, control size, code, control}`. `shaders.rpf` holds 131 effects with 3,413 programs (2,089 vertex, 1,324 pixel), all unique. `main` embeds 20 more effects with 168 programs (44 vertex, 124 pixel), which the existing `main` readers already take.
- `shader_split.py` reads `RPF6` archives by their zstd members whose first bytes are `rgxd` (`rpf6_shaders`), so no key is needed.
- `d11extra/langselect.pkdswitch` is the language screen shown before the boot, the game's first frame. It is a pack of 165 zlib members (fonts, texts) with a 12-byte header; its `.pkiswitch` indexes the same offsets. Two members are whole GLSLC outputs, a vertex and a pixel shader built by another GLSLC version than `shaders.rpf` (control +0x790 = 0x14, not 0x1f). `main` loads them as they are (no patching before `nvnProgramSetShaders`). `shader_split.py` reads them with `pkd_shaders`. Without them the first screen stays black: two `not in the shader library` lines at frame 1.
- 3,583 shaders in all (2,134 vertex, 1,449 pixel); no compute shaders.
- Vertex / pixel pairs: the effects' technique tables are not parsed, so `shader_pairs.tsv` holds only the 45 single-stage covers the split adds for `main`'s and the language screen's vertex shaders.

## Open

- Qualcomm's driver before 512.800 (512.676 tested) crashes in the opening with push descriptors on; the profile turns them off there (`push_desc_qcom_old off`, see [Push descriptors](#push-descriptors-on-qualcomms-driver-before-512800)).
- The game never resets its `SAMPLES_PASSED` counter, so without cumulative counting from the first report (#1738) hitched horses, people and props are culled while in view.
  The device runs in [Tested on](#tested-on) were made without it; with it (`dev` + #1738 + this profile, Thor, Turnip 27.0.0-R2 and Qualcomm 512.676) they are drawn.
- The host's sound lead drifted to about -100 ms late in the Turnip run (the automatic mode only slows the sound, so a negative lead is not taken back).
  Crackle not judged.
- No run yet of the `.pnk` made from kit 1.1.0; its rows are the ones of the 2026-12-11 run in [Tested on](#tested-on).
- 60 fps: not played on Qualcomm's driver; lip sync in cutscenes was recorded at 60 but not judged by ear; the scripts' `fs_GetIs30FPS` readers and the
  frame-difference windows that halve at 60 ([Frame rate](#frame-rate)) showed nothing wrong in what was played.
- The runs in Tested on predate conditional rendering becoming the default (`render_cond`, #1933): the host drew those draws anyway then, with nothing wrong seen. Not yet played with it on.
- Memory keys are the survey's guess (`mem_reserve 0xb0000000`, `app_pool 0xCD500000`, `sys_resource 0x0`): `main` has 1,207 MB of bss. They held for the 11 minutes played on each driver.
- The display version string is not in the dump (no control data); 1.0.7 in `game.tsv` is the one the app shows.

On the release list from 0.2.0 (`release/release-titles.txt`, so in the default APK); device runs by the author, owner decision 2026-12-10. <!-- PEANUTS: on the 0.2.0 release list -->
