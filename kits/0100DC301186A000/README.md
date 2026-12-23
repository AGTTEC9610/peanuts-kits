# Life is Strange Remastered (`0100DC301186A000`)

<!-- PEANUTS: Peanuts-only profile (Banana Native has none for this title) -->

*Life is Strange Remastered* (the Arcadia Bay Collection's first game; *Before the Storm Remastered* is a separate title, `010008501186E000`, not covered here) (Deck Nine / Square Enix; Unreal Engine 4.26 / 4.27, project "Lis"/"Medusa": `FMallocBinned3`; SDK `10.4.1`, NVN, Wwise). `subsdk0` is the movie module. The `sdk` module's build ID is the same as No More Heroes 3's, and the NPDM declares the same 80 MB of system resource, so the profile starts from that game's memory keys.

## Status

Provisional (2026-12-15). Profile created from the owner's own dump (base game, `v0`) and confirmed running on a POCO F7 the same day: 30 FPS locked, Portuguese subtitles, 55–60 °C, RAM 8.2/11 GB. The dump layout that worked is `0100DC301186A000/base/exefs` + `0100DC301186A000/base/romfs`, selecting the title folder in the app. A clean no-mod session on 2026-12-16 (12 min video, log to frame 21660, no crash) went from boot through the storm dream into Episode 1's classroom and bathroom gameplay at 30 fps locked, 41–50 °C on the overlay, RAM up to 9.1/11 GB. Save writing is still to be confirmed.

## Tested on

- POCO F7 (Snapdragon 8s Gen 4, Adreno 825, 12 GB RAM, Android 15), Turnip Gen8 V39: built from the base dump in the app, reached Episode 1 gameplay at 30 fps locked, Portuguese subtitles, 55-60 C, RAM 8.2/11 GB. Unreal mod paks added as `pakchunk0_Switch_0_p.pak` .. `_6_p.pak` also loaded after a rebuild.
- The Qualcomm system driver was not run.

## Builds

| Version | Display | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v0` | `1.0.0` | `207fbcda9e4b19ddb0fa6e39187712c4` | `c9cc0a86067f8504ea9d2835233f0591` | `d9add76fc264863d85fbbd1d70076c76` |

## Shaders

The RomFS is six Unreal paks under `LIS/Content/Paks/` (`pakchunk0-Switch.pak` 6.8 GB, `pakchunk1-Switch.pak` 5.7 GB, `pakchunk2..5` small). `pakchunk0` is a version 8 pak (Zlib) with no shader code archives: the shaders are inline in the cooked packages plus `Engine/GlobalShaderCache-GLSL_SWITCH.bin`, as OCTOPATH TRAVELER II. The split of `pakchunk0` alone found 12,151 shaders (1,700 vertex, 10,043 pixel, 384 compute, 24 geometry; groups game 10,153, global 1,308, engine 690) and 1,700 variation pairs. Whether `pakchunk1` holds more shaders is open until a device run asks for one the library does not have.

## Memory

The No More Heroes 3 keys for Unreal 4.26 / 4.27 with an 80 MB system resource (`mem_reserve 0x1028000000`, `mem_alias 0x1000000000`); the rewriter cuts `FMallocBinned3` and fits the engine region to the alias region. Measured on the POCO F7 run above at 8.2/11 GB RAM.

## Open

- Save writing and later episodes.
- OnlineSuite (Square Enix telemetry/account) imports `nn::account`/`ec`/`socket`/`ssl` heavily; it did not block the first boot, longer offline behaviour untested.
- Shaders in `pakchunk1`, loose movies, DLC (outfits are in the base paks on Switch).
- Frame rate caps: the profile offers only the game's own 30 fps cap, confirmed locked on the POCO F7. No 60 fps cap is offered; it was not measured.
- `smoke.tsv` is written from the 2026-12-16 clean video and log; the harness has not run it yet.
- No `shader_files.tsv` (Fast Prepare): generating it needs a full split of the 6.8 GB `pakchunk0`, which the owner no longer has at hand; Prepare scans slower without it, as the runs above already did.
- The Qualcomm system driver was not run; only Turnip Gen8 V39.
