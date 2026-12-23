# Dreadout
<!-- games table row: sdk=17.5.6 | engine=Unity IL2CPP, FMOD, NintendoSDK_movie -->

## Status

With `baseline 3`, built from this kit's `.pnk`, it plays at the game's own 30 fps on an 8 GB phone at the default settings (1x resolution, no RAM saver): 31.4 minutes on the Qualcomm system driver and 10.2 minutes on Turnip 27.0.0-R2 on 2026-12-23, each from a new save, no crash and nothing wrong in the picture. Before `baseline 3` the same phone needed the 0.5 render scale for a long session; those settings are still a way out if a phone runs out of memory.

The runs before `baseline 3`: the v131072 build (update 1.0.3) reached its frame loop on a Samsung Galaxy S23 (SM-S911B, 8 GB RAM, Android 16) with the Qualcomm system driver and with Turnip 27.0.0-R2. The longest sessions were about 35 minutes on Turnip (render scale 0.5, SGSR1, RAM saver off) and about 31 minutes on the system driver (render scale 0.5, RAM saver, native upscaler), both stopped by the player. Runs that ended when Android's low-memory killer ended the game process: the phone has 8 GB, below the README's 12 GB recommendation, and the game's PSS grew to 4.33 GB (system soak), about 4.70 GB (Turnip, 35 minutes: it plateaued) and 5.75 GB (Turnip, a shorter run) with up to 1.16 GB in swap. The game itself reported no crash; the digests show readiness PASS and no unexpected `[RED]` groups (13 expected Android stubs).

## Tested on

With `baseline 3`, 2026-12-23: Samsung Galaxy S23 (SM-S911B, 8 GB, Android 17), Peanuts Native `dev` `23a3e5f384d3`, built on the phone from the `.pnk`, default settings.

| Driver | Played | Frame rate | Frame time p50 / p95 | Dropped | Footprint peak | GPU memory peak |
|---|---|---|---|---|---|---|
| Qualcomm system driver | 31.4 min | 30 fps median | 33.34 / 35.45 ms | 980 of 51,990 | 1,519 MiB | 1,616 MiB |
| Turnip 27.0.0-R2 | 10.2 min | 30 fps median | 33.35 / 35.36 ms | 257 of 16,937 | 2,153 MiB | 1,546 MiB |

The rest of this section, Frame rate and Found on this game are from the runs before `baseline 3`:

- Device: Samsung Galaxy S23 (SM-S911B), Snapdragon 8 Gen 2 / Adreno 740, 8 GB RAM, Android 16 (SDK 36).
- Drivers: Qualcomm Adreno Vulkan Driver (system), Driver Build `3df4c357f0 / I515341007c`, Vulkan 1.3.128; and Turnip (Mesa 27.0.0-devel, `git-2648b2059f`), Vulkan 1.4.367, driver ID 18, through `DM_VK_DRIVER=Turnip_27.0.0-R2`.
- App/host commit `3fb16e37ac1d`, shader chain `f36b2a1bcf19`, Vulkan chain `67daf7a35f16`, profile `01000B202041A000`.
- Build ID from the logs: `1C0DA03A066F5B51…`, matching the survey's 32-hex ID `1c0da03a066f5b51e297e52372a4bd90`; sdk `38873c89d24e5d11020e8d0aafe51cab`, subsdk0 `540b08ec046f39a50014ed6cd9117eb9` from the survey.
- Runs: system soak `01000B202041A000-20261208-154214`; Turnip `...-162427` (12 minutes) and `...-213519` (35 minutes, stopped by the player); default settings `...-165000` (system) and `...-170236` (Turnip). Shorter attempts: `...-144743`, `...-150219`, `...-151223`, `...-152759`, `...-153513`.
- Set by the launcher, from the logs' env lines: RAM saver (`DM_MEM_FILEBACK_KINDS=shader,texture`) off in the first attempts and on from 15:11 on, off again in the 35-minute Turnip run; `DM_RES_SCALE` 0.75 in the 15:11 run, 0.5 in the runs at 15:42, 16:25 and 21:35; native upscaler (`DM_VK_PRESENT_SGSR=0`) in the runs at 15:11, 15:42 and 16:25, SGSR1 otherwise.

## Builds

- v131072, display version 1.0.3.
- Other builds: not tested.

## Frame rate

- No cap rows in the profile and no fps choice in the launcher: the game runs its own 30 fps (method J).
- System soak: median 30 fps (26.1-34.1), `[vk] frame time` p50 33.34 ms, p95 35.49 ms, worst 959.86 ms; 52,523 frames presented, 1,025 dropped; 208 long frames.
- Turnip, 12 minutes: median 30 fps (11-34.5), p50 33.38 ms, p95 35.47 ms, worst 679.86 ms; 1,672 long frames.
- Turnip, 35 minutes (render scale 0.5, SGSR1, RAM saver off): median 30 fps (7.8-34.5), p50 33.34 ms, p95 35.04 ms, worst 853.36 ms; 205 windows; 2,222 long frames.
- The `[vk] frame time` windows and the whole-run `[longframe]` counter have different scopes; their p95 and counts must not be compared with each other.
- Game speed: not measured numerically (no clock comparison was made).
- Memory peak (process / GPU): 1510 / 2620 MiB on the system soak, 2124 / 2979 MiB on the 12-minute Turnip run, 2090 / 2527 MiB on the 35-minute Turnip run. PSS of `:game` went from 3.67 GB to 4.33 GB over the system soak (swap 0.1 to 1.16 GB) and from 3.72 GB to about 4.70 GB on the 35-minute Turnip run (a plateau from its fourth sample on, swap about 0.7-0.8 GB).

## Fast Prepare

- Full split with `DM_SPLIT_FILES`: 97 s on the first run, 68 s when rerun with the final `game.tsv` (726 RomFS files, 17,222 shaders). Targeted split (`DM_SPLIT_TARGETED=1`): 42 s (19 files). `shader_map.tsv`, `shader_facts.tsv`, `shader_pairs.tsv` and `pso_pairs.tsv` are byte for byte identical between the full and the targeted split.

## Found on this game

- Before `baseline 3` the 8 GB phone, not the game, was the limit: with the default 1x render scale and SGSR1 the game was ended by the low-memory killer after about 8.5 minutes (system driver) and 4 minutes (Turnip). At 0.5 render scale the system driver ran 31 minutes (RAM saver, native upscaler) and Turnip 35 minutes (SGSR1, RAM saver off); Turnip's PSS was the higher of the two.
- No graphics bug was seen in these runs.

## Open

- A 12 GB device was not available.
- `smoke.tsv`'s button frames are approximate (30 fps times the seconds of a phone capture); the exact frames need a smoke run on the Mac host, which this session did not have.
- Game speed was not measured; only one device and one build (v131072) were tested; the scenes played are not itemized here yet.
- No screenshots of a bug were captured (none was seen in these runs).
