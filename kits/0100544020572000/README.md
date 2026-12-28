# Atelier Yumia: The Alchemist of Memories & the Envisioned Land

## Status

Playable (29.9 to 30.0 FPS stable in intro and open world on Turnip Gen8 V39-patched and System Qualcomm driver; 0 audio underruns).

## Tested on

- Poco F7 (`Xiaomi 25053PC47I`, Snapdragon 8s Gen 4 / Adreno 825, Android 16 / SDK 36), Turnip Gen8 V39-patched and System Qualcomm driver. Not tested on macOS or iOS.
- Frame rate: 30.0 FPS (interval 2, 33.3 ms), GPU busy p50/p90 12.3 to 19.5 / 14.8 to 20.2 ms on Turnip Gen8 V39-patched.
- Smoke: `smoke.tsv` recorded with `DM_REC` on fresh-save Poco F7 Turnip run (`0100544020572000-20261212-200757.log`).

## Builds

- `v917504` (`1.7.0`, title screen "Ver. 1.70"): `main` (`b7431b2671e05764a90ef00f44aa245c`), `subsdk1` (`14765b1d77b12d8654ea87a61c65e2b1`), `sdk` (`f118ae1c2e7728471aaf1a0d58484968`).

## Open

- Turnip Gen8 V39-patched can hit a GPU hang (`VK_ERROR_DEVICE_LOST -4`) on a cold pipeline cache or when watching the full opening cutscene (frame 3701); skipping the cutscene or reopening once pipelines are cached avoids it.

## Notes

- **Engine:** Gust's engine on Koei Tecmo's KTGL, NVN, SDK 18.3.2 (`main` + `subsdk1` `NintendoSDK_movie` + `sdk`; `subsdk0` `nn::pcm` supplied by host).
- **Shaders:** 27,510 extracted (`motor` 27,286, `main` 154, `master` 70; 22,844 pixel, 3,306 vertex, 1,358 compute, 2 geometry). `shader_files.tsv` lists 22 of 16,532 RomFS files (full split 128.60 s vs targeted split 12.50 s; tables match byte for byte).
- **Memory:** 39-bit address space (`address_space 39`), 16 MB system resource (`sys_resource 0x1000000`), `mem_reserve 0x140000000`, `mem_alias 0x118000000`. Peak mapped alias reached 2.76 GB (`app_pool 3.21 GB`).
