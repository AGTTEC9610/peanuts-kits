# Sonic Racing CrossWorlds (`01006E001823C000`)
<!-- games table row: sdk=18.3.1 | engine=Unreal Engine 4, CRIWARE -->

Update 2.00 (`v786432`), SDK 18.3.1. Unreal Engine 4 on NVN, with CRIWARE. Modules `main`, `subsdk0` (NintendoSDK_movie) and `sdk`.

## Status

Boots, builds on the phone and plays races at 60 fps on an AYN Thor with Turnip 27.0.0-R2 (30 on the Switch, see [Frame rate](#frame-rate)). Measured on the build `c8d9c22a1` (this profile with `baseline 3`), from a fresh pipeline cache, the player racing (Grand Prix and Time Trial), unplugged:

- **60 fps cap** (the default): 28 min 33 s, 86,400 frames, no crash. Median 59.7 fps (10th percentile 59.2). Frame time 16.67 ms p50 and 17.96 ms p95 (medians of 278 windows of 300 frames). GPU busy 6.9 ms p50.
- **Game owned** (the game's 30): 7 min 23 s, 12,900 frames, no crash. Median 29.9 fps. Frame time 33.41 ms p50 and 35.56 ms p95 (33 windows).
- **Long frames:** 0.5 to 1.0 s at results and loading screens (slowest 1,030 ms at 60, 527 ms at Game owned). The first ones come with new pipelines from the fresh cache (80 pipelines, 3.5 s of building, in the window of the slowest); later ones, with no new pipelines, are the loads themselves.
- **Game speed**, by Time Trial's clock against the screen recording's timestamps: at 60, the clock moved 29.83 s in 30.00 s (0.57 % slow); at Game owned, 29.90 s in 29.99 s (0.3 %, within the clock's 1/30 s step).
- **Memory:** total PSS 6.24 GB at most (sampled every 30 s); the log's footprint 4,977 MiB at most, level at 4.8 to 4.9 GB after the first 10 minutes.
- **Online:** off. The host never loads the game's Epic Online Services module (`nro/EOSSDK-Switch-Shipping.nro`, `refused` in `nro_collect.py`), and the game plays offline without it.

## Tested on

- AYN Thor (Snapdragon 8 Gen 2 / QCS8550, Adreno 740, 14.9 GiB of reported RAM, Android 13).
- Turnip 27.0.0-R2 (Mesa 27.0.0-devel, `git-2648b2059f`, driver version `0x6863063`), build `c8d9c22a1`: the runs in Status.
- Turnip PurpleVK T30 (26.3.0-devel, `git-62ac221a33`, driver version `0x6802063`), an earlier host (0.1.10, `bf0b9770bf53`): boot, menus and races, 20 minutes at 60 (median 59.6 fps).

## Builds

| Version | Display | `main` build ID |
|---|---|---|
| `v786432` | 2.00 | `d2b8094093ce27ae8c624765c054360f` |

The display version is the update's own `UNION/Config/Switch/SwitchEngine.ini` (`ApplicationVersion=12`, `ApplicationVersionString=2.00`). The update's RomFS holds the whole game: the `.nup` (12.0 GB) was made from the update and the add-on content (`01006E001823D008`).

## Shaders

52,943 shaders (12,127 vertex, 38,443 pixel, 2,367 compute, 6 geometry), all from the 13 Oodle-compressed shader code archives in the version 11 paks (`/ue_shaders/` sources), split on a Windows PC from the `.nup` with the ooz worker as the decoder.

- No RomFS file holds a shader of its own, so `shader_files.tsv` lists none and the targeted split reads 0 of the 38 RomFS files.
- With the archives already decoded (7 min 7 s), the full split takes 47 s and the targeted split 34 s. Both write the profile's four tables byte for byte.

## Frame rate

- **Switch:** 30 fps, by `bUseFixedFrameRate=True` and `FixedFrameRate=30` in `SwitchEngine.ini` (`DefaultEngine.ini` has 60). Raising `t.MaxFPS` does nothing.
- **The game's own modes:** a table of 32-byte entries at `main+0x5ec3c4c` (`{int fps, int ticks a second, int, int present interval, float frame time, float tick step, float speed, int type}`): 1 = 25 fps at 50 Hz, 2 = 30 fps, 3 = 50 fps, 4 = 60 fps. The start-up code (`main+0x4ebbd5c`, `main+0x4ebeb50`) picks mode 2, writes 30.0 into `GEngine->FixedFrameRate` (`GEngine` at `main+0x98ad1a0`, field `+0xaa8`) and interval 2 into `[main+0x98f2db0]+0x234`. Modes 2 and 4 differ only in `+0x0`, `+0xc`, `+0x10` and `+0x1c`; the tick step is 1/60 in both.
- **Fix:** `fpslocker_plan` gives entry 2 the four words of entry 4, and two `fpslocker` rows keep `FixedFrameRate` at the cap and the present interval at 60 / cap. `fps_modes 60`: the table has no mode above 60, and a 30 cap would pair a 30 fps step with the 60 fps entry. Game owned is the game's 30.

## Memory

`nninitStartup` reserves a 62.00 GB address region at alias +0.06 GB (`main+0x1a05bb8`), so the alias region has to be the Switch's 64 GB (`mem_alias 0x1000000000`, `mem_reserve 0x1028000000` with the stack region and a small heap region). In the runs above it mapped at most 1.90 GB of the region, all below alias +2.27 GB, and never called `SetHeapSize` (`DM_SVC=1`, `DM_ALIAS_WINDOWS=1024`).

## Open

- Qualcomm's own driver.
- The long frames at results and loading screens (Status).
- The base game alone.
