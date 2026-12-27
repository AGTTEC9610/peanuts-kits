# Five Nights at Freddy's: Security Breach (`01009060193C4000`)

## Status

- Unreal Engine 4, Nintendo SDK 17, NVN.
- Builds: 0.5 (`v262144`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `ue_legacy_decode`: Unreal's compressed shader code is decoded on the phone here for every game.

## From the source profile (another app)

### Game version

- Update v262144.

### Frame rate

- About 30 fps.
- The first time a new area or object shows, the game can stall for a short time (up to about 85 ms) while the graphics for it are made.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 (TB322FC) | Adreno 830 | system | v262144 | `v0.5.1` | plays: the title, the intro film, the first gameplay inside and outside Freddy, the save loaded after a restart |

### Quirks and known issues

- At the first start the game shows the Steel Wool EULA. Read it and accept it yourself; the game keeps your answer in its save.
- In the "Exit Freddy" close-up, Freddy's body can show black patches for a single frame (about 1 frame in 60). Normal play shows no black flashes.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- Its intro film ends only when the end-of-stream flag comes on an output of its own; the movie decoder here works that way for every game.
