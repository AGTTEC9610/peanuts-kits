# TRIALS of MANA (Korean version) (`0100E2D00FE90000`)

## Status

- Unreal Engine 4, Nintendo SDK 8.2.0, NVN.
- Builds: 1.1.1 (`v1`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `small_vpool_sparse`: small virtual pools are always decided at their first mapping here.
- `alias_writable`: here the switch `DM_ALIAS_WRITABLE`, an option of this profile that is recommended (on).

## From the source profile (another app)

### Game version

- **update 1.1.1** (v196608) of the Korean release (성검전설3), with the game's 1 DLC. Other updates were not tried.

### Frame rate

- 60 fps in play on the tested device: frame work p50 16.7 ms, GPU busy 3–8 ms a frame, and the on-screen counter holds 60.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB321FU) | Adreno 750 | Turnip 26.2.3 | 1.1.1 | `v0.5.0` | plays: the logos, the prologue, the title, a new game with the character select, battles, a save |

### Quirks and known issues

- The DLC content, handheld mode and the chapters after the opening were not tested.
- The first screens take about 30 seconds from launch to the prologue.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
