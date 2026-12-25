# Kirby's Dream Buffet (`0100A8E016236000`)
<!-- games table row: sdk=13.3.0 | engine=HAL Laboratory's engine (NintendoWare) -->

Base game 1.0.0 (v0), no update known. SDK 13.3.0, HAL Laboratory's own engine on NintendoWare with NVN, the same family as [Kirby's Return to Dream Land Deluxe](../01006B601380E000/README.md) and [Kirby and the Forgotten Land](../01004D300C5AE000/README.md). Modules `main`, `subsdk0` (the WebM movie module) and `sdk`.

## Status

Current: plays on Turnip with placed memory maps. 3D runs at 30 fps, the game's own pace; menus and movies run at 60. On a driver without placed maps it slows to a few frames a second (Found on this game, below).

Known, open: on Turnip R28 A650 Compat in handheld mode, starting a race (Battle Mode, 1 player, Single Race) resets the whole phone. Docked, or on TurnipZ v0.5.0, it does not (Found on this game, below). One docked run on R28 ended in a GPU hang, which closed the game and left the phone running.

## Tested on

2026-12-12, Retroid Pocket 5 (Snapdragon 865, Adreno 650, 7.5 GiB, Android 13), main `82af4e16…` (`game build ID: 82AF4E16BBC0BEC8`), firmware fonts in the app, started from the library:

| Driver | Result |
|---|---|
| Turnip R28 A650 Compat (Mesa 27.0.0-devel `22c08cc53b`) | `placed maps yes`. Two 3D scenes at 30 fps (frame p50 33.3 ms, p95 33.5 ms), menus at 60, worst frame 150 ms, no crash in 55 s. GPU 19-21 ms a 3D frame |
| TurnipZ v0.5.0 | Boots and plays, `placed maps no`. 3D at 11-40 fps in the first scene and 0.6-2.3 fps in the second, frames up to 4 s; no crash in 115 s |
| System (Vulkan 1.1.128) | Black screen: the readiness check fails (`the replay needs 1.3`). The phone's own driver runs no game |

2026-12-13, same phone, test app at `ee8e05f1`, handheld (`DM_OPMODE=0`), Battle Mode > 1 player > Sweet > Single Race, about 20 s after the choice:

| Driver | Result |
|---|---|
| Turnip R28 A650 Compat | The phone resets 2 to 3 s after the choice, every time: 6 of 6 runs with UBWC on, counting the runs that changed other settings (Found on this game) |
| Turnip R28 A650 Compat, docked (`DM_OPMODE=1`, output 1920x1080) | The race starts, no reset |
| TurnipZ v0.5.0 | The race starts, no reset. Menus at 30 fps, 15 fps while the race loads |

2026-12-24, same phone, `dev` of 0.2.3 at `810fbedd0` with this profile built in, the game built on the phone (74 s), Turnip R28 A650 Compat, docked at 1920x1080, each run from a fresh pipeline cache. A script played Single Race over and over:

| Run | Result |
|---|---|
| 14 minutes from the first race, screenshots taken with `adb exec-out screencap` | Six races with their results, about 10 minutes of it play. No crash and no reset. 3D frame p50 33.3 ms, p95 33.6 ms (medians of the 300-frame windows), slowest frame 189 ms. Peak footprint 3,323 MiB |
| Screenshots taken via ADB with the `DM_CTL` command | GPU hang in the second race, about 3.5 minutes after the first one was chosen: `vkWaitSemaphores -4 (the device is lost)`, 0.18 s after taking a screenshot. The host closed the game and the phone did not reset |

## Builds

| Module | Build ID |
|---|---|
| `main` | `82af4e16bbc0bec8df70cd03e99bfc8c` |
| `subsdk0` | `7e9f31f59e001cf5d9b546ffb233f480` |
| `sdk` | `2bf3519216f5b9d3e8ce26863c2e98b6` |

## What it needs

The profile is the survey's guess (`games/profile_guess.py`, on Linux) with the siblings' memory layout. No code is cut and no run-time key is set.

| Setting | Why |
|---|---|
| `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000` | the survey's heap guess with the siblings' stack region and pool; not measured |
| `sys_resource 0x0`, `address_space 39` | from the NPDM |
| `modules main subsdk0 sdk` | `subsdk0` is the movie module |

## Shaders

4,503 shaders (3,169 pixel, 1,320 vertex, 14 compute) in HAL's `.cmp` containers under `gfx/`, `ptcl/` and `lyt/`, the loose `shader/` files and `main`. All translate, and every module is valid for `spirv-val`.

## Found on this game

- On Turnip R28 A650 Compat in handheld mode, starting a race resets the phone (Retroid Pocket 5, Adreno 650). The PMIC reports "Power-on reason: Hard Reset and 'cold' boot" and a PS_HOLD power-off. The kernel runs with `reboot=panic_warm`, and the kernel log has no line in the 90 s before the reset, so this looks like a watchdog reset after the GPU or a bus hung rather than a kernel panic. It still resets with `TU_DEBUG=sysmem`, `TU_DEBUG=nolrz`, `DM_VK_UBWC_RAWVIEW=0`, `DM_VK_IMG_FAMILY=0`, or with the draws of vertex shader `19d3304e3e579985` dropped (`DM_VK_BISECT`). It does not reset with `TU_DEBUG=noubwc`, with `DM_VK_UBWC=0`, docked, or on TurnipZ. So the race uses a UBWC-compressed colour image in handheld mode that this driver cannot handle; which image is not known yet. The fix belongs in the host.
- Without placed maps the host gives the GPU the game's pools through exported memory, and this phone maps exported memory uncached for the CPU (116 ns a dependent read, 2.8 ns for the same memory type not exported). The game's script interpreter (`main+0x7f0d44`, about 60 % of each game thread in a `simpleperf` profile) then stalls on every bytecode fetch. The fix belongs in the host; this profile needs nothing for it. TurnipZ v0.5.0 lists `VK_EXT_map_memory_placed` without `VK_KHR_map_memory2`, so the host cannot use its placed maps.
- The game paces 3D at 30 fps with HAL's frame timer, which steps by elapsed 1/60 s ticks (`main+0x636970`). The host's audio follower counts each frame as 1/60 s, reads the pace as 0.5 and holds the sound 1 % slow in 3D ([the same miscount](../../peanuts-docs/reference/audio.md#sound-held-1--slow-in-a-game-on-an-elapsed-time-frame-step-under-a-cap-android)).
- `[RED] more than 64 font engines`: the game makes more font engines than the host's tables hold (`hle_fontll.c`). No crash or missing text seen.

## Open

- The phone reset on Turnip R28 in handheld mode at a race (Found on this game, [peanuts-native#3095](https://github.com/igawa6/peanuts-native/issues/3095)): find the image and fix it in the host.
- The GPU hang in a docked race on Turnip R28: seen once. 18 earlier screenshots in that run went well, so whether the screenshot caused it is not known.
- A run on a Qualcomm driver with Vulkan 1.3, and on another phone.
- Memory not measured; local and online play, the movie and later stages untested.
- The [smoke route](profile/smoke.tsv) stops at the title and does not reach play.
