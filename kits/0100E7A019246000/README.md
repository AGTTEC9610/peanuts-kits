# Library Of Ruina (`0100E7A019246000`)

## Status

- Unity 2021.3.19f1 IL2CPP, Nintendo SDK 15.3.2, NVN.
- Builds: 1.03 (`v262144`). The preparation takes these versions only.
- Not run on a device in this app yet: only the profile checks passed.

## Patches

- start-up order: the option data is stored without waiting for the splash screen: the title's callback reads the option data that EntryScene.Update stores only once the splash screen ended; on a phone the callback comes first, the method throws and the game stays on the opening movie's last picture.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
