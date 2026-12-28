# Ultra Kaiju Monster Rancher (`01008E0019388000`)

## Status

- Engine not recorded, Nintendo SDK 13.3.5, NVN.
- Builds: 1.0.1 (`v0`). The preparation takes these versions only.
- Not run on a device in this app yet: only the profile checks passed.

## Patches

- offline start: nn::ssl::Context::Create answers success: the game's network start-up gives up the whole start when it cannot make an SSL context, which only online play uses.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
