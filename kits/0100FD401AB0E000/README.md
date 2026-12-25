# SHIN MEGAMI TENSEI V: Vengeance, Asian release (`0100FD401AB0E000`)
<!-- games table row: name=SHIN MEGAMI TENSEI V: Vengeance, Asian release | sdk=15.3.2 | engine=Unreal Engine 4.27 -->

Update 1.0.3 (v196608) over the Asian base game: the Japanese / Korean / Chinese release under its own title ID. Atlus, Unreal Engine 4.27, SDK 15.3.2, NVN, CRIWARE, as in the North American release ([010069C01AB82000](../010069C01AB82000/README.md)), whose note covers the game, its keys, its shaders and its 60 fps. Modules `main`, `subsdk0` and `sdk`; only `main`'s build ID is measured for this release (Builds).

This profile is the North American one with this title's identity and `main` build ID. The North American profile is data only (no `patches.py`, no `patches.tsv`, no fixed-address patches: FMallocBinned3, the engine region and the frame-rate console variables are found by engine-wide / by-name rules), and this one is too. Two North American rows are left out because a new profile holds only keys Android reads (CONTRIBUTING.md, "A new-game pull request"): `pad_layout full` and `zip_store .pak:.metallib`. Everything else is carried over unchanged: memory settings, `fps_target 60` with `ue_fps_cvar Project.FrameRateLimit`, the RomFS marker, the shader groups, and the shader tables (`shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv`, `pso_pairs.tsv`, `pso_manifest.tsv`, `bf_want.tsv`) byte for byte — 19,746 shaders, the North American 1.0.3 set.

## Status

Plays on Android. The profile reached the phone as an unsigned build kit imported into Peanuts Native 0.2.1, and the app built the game on the device from the player's own dump (base XCI, 1.0.3 update NSP, the seven DLC NSPs): the full shader scan found 19,746 shaders (7,966 vertex, 11,058 pixel, 673 compute, 49 geometry) — the North American tables' count and composition — every profile key was in the package, and the shader library translated and verified in full. The build took 39 min 21 s with the seven DLC included. Field gameplay (Minami-Shinagawa) then ran at the overlay's 59–61 fps with frame times of about 16–19 ms at the profile's 60 fps cap; frame generation was on, so that number does not by itself separate native frames from generated ones, and no frame-generation-off run, game-speed check, save/load or long session is recorded yet (Open).

## Tested on

| Device | Driver | Result |
|---|---|---|
| Samsung Z Fold6 (SM-F956N, Snapdragon 8 Gen 3, Android 17), Peanuts Native 0.2.1 | Turnip Adreno T30 26.3.0-T30-1.4.359 | On-device build from base XCI + 1.0.3 update NSP + seven DLC NSPs (39 min 21 s, full scan, 19,746 of 19,746 shaders translated and verified). Field gameplay in Minami-Shinagawa, console mode docked, resolution scale 1x, upscaler SGSR 1, frame-rate cap 60 fps, frame generation on: overlay 59–61 fps, frame times about 16–19 ms, GPU 96–99%, 1% low roughly 33–46 fps, 65–69 °C. No crash in the recorded play; its length and the memory peak were not recorded. |

Qualcomm's own driver has not been tried with this title.

## Builds

- Update 1.0.3 (v196608): `main=c60bbee6786a16db3dbe806f5038f357`, read from the on-device build log of 2026-12-14 (the diagnostic kit's row did not list it, so the log named it). `subsdk0=368f01d5cb42f06cd125dc739d036719` and `sdk=8618895246b420329b77746b960a66ab` are the North American 1.0.3 values, **not measured** for the Asian release: the build log does not name them. The regional precedents in this tree (FINAL FANTASY RESONANCE, NieR:Automata) had identical `subsdk0`/`sdk` across regions, which is the basis for keeping them; that is not a measurement of this title.
- `package` and `shader_versions` are v196608, the only listed build, so a 1.0.3 dump is the package build. The recorded build ran the full scan because the kit it used did not yet list the Asian `main`; with this profile's row it should take the targeted split, which has not been run yet (Open).

## Files and shaders

- Shaders are inline in cooked packages in the Unreal paks under `Project/Content/Paks` (Oodle / Zlib blocks), as in the North American release; the tables here are its tables byte for byte, and the Asian full scan above matched them exactly. The map's sources name two paks (`pakchunk0-Switch.pak`, `pakchunk3-Switch.pak`) of the dump's 18 RomFS files.
- No `shader_files.tsv` yet: no full split with `DM_SPLIT_FILES` has been run on this dump (the on-device build's full scan did not write one), so a phone's Prepare still scans every game file. The North American profile has none either; its targeted split scans the 2 of 18 RomFS files that hold shaders (its note).
- `pc_build.tsv` carries the North American `decode oodle` row over; no PC split of the Asian dump has been run.

## Open

- `subsdk0`/`sdk` build IDs unmeasured (Builds).
- `shader_files.tsv` and the targeted-split check (full and targeted tables matching, with both times).
- A smoke route (`smoke.tsv`): none written yet.
- Frame rate without frame generation: median and slowest frame times and the game speed at the 60 fps cap (and at 30, `DM_FPS_TARGET=30`), from a run of at least 10 minutes past the first scene with its log.
- Qualcomm's own driver; save/load; the seven DLC notices and DLC content in play; combat and later areas; a long session (crash, hang, low-memory kill, memory peak).
- A prewarm seed: no `.keys` file collected yet.
- Mac and iPhone: not checked; this profile was only ever built and played on the phone above.
