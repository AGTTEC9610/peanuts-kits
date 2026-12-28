# Tales of Berseria Remastered (Asian version) (`01003FD01F22E000`)

## Status

- Unity 2022.3.62f1 IL2CPP, Nintendo SDK 19.3.11, NVN.
- Builds: 1.0.5 (`v262144`). The preparation takes these versions only.
- Not run on a device in this app yet: only the profile checks passed.

## Patches

- Unity 2022 render queue: 127 wait-flag loads become load-acquires: the reader and the writer of Unity's threaded command stream each publish with a store-release and then read the other's wait flag with a plain load, which can run before the store on ARMv8: the wake is missed and the opening stops on a white screen; the same handshake as Unity 2018's, which the rewriter's own rule covers.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
