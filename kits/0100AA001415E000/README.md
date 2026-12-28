<!-- PEANUTS: new profile, provisional -->
# FINAL FANTASY VI (Pixel Remaster) (`0100AA001415E000`)
<!-- games table row: sdk=14.3.0 | engine=Unity 2020.3.37f1 IL2CPP, FMOD | comment=PEANUTS: Peanuts-only profile, provisional -->

SQUARE ENIX CO., LTD. **Unity 2020.3.37f1** IL2CPP with FMOD, rendering with **NVN**, 64-bit. The version is the one in `Data/globalgamemanagers`; `main` also carries 2019.3.15f1 strings. SDK 14.3.0, from the SDK component strings (`NintendoSdk_nnSdk-14_3_0`, `NintendoSDK_NVN-14_3_0`). Modules `main`, `subsdk0` (`NintendoSDK_movie`) and `sdk`.

## Status

**Boots and plays on the system driver and on Turnip Duo v5.1; the tables are still the generated ones.** The game reaches the title screen, a new game and the opening story scenes at about 60 fps. Turnip 27.0.0-R2 draws noise on the Adreno 722 ([Tested on](#tested-on), [Open](#open)). The Android shader library translated 3,753 of 3,753 shaders (3,796 SPIR-V modules, valid for Vulkan 1.3). On a Thor with Turnip 27.0.0-R2 a 20.8-minute played run (Narshe, the world map, several battles, saves) and a 2-minute load test ran at 60 fps with no crash, no device lost and no `VK_ERROR`; the memory rows held ([Tested on](#tested-on)). On the Duo, play is still untested: no session there was longer than 70 s.

The profile is for version 458752, the update, which is a whole snapshot of the app: its RomFS has 2,535 files (1.29 GB). The console shows it as 1.2.1_5 (the dump folder has no control data).

## Tested on

Retroid Pocket Duo (Adreno 722, Android 16), the game at v458752. Each session ran as a test app built with `-PnxApp=peanuts` ([NEW-GAME.md](../../peanuts-docs/development/NEW-GAME.md) step 6) and a pack made by `scripts/pack_android.py` on Windows. The only input was A every 2 s (`DM_KEYS`), so controlled movement was not tested. The only `[RED]` lines on every driver were the standing `mtl_*` stubs and one ADPF pipeline session that fell back to a plain one.

| Driver | Sessions | Result |
|---|---|---|
| Qualcomm Adreno system driver (build 061cb3b5d1) | 63 s, about 3,400 frames | title screen, a new game and the opening story scene, map and text drawn; median 59.9 fps, 60.0 in steady state, p95 frame time 18.72 ms, 73 long frames, the worst 324 ms; footprint 980 to 1,387 MiB, 396 MiB of GPU memory; 26 pipelines made in the background during play (no prewarm seed); no crash and no abort. `log_digest.py` flagged six frames that the game's own threads held for 200 ms or more while the GPU was idle ([a fixed-step mode chosen by a frame limit](../../peanuts-docs/reference/frame-rate.md#a-fixed-step-mode-chosen-by-a-frame-limit-catches-up-until-the-frame-rate-collapses-android)) |
| Turnip 27.0.0-R2 (Mesa 27.0.0-devel, driver ID 18), picked in the launcher | about 70 s, about 4,200 frames | **the whole picture was noise** at 40 s and at 70 s: black, with horizontal rows of coloured pixels and a denser band of vertical streaks in the middle third. Otherwise as the system driver: median 59.9 fps, p95 frame time 18.74 ms, 84 long frames, eight catch-up stalls, no crash and no abort. The log flags nothing |
| Turnip Duo v5.1 (Mesa 27.0.0-devel, driver ID 18, a different Mesa commit from 27.0.0-R2's) | about 70 s, about 3,900 frames | the opening story scenes, drawn right; median 59.9 fps, p95 frame time 18.65 ms, 69 long frames, the worst 348 ms at 5 s, during the load; seven catch-up stalls, no crash and no abort |

So the noise goes with Turnip 27.0.0-R2 on the Adreno 722, not with this profile or the host.

AYN Thor (Adreno 740), Turnip 27.0.0-R2, the pull request head's build. The system driver was not run on the Thor.

| Run | Length | Result |
|---|---|---|
| Played | 20.8 minutes, 74,700 frames | Narshe, the world map, several battles and 57 save commits; 60 fps apart from loads; no crash, no device lost, no `VK_ERROR`; the only `[RED]` lines are the 13 `gfx: mtl_* not yet on Android` stubs at boot; 5 audio underruns. The first 100 s carried injected presses (`DM_KEYS`, menu open and close from an earlier smoke route); the rest is the player's own play. Alias region high-water mark +6.00 GB, still rising about 0.25 GB per 4 to 5 minutes; 1.76 GB mapped of the 3.21 GB pool, no map refused; resident set 2,335 MiB at the end (PSS not sampled). The basis for the memory rows is in [game.tsv](game.tsv) |
| Load test | about 2 minutes | loaded the save from the played run, loaded it again, quick-saved and loaded the quick save, all fine; PSS peaked at 1.86 GiB (627 MB of it Graphics); alias high-water mark +5.25 GB; the same 13 boot `[RED]` stubs and nothing else |

## Builds

| Module | Build ID |
|---|---|
| `main` | `e77331aa7883b5886f853491d38d61ef` |
| `subsdk0` | `c781dd63daf0ddcdb9975da50a198f93` |
| `sdk` | `2aef2cffb104ee7c9e212fd2f4c731e9` |

`subsdk0` and `sdk` are the same builds as in [FINAL FANTASY (Pixel Remaster)](../01000EA014150000/README.md#builds).

## Shaders

- `shader_split.py` found 3,753 programs, with no `[RED]` line: 56 compute, 1 geometry, 1,850 pixel and 1,846 vertex.
- 3,742 come from the RomFS's Unity bundles and assets, and 11 are GLSLC outputs in `main`, the Unity player's own. They come from 23 containers. The largest is `shaders_assets_all.bundle` with 2,862 programs, followed by `unity_builtin_extra` (309), the `defaultlocalgroup_unitybuiltinshaders` bundle (242) and `unity default resources` (157).
- `shader_map.tsv` has 3,753 rows. `shader_facts.tsv` has 56 rows: the compute shaders' thread group and shared memory, read from the control section. `shader_pairs.tsv` has 1,846 vertex/pixel pairs, and three single-stage vertex shaders are paired with a cover pixel shader. `pso_pairs.tsv`, `pso_manifest.tsv` and `bf_want.tsv` are headers only, and the conflicts table is empty.
- No prewarm seed is recorded, so a first start makes its pipelines on the frame path ([Pipelines made on the frame path](../../peanuts-docs/reference/rendering.md#pipelines-made-on-the-frame-path-on-the-vulkan-replay)).

## Cheats

`cheats/E77331AA7883B588.txt` has one cheat for the build above, **Smooth walking (removes small pauses)**, off by default. A walking step over one 16-pixel tile lasts 0.24 s / 1.2 = 0.2 s, exactly 12 frames at 60 fps. Float rounding of the summed frame times ends it on frame 12 or 13, and the leftover time is dropped (`FieldEntity.UpdateEntity`, main+0x20480e0), so the party and the scenery stand still for a frame at about half the tile edges. It happens on a Switch too. The cheat makes two changes:

- The step constant 0.24 becomes 0.234 (main+0x2690610, +0x2052d38, +0x20531d0): a walking step is 11.7 frames and always ends on frame 12, a dash step is 5.85 and ends on frame 6.
- The diagonal factor, the square root of 2, becomes 1.34375 (main+0x20530f0): a diagonal walking step is 15.72 frames and ends on frame 16, one pixel a frame. Holding the dash button does not speed up a diagonal, with or without the cheat. The factor also applies to other characters' diagonal steps.

Straight walking still moves 1, 1, 2 pixels a frame, since 16 pixels do not divide evenly into 12 frames.

Measured on an AYN Thor with the screen at 60 Hz (screen recordings, frames without scenery movement per 100): up and down 4.6 without the cheat and 0 with it, left and right 4.3 and 0, dash 8.9 and 0, world map diagonals 8.1 and 0; the same on Turnip and the system driver with the cheat on. The opening's cliff scene (Terra, Biggs and Wedge), recorded with and without the cheat on Turnip: the characters stop in the same places, with no differing pixels at their stops, and the scene lasts 64.95 s with the cheat and 64.71 s without it. The arrival in Narshe and the first two guard scenes also ran through with the cheat on. Not tested: the airship, the chocobo and later scenes.

## Found on this game

- The companion's minimap readback is the texture as of the present that took the request, and a cut around the game's drawn box steps by tiles where a cut at the render target's centre walks smoothly in Narshe town; the world map is a static BC3 sprite read back decoded (reference entries "A readback copy is the texture as of the present that took it", "A render target's drawn box is not its camera" and "A block-compressed texture is read back decoded on request", each in its own pull request; resolved on 2026-12-01).

## Open

- On Turnip 27.0.0-R2 on an Adreno 722 the whole picture is noise ([Tested on](#tested-on)). The system driver and Turnip Duo v5.1 draw it right on the same phone, and 27.0.0-R2 drew [FINAL FANTASY (Pixel Remaster)](../01000EA014150000/README.md#status) right on an Adreno 740. So the noise goes with that driver build on this GPU. Its cause is unknown, and no other game has been run on 27.0.0-R2 on an Adreno 722 to confirm it.
- On the Duo, one session ran on each driver, 63 to 70 s; no longer session and no controlled play have been done there. On the Thor the system driver has only had short walking tests.
- The six frames that the game's threads held for 200 ms or more, in the 63-second session on the system driver ([Tested on](#tested-on)), have not been analysed.
- At 60 fps on the Thor's 120 Hz panel about half the frames are on screen for 1 or 3 refreshes instead of 2 (27.1 % / 45.6 % / 27.0 % for 1 / 2 / 3 refreshes over the 21-minute run), with the host's desired present times on the grid, so scrolling looks uneven. With the Thor's screen set to 60 Hz, over 99 % of the frames are shown for one refresh, on Turnip and on the system driver. It is not specific to this game: [Uneven 30 fps presentation in a 120 Hz display mode](../../peanuts-docs/reference/frame-rate.md#uneven-30-fps-presentation-in-a-120-hz-display-mode-android). The pauses while walking are a separate matter ([Cheats](#cheats)).
- Stack region use is not logged; the 640 MB `mem_stack` is FF1's and has not been checked on this game.
