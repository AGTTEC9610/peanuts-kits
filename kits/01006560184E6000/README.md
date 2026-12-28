# Mortal Kombat 1 (`01006560184E6000`)

Base 1.0.0 (`v0`), SDK `15.3.2`, NVN graphics, Wwise audio, Havok, Bink movies, `NintendoSDK_movie` (`subsdk0`). NetherRealm's Unreal Engine 4 port with the mobile renderer (`SF_GLSL_SWITCH_MOBILE`).

## Status

**Provisional: not yet run on a device.** The profile was written on 2026-12-16 from the survey and a PC shader split; its memory keys are the survey's Unreal guess, the same as Dreadout 2's, whose `sdk` and `subsdk0` builds are this game's.

## Tested on

- Nothing yet. The first device will be a Samsung Galaxy Z Fold 6 (`SM-F956U`, Snapdragon 8 Gen 3 / Adreno 750).

## Builds

| Version | Display | `main` | `subsdk0` | `sdk` |
|---|---|---|---|---|
| `v0` | `1.0.0` | `08e8842919224d63e3b0e27c8cbcdb8f` | `368f01d5cb42f06cd125dc739d036719` | `8618895246b420329b77746b960a66ab` |

## Shaders

- RomFS: one pak, `MK12/Content/Paks/MK12-Switch.pak` (6.09 GB, version 11, 160,207 files, Zlib blocks, index not encrypted as far as `uepak.py list` needed).
- Two stored shader code archives in it: `ShaderArchive-Global-SF_GLSL_SWITCH_MOBILE.ushaderbytecode` (1,028 shaders) and `ShaderArchive-MK12-SF_GLSL_SWITCH_MOBILE.ushaderbytecode` (27,885). Every shader is an LZ4 block (Unreal 4.26 and later), so no Oodle decoder is needed: `uepak.py job` found 0 Oodle records.
- The split (`DM_UE_DECODE`, on Windows): `shaders: 27925 (compute 3434, pixel 18052, vertex 6439); sources game 26902, global 1023`; 6,439 vertex shaders are single-stage programs paired with a cover of 2 pixel shaders; 12,878 variation pairs.

## Memory

Not tested in this app yet. Peanuts Native's open pull request #2799 (5b1e60bfd, aaron4567891-prog) prepares only the programs whose draws missed for this game, at any RAM size. Its author measured on an AYN Thor (15 GB, Turnip), in a fight, 6.55 -> 4.63 GB resident and 2.09 -> 0.71 GB of malloc. That was version 1.29.0 with 73,665 programs in its list.

Here the option **Prepare shaders from gameplay** (`DM_VK_PSO_DRAW_ONLY=1`, on by default for this game) does the same. Expect less than the author's figures:

- This profile (1.0.0) lists 12,878 pairs, about a sixth. All of them pair a vertex shader with one of two cover pixel shaders, which the game does not draw.
- A phone under 10000 MiB of RAM never prepared the list: report 854 (7.3 GiB) has `0 programs of the profile`. Nothing changes there. Report 348 (10.9 GiB) has `12878 programs of the profile (12878 prepared)`; phones like that one get the change.

The cost: a fighter or a stage not drawn before can miss for a moment the first time; it is prepared at the next start. A parts cache made earlier with the whole list is started empty once (`vkpg_list_dropped`), or it would fill the same memory; only the programs learned in play are made again, behind Preparing shaders.

## Videos

Not tested in this app yet. Peanuts Native's open pull request #2797 (6880b478d, aaron4567891-prog) found why the Bink videos shake: the render thread wakes the decoder threads and submits the draw that shows their planes about 0.1 ms later; the decoders finish 2-5 ms after, so about one frame in ten was copied half decoded. Its author counted 20-80 bad frames a minute on an AYN Thor (Turnip, version 1.29.0), and about 4 with the change.

**Steady videos** (`DM_VK_VIDEO_SETTLE=1`, on by default for this game only) holds a submission up to 8 ms after the game made it, only within 250 ms of a copied video plane, and copies a plane again when the CPU wrote into it meanwhile. The hold ends early when the game waits for that work. Fights and menus are not held. To check: the intro and a story video with it on and off, their frame rate (the author saw 42-54 fps with a hold that did not end early), and the log's `submissions held` line.

## The bars at the bottom (not yet tried here)

Peanuts Native's pull request #2798 (7b6f1e3a) found that the meter bars sample
RGB_DXT1 textures with transparent texels, which Vulkan's BC1_RGB reads as opaque
black: a black background, flashing, and a block above the bar. An earlier build of
it showed them right on an AYN Thor (Turnip) with version 1.29.0; this profile is
1.0.0. `DM_VK_BC1_ALPHA` (**Meter bar fix**, on by default for this game only) does
the same. No preparation is needed again. To check: a story fight with it on and off,
and that no other picture gained holes.

## Open

- First boot, memory keys, frame rate cap and game speed (fighting games usually step by frame), Bink movies, both drivers.
