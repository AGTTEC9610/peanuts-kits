# Dog Man: Mission Impawsible (`0100D90020486000`)
<!-- games table row: sdk=18.3.2 | engine=Unity 2022.3.32f1 -->

Update v327680 (display version unknown: a dump folder has no control data) over the base game. SDK 18.3.2, Unity 2022.3.32f1 IL2CPP on NVN. Modules `main`, `subsdk0` (the movie module, `NintendoSDK_movie`) and `sdk`.

## Status

Builds and runs on the Odin 2 Portal (Adreno 740) with both drivers: readiness PASS, 2,814 shaders, no missing-shader lines, 57.9 fps median on Turnip (PurpleVK 26.3.0-devel) and 56.9 fps median on the Qualcomm system driver. The runs were short (about a minute each) and reached gameplay past the opening; long-form play has not been measured yet.

## Tested on

- AYN Odin 2 Portal, Android 13 (SDK 33), Adreno 740, app 0.2.2.1 (unsigned test kit built from `b208b0cc`).
- Turnip: PurpleVK public driver (git-62ac221a33), 2,388 frames, median 57.9 fps.
- System: Qualcomm Adreno Vulkan driver (build 69e13475cb), 1,487 frames, median 56.9 fps.

## Builds

- v327680: `main=5c491f84275207c82d156844ad537388`, `subsdk0=ca1378cdd05a63438ef12ee7fbd5ca9c`, `sdk=f118ae1c2e7728471aaf1a0d58484968`.

## Open

- Display version of v327680 is unknown (`?` in the `build` row); no control data in the dump.
- `mem_reserve` and `mem_alias` are NPDM-based guesses; the heap was not measured.
- No prewarm seed yet; no `shader_files.tsv` or targeted-split proof yet.
- FPS behaviour (game-owned pacing vs. a cap) was not measured; the profile offers no cap.
