# Planet of Lana II (`010015401F89E000`)

Update 1.0.3 (v196608, `010015401F89E800`) over the base game (`010015401F89E000`), SDK 20.5.28, Wishfully's Unity 6000.0.61f1 (IL2CPP) with FMOD, on NVN. The NSP's control data names it "Planet of Lana 2". Modules `main`, `subsdk0` (NintendoSDK_movie) and `sdk`.

## Status

Draft. The profile is built from the game files: the survey, the provisional profile and a full shader split (31,207 shaders) with Fast Prepare (`shader_files.tsv`, 26 files) whose targeted split matches the full one byte for byte. Packed locally (`scripts/pack_android.py` from the `.nup`, the split's package): all 31,207 modules valid for `spirv-val --target-env vulkan1.3`, no `[RED]`, a 139.0 MB library (266.1 MiB pack). Booted and played on the Konkr Pocket FIT (Snapdragon G3 Gen 3, Turnip T30): 11 minutes at the game's own 30.0 fps, then 60 fps with display pacing ([Frame rate](#frame-rate)), no crash. Also played on the Qualcomm system driver and on Turnip 27.0.0-R2, no `[RED]` line.

## Tested on

- 2026-12-11, Konkr Pocket FIT (Snapdragon G3 Gen 3, Adreno 750, Android 14), a test app built from `dev` with this profile, Turnip T30 (26.3.0-T30-1.4.359), build ID `0943b1d2…` in the log: 11 minutes of play, 30.0 fps steady (frame time p50 33.3 ms), no crash.
- 2026-12-17, the same device and driver: the smoke route (`smoke.tsv`: a fresh save, the title, Right to SLOT 2, the prologue's language notice, into the intro) recorded from a run with logcat timestamps (frame 3000 at 54 s, so the route asks 3000@75 with margin), no `[RED]` line.
- 2026-12-17, the same device, short played rounds from a fresh pipeline cache on three drivers: Turnip T30, the Qualcomm system driver (762.24) and Turnip 27.0.0-R2. The last 5 s pace lines read 60.0, 57.2 and 56.6 fps, and the three logs have no `[RED]` line. Each run's pipeline keys (`vk_pipelines.keys`) were collected for the pull request's prewarm seed.

## Builds

| Version | Display | `main` build ID | `subsdk0` build ID | `sdk` build ID |
|---|---|---|---|---|
| v196608 (update) | 1.0.3 | `0943b1d24a9ded443e3719d450440b74` | `78a16124d05e8a03d3bbda9d4eb29f41` | `5f92c62d545bd33edcc4fc1353350873` |

## Files and shaders

- RomFS: 1,061 files, 7.65 GB (`Data` 6.19 GB, `Data/StreamingAssets` 1.44 GB of Unity asset bundles and FMOD banks, `Data/Managed`, `Data/Resources`).
- `shader_split.py`: 31,207 shaders (15,547 pixel, 15,543 vertex, 116 compute, 1 geometry): 31,196 from the Unity assets (`Data`), 11 GLSLC outputs of Unity's player in `main`. `shader_files.tsv` lists the 26 files that hold them. Full split 9.8 to 11.6 s, targeted split 4.6 to 4.8 s (macOS, the `.nup` read in place, warm file cache); the four tables of the two are the same, byte for byte.

## Memory

- The survey's provisional keys: the NPDM declares 16 MB of system resource (virtual address memory) and `main` never sets a heap, so `mem_reserve 0x140000000` is a 5 GB block with a 4.375 GB alias region where the game maps its memory itself; `mem_alias` and the other keys are guesses. Not measured on a device yet; the `# guess` lines stay in `game.tsv`.

## Frame rate

- 30 fps on the Switch is the present interval, not GPU load: the log's `present interval set by the game 2` and `interval 2 100 %`, with GPU busy 0.4 to 1.6 ms a frame (Konkr Pocket FIT, Turnip T30).
- The interval comes from Unity's quality settings: the window code at `main+0xdcc4e4` reads `[QualitySettings + 0x20]` (the level array), the current index at `+0x64`, and `vSyncCount` at `+0x88` of a 0x100-byte level, clamped to at least 1. `QualitySettings` is manager 11 of Unity's manager table: `GetManagerFromContext` is `main+0x85ad80` (table at `main+0x6e3fd0`), so the QualitySettings pointer lives at `main+0x6e4028`.
- Nothing else holds the rate: with `DM_PRESENT_INTERVAL=display` in `env-<title>.txt` (the host presents one frame a display tick whatever interval the game asks) the game ran at 59.5 to 61 fps for minutes of play, so the profile sets `present_interval display` and `fps_limit 60`. Measured 2026-12-12; the panel moved between 60 and 144 Hz and the window stayed 60. Picked down to 30 in the in-game panel it held 30.0 fps steadily (`main: frame limit 30 fps`, GPU busy 2.4 to 4.1 ms a frame, 0 `[RED]` lines).
- The timed walk (2026-12-12): 3 s of the left stick held right from the same spot ends pixel-identical at 60 and at 30 fps (the two shots differ 0.0 %, against 5.1 % from the start), and a 3 s walk back at the same rate returns to within 1.1 % of the start: the game steps by elapsed time, so the cap changes smoothness, not speed. `Application.targetFrameRate` was not located: the managed metadata is not plaintext, so Il2CppDumper cannot name methods in this build.

## Open

- The system driver run; the memory peak and the `# guess` keys.
- SDK 20.5.28, not the SDK 16 the host's NVN object sizes and API version were built on (`games/01003DC0144B6000` and the rest): the sizes and the version the game passes to `nvn*` calls need checking one by one on the first run (`peanuts-docs/reference/nvn-objects.md`).
- The smoke route (`smoke.tsv`): a video of a run with its log for the maintainers to write it from, or the route from the first device run.
- A companion, if eden-duo-companions has one covering build `0943b1d2…`; not checked.
