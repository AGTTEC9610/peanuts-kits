# Grand Theft Auto: Vice City – The Definitive Edition (`0100182014022000`)

## Status

- Unreal Engine 4, Nintendo SDK 10.4.1, NVN.
- Builds: 1.0.8 (`v524288`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `ue_legacy_decode`: Unreal's compressed shader code is decoded on the phone here for every game.

## From the source profile (another app)

### Game version

- Update 1.0.8 (`v524288`). Other updates were not tried.

### Frame rate

- 30 fps, the rate the game asks for.
- Driving through the city can cause short stutters while new areas load, and loading a save stutters too.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| AYN Odin3 | Adreno 830 | Turnip 27.0.0-devel (git-2648b2059f) | 1.0.8 | `v0.5.1` | plays: a new game, the intro, the hotel, a loaded save, driving through the city (runs of up to 14 minutes) |

### Quirks and known issues

- The thin neon lines on some buildings, such as the Malibu club, look broken and flicker. This was not compared with a Switch.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
