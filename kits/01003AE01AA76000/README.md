# Fate/Samurai Remnant (`01003AE01AA76000`)

## Status

- Koei Tecmo's KTGL, Nintendo SDK 15, NVN.
- Builds: 1.3.2 (`v851968`). The preparation takes these versions only.
- Not run on a device in this app yet: only the profile checks passed.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
- The game's own dynamic resolution never lowers its scale. nx2android multiplies it by a scale of its host (a frame step in `patches.py`, `DM_DYN_SCALE`); that is not carried over, so heavy battles can fall below 30 fps. The resolution setting of the app is the way to lower the load.
