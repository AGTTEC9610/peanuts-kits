# Biomutant

Base game (`v0`; the display version is not known: a dump has no control data), SDK 15.3.0. **Unreal Engine 4.26** on **NVN**, with a movie player in `subsdk0` (`NintendoSDK_movie`). Modules `main`, `subsdk0` and `sdk`. The RomFS is 162 files, 5.6 GB: two paks (`Biomutant-Switch.pak` and the update's `Biomutant-Switch_0_P.pak`, pak version 11, the index not encrypted) and 151 `.mp4` movies.

## Status

- **Ready:** the tester reports the game ready to play with the 20 graphical mods.
- **Current:** boots and plays on an Odin 2 Portal (Snapdragon 8 Gen 2, 8 GB, Android 13) on the Mesa Turnip driver (T30, driver ID 18). The tester played it at 60 fps (2026-12-01). A fresh run on 2026-12-03 reached the game's first screen (the brightness setting) at a median of 60.1 fps (frame time p50 16.68 ms), about 1.8 GB of memory, no `CRASH` and no `[RED]` line. That run had two settings mods on (see Mods), which change only the quality settings.
- **Not tested:** the system GPU driver, a Mac or iOS run, 30 fps and docked or handheld choices, DLC. Play past the first screen was not part of the last run.
- **Profile:** `game.tsv` started as the draft `scripts/build_ipa_from_nsp.py` writes. The memory, shader and module rows are the draft's and were not changed after the runs; nothing was needed.

## Builds

| Version | Display | `main` build ID |
|---|---|---|
| `v0` | not known | `5be02e1373bde2cc4a91a4430523f066` |

## Shaders

17,020 shaders from the paks' shader code archives (`ShaderArchive-Global-` and `ShaderArchive-`, `shader_groups`). The tables are the split's output over the paks; they were not rebuilt from a clean checkout for this note (marked open).

## Memory

An Unreal title: `nninitStartup` reserves a 62 GB address region and its allocator takes 37 GB of it, so the profile keeps a 64 GB alias region and the rewriter cuts the allocator, as for SpongeBob SquarePants: Titans of the Tide. The NPDM declares 16 MB of system resource (`sys_resource 0x1000000`).

## Mods

Biomutant keeps its quality settings in one file in the paks, `Biomutant/Config/Switch/SwitchDeviceProfiles.ini` (`+CVars=` lines of the Switch device profiles: 1x anisotropy, 512 pixel shadow maps, a 400 MB texture pool, one ambient occlusion level, `r.Shadow.PerObject=0`, `r.ViewDistanceScale=0.5`, `foliage.DensityScale=0.7`). The tester made 20 graphical mods that change these lines (anisotropic filtering, shadows, ambient occlusion, textures, world detail, character shadows, full rate character animation) and reports each one working on the phone. They need the app's settings mods feature, which is not part of this change, so they are not described further here.

Fur density mods exist too, but they hold game data and must never be shared or committed.

## Open

- The shader tables were not rebuilt from a clean checkout for this note.
- One build, one driver, one phone.
- A time of day mod is not possible yet: the save's body is scrambled by the game's own code, and `DayLength` is not stored as a plain value in the asset.

## Saves

- A save copied by hand onto the phone gets the wrong owner: the game then reports "user not logged in" with `errno=13`. Copy as the app (`run-as` with `cat` on stdin) and check each file with `cmp`.
