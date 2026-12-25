# Resident Evil Revelations (`0100643002136000`)
<!-- games table row: sdk=1.6.0 | engine=Capcom MT Framework -->

Update 1.0.1 (v65536), the complete package (full RomFS, 16,275 files, 12.02 GB), SDK 1.6.0. Capcom's MT Framework on NVN. Modules `main`, `subsdk0` (NintendoSDK_libcurl), `subsdk1` (NintendoSDK_movie), `subsdk2` (nn::swkbd), `subsdk3` (NintendoSDK_NVN), `subsdk4` (nn::sf) and `sdk`; the NPDM declares a 39-bit address space and 0 MB of system resource. All files are under `nativeNXx64/` (2,853 MT Framework ARC archives, 9,677 Opus sound files, 915 `.gmd` texts, 85 movies).

## Status

Boots and plays on a phone. The PC rewrite finishes all seven modules with the jump-table recognizer in pull request #856 (`jump_masked_tbnz`: `main+0x8bb5fc` is `tbnz w17,#3; and x18,x17,#0xf; ldrsw x18,[x13,x18,lsl #2]; add x18,x18,x13; br x18`; without it `patch_nso.py` stops at `assert tgt`).

Frame rate on the phone (OPPO Pad 4 Pro, 2026-12-18): in the outdoor scene the game holds 60 fps with the 60 cap, frame time p50 16.67 ms, p95 16.7-18.6 ms, GPU busy 3.4-8.1 ms (p50 3.2-8.0 ms over the 5 s windows), render thread 2-3 ms/frame. Before pull request #3441 it sat at about 40 fps there: `nvnBufferGetAddress` took 24-32 ms/frame (7143-9756 ms per 300 frames) on the render thread while the GPU was only 8-11 ms. At the 120 Hz panel with the host presenting every 8.33 ms the game still held 60.0 fps, which is its own FrameWork limiter, not the host. 90/120 fps are not supported.

## Tested on

- OPPO Pad 4 Pro (OPPO OPD2409), Snapdragon 8 Elite, Adreno 830v1, 15.1 GiB RAM, Android 17 (SDK 37), display 2400x3392 at 120 Hz.
- Driver: Turnip Gen8 patched V41 (Mesa 27.0.0-devel, git da3f9ea9b1, Vulkan 1.4.370). Not run on Qualcomm's driver.
- Build 1.0.1 (v65536), pack with the profile's shader library; runs of host 1.3.53 and 1.3.54 (our fork; same buffer-address fix and engine frame-limit write as #3441 and the `fps_lock` row here). Played: boot, existing save, title/menus, indoor and outdoor gameplay (about 9,000 frames, 120 s).
- PC split: full split 235 s (16,275 RomFS files) and targeted split 24 s (1 file), the four tables byte for byte; 121,428 shaders, 121,428 variation pairs (60,714 vertex shaders paired with a cover of two pixel shaders, `5ef89439103ae805` and `038787a12bd5048c`). Vulkan shader library: 121,428 of 121,428 shaders translated (60,714 pixel and 60,714 vertex), 121,537 modules, every one valid for `spirv-val --target-env vulkan1.3`; `dmsh_vk.lib` is 537.5 MB (1717.5 MB of SPIR-V before compression), copied into the 560.4 MiB Android pack.

## Builds

| Version | `main` | `subsdk0` | `subsdk1` | `subsdk2` | `subsdk3` | `subsdk4` | `sdk` |
|---|---|---|---|---|---|---|---|
| 1.0.1 (v65536) | `99e56e5136a1316b0fe9e3fb6dd2dd2f` | `51b3e7996b61c8c5b3a253e89c5ba195` | `17a56a3f438a0053cdb360b37a77c603` | `d4da6f7b01db9fdb76786e46b24c797d` | `1686ae4b62a9c6a3b6ee7a9187ee4932` | `b43e2fdcf4b3fad2eb10e3680981223f` | `972cc2555ec0d6a03473f8c0b03e2413` |

1.0.1 is the profile's package build. The base game alone is not listed.

## Files and shaders

- `nativeNXx64/sa/NX_64/root.arc` is the only RomFS file holding shaders: 121,428 MT Framework SPK entries (ARC version 9, headed SPK records; the reader is in `dev` through #2756). `shader_files.tsv` names it.
- `nativeNXx64/archive/`, `nativeNXx64/demo/`, `nativeNXx64/sound/`, `nativeNXx64/msg/`, `nativeNXx64/dlc/`, `nativeNXx64/system/`, `nativeNXx64/splash/`, `nativeNXx64/game/` and `nativeNXx64/id_bhr/` hold the rest of the 12.02 GB RomFS.
- Targeted split (`DM_SPLIT_TARGETED=1`): 1 of 16,275 RomFS files read; full split 235 s, targeted split 24 s; both give the profile's four tables byte for byte and the same split package (by SHA-256).
- `shaders/base/` carries the full `shader_map.tsv` (121,428 rows, 13.3 MB) and `shader_pairs.tsv` (4.1 MB), plus `shader_files.tsv`, `shader_facts.tsv` and `pso_pairs.tsv`.

## Memory

The survey's provisional guesses: `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `sys_resource 0x0`, `address_space 39`; not measured by a heap check.

## Frame rate

`present_interval display`, `fps_target 60`, `fps_modes 20,30,40,45,60`, and an engine frame-limit row (`fps_lock`, `fps_f32`).

The FrameWork object (`main+0x14a2f68` -> the pointer at its +0x0) holds two floats: `+0x48` is the time-base rate (30 Hz) and `+0x4c` is the render/pacing target (60 Hz). `main+0x973fe8` accumulates elapsed ns * `+0x48` into frame units and stores the frame's progress in `+0x78`, then computes the minimum progress `+0x48/+0x4c` and sleeps until it is reached. Game time deltas use `+0x78/+0x48`, so at +0x48=30 and +0x4c=60 a 60 Hz frame has `+0x78=0.5`, dt=0.5/30=1/60 s. Writing the cap to `+0x4c` keeps the 30 Hz time base intact; the supported cap range is up to 60 fps, and 90/120 fps are not supported.

The row is `fps_f32 0x14a2f68/0x0/0x4c` (the pointer at `main+0x14a2f68`, then the pointer at that +0x0, then the float at +0x4c). Writing +0x48 instead changed the time base without changing the pacing target and desynchronised cinematics and subtitles. 90/120 fps are not supported: the host fps_target list offers rates up to 60 only, and no verified 90/120 mode exists for this game.

## Open

- `smoke.tsv` (boot smoke route: save, keys, reach) is not written yet: the phone runs loaded an existing save with manual controller input.
- **90 and 120 fps are not supported.** The profile offers `fps_modes 20,30,40,45,60` only; the host `fps_target` list covers rates up to 60, and no 90/120 mode is exposed or verified for this game.
- Device evidence tier B: a run past 10 minutes of gameplay with its log, frame times and game speed at each cap, memory peak, and `vk_pipelines.keys` files for the prewarm seed.
- Memory rows are still the survey's guesses; run the heap check.
- Depends on pull request #856 (the `jump_masked_tbnz` jump-table recognizer) and #3441 (bounded unsized storage-buffer write tracking; the 60 fps outdoor result needs it).
