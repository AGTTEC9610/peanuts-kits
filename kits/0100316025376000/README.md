# Dome Keeper (`0100316025376000`)
<!-- games table row: sdk=21.4.7 | engine=Godot 4.3.1 (Blobfish, .hvp archives) -->

Update 1.0.1 (`v65536`). Godot `4.3.1 rc` with Blobfish's own NVN renderer and Nintendo SDK `21.4.7`. Modules: `main` and `sdk`, and five NROs in the RomFS (PlayFab and its libraries).

## Status

Starts and plays on an Adreno 740 with Turnip T30 at 30 fps, the rate the game asks for. Qualcomm's driver 512.676 leaves out the keeper and other sprites, so the profile recommends Turnip on Qualcomm drivers before 512.800.

## Tested on

- AYN Odin 2 (Adreno 740, 12 GB, Android 13), Turnip T30 (PurpleVK 26.3.0-devel, git-62ac221a33), game 1.0.1, 26 December 2026: kit 1.0.0 built on the device by a test build of Peanuts Native 0.2.3. One run of 14.7 minutes, played by hand, start and menus included: mining, upgrades and fights until the dome fell. 30 fps, median 33.33 ms, longest frame in play 91 ms (loads: 5.0 s at the start, 373 ms before the run), 5 of 26,388 frames dropped, at most 2,092 MiB, no crash.
- Game speed in the same setup, at 30 fps: real time. In a 16 s screen recording the Engineer's standing animation makes 12.01 steps a second; the game's files set it to 12 (`default` in the `keeper1` sprite frames). The host's own measure over the long run says 0.997.
- The same device and kit with Qualcomm's driver 512.676, 26 December 2026: four starts, none played past the loadout screen. There the keeper, the dome, the options' artwork and the button icon are missing; text and background are right. 30 fps, no crash. In the first start the main menu could not be passed.
- The profile had no `recommend` in these runs.

## Builds

| Version | Display | `main` build ID | `sdk` build ID |
|---|---|---|---|
| `v65536` | `1.0.1` | `f7892fe25ad0ba348ba8d98f766a0615` | `ab3835b2a37b1916e296f27e82dd4e36` |

## Files and shaders

- The RomFS holds three Blobfish `.hvp` archives: `boot.hvp`, `data.hvp` and `sound.hvp`.
- 359 shaders: 116 from `main`, 243 from the 122 SERZ packages `zoe/shaders/nx/*.zfx` in `boot.hvp`.
- `default.zfx` holds 64 vertex and 4 pixel shaders, so its variants are not one pair each. The split leaves them unpaired and pairs them as single-stage programs; the shaders themselves are all in the library.

## Memory

- These memory values are guesses that held for the run above: `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`.
- `mem_used 0x5a00000`: the rewritten modules take 86 MB. The game sizes its heap as total − used memory, so with the default of 64 MB `SetHeapSize` is refused and the game aborts in `nninitStartup` (`main+0x39c3c`).

## Open

- The missing sprites on Qualcomm 512.676. No change from `DM_VK_PUSH_DESC=0` at the start, nor live from `DM_VK_PASS_CLEARS`, `DM_VK_PUSH_DELTA`, `DM_VK_DRV_MEMO`, `DM_VK_PASS_KEEP` and `DM_VK_BAR_KEEP` at 0 or `DM_VK_DYN_FILTER=1`. The button icon fits the log's `NVN format 0x3b has no Vulkan format on this device`: RGB5A1 has no fallback where the driver lacks `A1B5G5R5`. The other sprites are not explained by it.
- Qualcomm drivers from 512.800 on.
- The base game without the update (v0).
- `smoke.tsv`: no route recorded yet.
