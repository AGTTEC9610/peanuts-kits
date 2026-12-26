# HOT WHEELS UNLEASHED 2 - Turbocharged (`01001BE01908C000`)
<!-- games table row: sdk=15.3.0 | engine=Unreal Engine 4.27.2, PhysX 3.4.0, Wwise -->

Update `1.0.9` (`v589824`) over the base game (`v0`), tested with 6 DLC unlock packs (`01001BE01908D001`–`01001BE01908D006`), SDK `15.3.0`, NVN. Milestone S.r.l., Unreal Engine `4.27.2` (`FMallocBinned2`, PhysX `3.4.0`), Wwise audio, `subsdk0` (`NintendoSDK_movie`) and `sdk`. `nro/EOSSDK-Switch-Shipping.nro` (Epic Online Services) stays offline.

## Status

Plays on Android on update `1.0.9` at 60 fps and 30 fps caps (Docked 1080p) on Turnip and Qualcomm system drivers, with zero crashes and zero `[RED]` lines. Turnip renders cleanly throughout. Older Qualcomm system drivers (`512.676.53`) stay crash-free with `push_desc_qcom_old off`, but show lighting flicker during races.

Offline behavior matches a Switch in Airplane Mode: Milestone's server check prompts once at startup and when entering leaderboard-linked modes (such as Time Attack); choosing to continue offline dismisses the prompt and all single-player modes play normally. Quick Race starts without prompting.

No game-specific code patch and no shared-code change. iPhone, iPad and Mac are not checked.

## Tested on

Tested in Peanuts Native `0.2.3` (`60b62eacff3e`), Docked 1080p, SGSR 1 upscaler (default), Frame Generation off, background pipelines off (recommended), with base `v0`, update `1.0.9` (`v589824`) and 6 DLCs packed into a `.nup`.

| Device | Driver | Cap | Result |
|---|---|---|---|
| AYN Odin 2 Portal (Snapdragon 8 Gen 2, Adreno 740, 8 GB / 7.0 GiB RAM, Android 13) | Turnip Adreno Driver T30 (@Mr_Purple_666) (`26.3.0-T30-1.4.359`, Vulkan 1.4.359) | 60 fps | 14.2 min logged (~7 min active racing across tracks, up to 1,747 draws/frame). 47,974 frames counted (3,005 dropped), overall median 59.4 fps (active racing median 55.9 fps, 37.5–60.0 fps); p50 16.72 ms, p95 19.01 ms, worst 757.1 ms (load transition). Footprint peak 2,856 MiB (GPU memory peak 1,592 MiB), thermal 0, 0 major page faults, 0 crashes, 0 `[RED]`. Graphics clean. |
| AYN Odin 2 Portal | Turnip Adreno Driver T30 (`26.3.0-T30-1.4.359`) | 30 fps | 10.3 min logged (~8 min active racing, up to 2,327 draws/frame). 18,273 frames counted (34 dropped), locked 29.7 fps median; p50 33.41 ms, p95 36.64 ms, worst 798.8 ms (load transition). Footprint peak 2,922 MiB (GPU memory peak 1,794 MiB), thermal 0, 0 major page faults, 0 crashes, 0 `[RED]`. Graphics clean. |
| AYN Odin 2 Portal | Qualcomm system driver (`512.676.53`, `0x802a4035`, Vulkan 1.3.128) | 60 fps | `[auto] DM_VK_PUSH_DESC=0` active via `push_desc_qcom_old off`. 10.0 min logged (~7 min active racing, up to 1,705 draws/frame). 30,270 frames counted (1,758 dropped), overall median 51.2 fps (active racing median 48.6 fps, 34.7–57.1 fps); p50 17.48 ms, p95 24.91 ms, worst 1,092.5 ms (load transition). Footprint peak 2,356 MiB (GPU memory peak 1,612 MiB), thermal 0, 0 crashes, 0 `[RED]`. Lighting flickers during gameplay. |

**Sound.** Opens stereo AudioRenderer outputs plus a 2-channel default `AudioOut`. The 60 fps Turnip run logged 10 underruns (160.6 ms zero-padded) in 186,000 device callbacks, the 30 fps Turnip run 11 (169.8 ms) in 134,000, and the Qualcomm run 10 (169.7 ms) in 130,000, all concentrated during startup; gameplay callbacks logged 0 underruns.

**Profile notes.**
- `mem_reserve 0x10E0000000`: `FMallocBinned2` requests a 202 MB heap via `SetHeapSize` (`0xca00000`), which fails against the 128 MB heap cap of `0x1028000000`.
- `mem_fileback off`: the game creates and finalizes ~1,600 `SHADER_CODE` pools per session; file-backed pools on 8 GB devices caused 25k–85k major page faults (0.5–1.7 s loading stalls and 40–81 ms race hitches).
- Native 600 MB `r.Streaming.PoolSize` kept: `FMallocBinned2` shares Switch's `app_pool` (3.21 GiB), and raising the texture pool to 1,000 MB triggered `SwitchPlatformMemory` OOM.
- `depth_mode zero` and `recommend any pso_async=off`: cold runs with async pipeline compilation skipped one-time UE4 reflection/lighting bakes, leaving black sections on tracks and cars.
- `push_desc_qcom_old off`: prevents a `SIGSEGV` in `vulkan.adreno.so` on Qualcomm drivers before `512.800` while leaving Turnip and newer Qualcomm drivers unchanged.
- `pool_giveback` kept at default `sync`: async pool give-back raced with `FAsyncLoadingThread` at 60 fps.
- `fps_target 60`, `fps_limit 60`, `fps_modes 30,40,45,60`: `ue_cvar.py` resolves `t.MaxFPS` and `rhi.SyncInterval` by name without raw code cuts.

## Builds

- `v589824` (`1.0.9`): `main=c95f34910ce1cdc0be3d8a2a8ad71b08`, `subsdk0=34577ede441d6dddaa1af845b7869356`, `sdk=d5a1029a57d8cd4fdf4eacad87b0cfd0`.

## Files and shaders

- 11 LZ4-compressed shader code archives across unencrypted Zlib `pakchunk0-Switch.pak` .. `pakchunk9-Switch.pak` (no Oodle required).
- 25,073 unique shaders (`1,093` compute, `41` geometry, `19,500` pixel, `4,439` vertex; `2,276` global, `22,797` game) with 0 `[RED]` lines.

## Open

- Lighting flicker on older Qualcomm system drivers (`512.676.53`); Qualcomm `512.800+`, Mali and Xclipse drivers are not checked.
- 40 fps and 45 fps caps, and extended handheld-mode play, are not checked.
- Base game (`v0`) without update `1.0.9` is not checked.
- iPhone, iPad and Mac are not checked.
