# SUPER ROBOT WARS 30 (Korean version) (`0100ECB0129BE000`)

## Status

- Engine not recorded, Nintendo SDK 11.4.3, NVN.
- Builds: 1.2.3 (`v655360`). The preparation takes these versions only.
- Reported there as **playable**. Not run on a device in this app yet: only the profile checks passed.

## From the source profile (another app)

### Game version

- Update 1.2.3 (`v655360`), from the Korean SKU, as separate files in the folder: the base game and this update (the SKU ships them as one 14.24 GB XCI
  with 15 DLC; the tested install split it into NSPs).
- The console runs the update's Program NCA, and so does the port: the base game's code with the update's files parks on a black screen (the porting log in
  `android.tsv` has the thread dump).

### Frame rate

- 60 fps on the map, as on the Switch.
- 30 fps in battle, as on the Switch: entering a battle the game sets present interval 2 and sets 1 again when it ends. On the Y700 with Turnip the battle
  holds 29-30 fps (replay 0.3-4 ms a frame, GPU 15-20 ms); in the heaviest animations the GPU takes about 32 ms a frame and the game falls to 16-21 fps.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 TB321FU (Snapdragon 8 Gen 3, Adreno 750, Android 16) | Adreno 750 | Turnip (Mesa 26.3-devel, `libvulkan_freedreno.so`) | 1.2.3 (v655360) | `v0.5.0` | plays: the title and anniversary screen, the menus, a save loaded from the title, the battle map and battle animations, saving |

The device's own Qualcomm driver runs the port too, but its replay took 40-55 ms a frame in battle (6-15 fps); Turnip cut that to 0.3-4 ms.

### Quirks and known issues

- The battle's 30 fps is the game's own frame rate (present interval 2), not a port limit.
- The heaviest battle animations miss 30 fps on the Y700 (GPU about 32 ms a frame); the GPU's highest clock (DM_GPU_TURBO=1) is being tried for them.
- There is no 60 fps patch yet: the battle's frame rate and its clock would have to be raised together.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
