# Rune Factory 3 Special (`0100E000191B4000`)

## Status

- Unity 2020.3 IL2CPP, Nintendo SDK 14.3, NVN.
- Builds: 1.0.4 (`v131072`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Tested with update 1.0.4 (v131072) on top of the base game. Other updates are untested.

### Frame rate

- Held at 60 fps (`pacing fixed60`): the adaptive governor does not step down. Game speed is the same at 30 and 60 fps (checked by hand), so the lock changes smoothness only. Measured in the town of Sharance: about 51% GPU busy, about 113% CPU and about 1000 mA at 60 fps; a 30 fps lock gave about 25% GPU, 71% CPU and 756 mA, with no late frames. No fidelity-neutral saving was found, so 60 fps stays as is.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Odin 2 (rooted) | Adreno 740 | Turnip (`vulkan.ad07xx.so`) | 1.0.4 | `v0.5.0` | plays: title, a new save, name entry, the first town |

### Quirks and known issues

- The name entry rejected every name ("This name cannot be used") until the profile set `DM_NGC_CONTENT_VERSION=1`. The host has no word list, so the filter's version read 0 and the game treated every name as blocked. Reading 1 fixes it. The row is a profile-scope switch, so no other game is affected.
- The game ran out of address space at boot with the default memory layout; `game.tsv` now sets an 8 GB alias region and a 2 GB pool.
- No graphical glitches seen. A 30 minute soak was not run.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
