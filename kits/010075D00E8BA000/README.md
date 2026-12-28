<!-- PEANUTS: new profile (not in Banana Native), added 2026-12-17 -->
# Alien: Isolation (`010075D00E8BA000`)
<!-- games table row: sdk=8.2.0 | engine=Feral Interactive's Cathode engine (NVN) -->

Feral Interactive's Switch port of Alien: Isolation on the Cathode engine, SDK 8.2.0, **NVN**. Package version v327680 (display version 1.1.5). Modules `main`, `subsdk0` (NintendoSDK_movie), `subsdk1` (GLSLC) and `sdk`.

## Status

Played on a phone: boot, the seven intro movies, the title screen and gameplay with player control. No crash, no `SetHeapSize` failure, no missing shader and no pipeline failure; the run made 524 graphics + 8 compute pipelines (0 failed). No engine change and no rewriter patch: the game needs only its profile.

- **Memory:** `mem_used 0x6800000` is required. Without it `SetHeapSize` fails and the game crashes at its first allocation (0.03 GB heap). With it the run reached gameplay at a footprint of about 1.4–1.5 GiB. `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` and `address_space 39` are the survey values; the heap check has not run.
- **Shaders:** `resources/nvn_shader_cache` (`NVNC`) holds 3,225 serialized GLSLC outputs; the split found 3,393 unique shaders (1,759 pixel, 1,616 vertex, 6 compute, 5 domain, 5 hull, 2 geometry) and 3,217 variant pairs. Two more compute shaders, `03749598c3c656f4` (local 256, shared 0) and `2b17c56bc893e2b0` (local 256, shared 2320), were captured from the phone with `DM_NVN_SHDUMP` at the title screen and are the `/nvn_shdump/` rows of `shader_map.tsv`. Without them the title screen stayed black with `shader ... (program stage 0) is not in the shader library` errors; with them the title/menu and gameplay render correctly (3,395 shaders in all, 3,393 passing `spirv-val`, 4,382 modules in the Vulkan library). The two geometry shaders fail `spirv-val` on a `ViewportIndex` decoration without its capability (the same known issue as DOA Xtreme 3 Scarlet).
- **Movies:** all seven intro movies decode every frame (150/150, 481/481, 325/325, 223, 108, 66 and 71 frames out). The decoder logs one VP9 `Corrupt frame detected` on the first movie's end-of-stream packet (576000 bytes); sound and picture otherwise play. The streams declare no colour space, so the host reports `nv12-colorspace 1` (BT.601 limited).
- **Frame rate:** `present_interval display`, `fps_limit 60`, `fps_modes 60`. 60 is the only cap offered and the only one measured (p50 16.67 ms in its 300-frame windows; a second 904 s run with live cap switches also covered gameplay). Cathode's simulation is time-based (clocks and delta time), not frame-counted, and the game sets present interval 1 (60 fps) at boot: presenting 60 frames a second leaves the simulation speed unchanged.

## Tested on

| Device | Driver | Result |
|---|---|---|
| OPPO Pad 4 Pro (OPPO OPD2409), Snapdragon 8 Elite, Adreno 830v1, 15.1 GiB RAM, Android 17 (SDK 37) | Turnip_Gen8_V39-patched (`Mesa 27.0.0-devel (git-2648b2059f)`, Vulkan 1.4.367, driver ID 18) | boots through the intro and title screen into gameplay, 60.0 fps at the 60 cap over a 196 s run and a 904 s run with cap switches; normal speed; no crash, no `[RED]` shader/pipeline error, picture right |
| OPPO Pad 4 Pro (OPPO OPD2409), Adreno 830v1, Android 17 | Qualcomm system driver | not run |

## Builds

| Build | Display version | `main` | `subsdk0` | `subsdk1` | `sdk` |
|---|---|---|---|---|---|
| v327680 (package) | 1.1.5 | `1fedf6bf6d8c7392f122cef2ab8ed7b5` | `8df876f80ce4ceee62360b31405c452f` | `c8a3cc0b1d1858330a881c0c2fc87940` | `3ae34e689d7a35f13cbf42bfd672af8b` |

## Open

- **Memory:** `mem_reserve`, `mem_alias` and `app_pool` are survey values; the heap check has not run. `mem_used` is fixed for the heap load.
- **Movies:** the first movie's end-of-stream packet logs one VP9 decode error; it does not stop playback, but the host still decodes that packet.
- **Shaders:** the two geometry shaders fail `spirv-val` on the `ViewportIndex` capability (known issue); `shader_seen.tsv` was not built and late-game variants were not exercised.
- **Smoke route:** `smoke.tsv` is phone-only boot to the title screen; the presses into gameplay were not recorded with `DM_KEYS`.
- **Default gates:** the run was made before the profile set `baseline`, so it logged `DM_VK_IMG_DEAD=0`, `DM_VK_TEX_LINGER_FRESH=0` and `DM_VK_REUP_SAME=0` (epoch 0 defaults). `baseline` stays unset until the game is checked with the epoch 3 defaults.
- **Qualcomm's system driver** was not run.
