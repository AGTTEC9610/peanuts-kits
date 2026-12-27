# Refunct (`01007A800D520000`)

## Status

- Unreal Engine 4.20, Nintendo SDK 6.4.0, NVN.
- Builds: 11.1 (`v65536`). The preparation takes these versions only.
- Reported there as **experimental**. Not run on a device in this app yet: only the profile checks passed.

## Differences from the source profile

- `tex_sparse_upload`: a sparse texture whose memory the game writes itself is uploaded here without a profile row.

## From the source profile (another app)

### Game version

- Base game plus update 11.1 (`v65536`), as separate NSPs in the game folder. The port was tested with both.
- RomFS is one `Refunct/Content/Paks/Refunct-Switch.pak` (pak version 7): 3,900 files, Zlib or uncompressed, index not encrypted, so the port splits its shaders with no device decode.

### Frame rate

- 60 fps on the Y700 with Turnip, held in handheld (1280x720): over 76 minutes (273,000 frames) the frame work was p50 16.5 ms and the GPU p50 7.4 ms, no frame of the last 300 was dropped, and the footprint was 931 MiB. The process's mapping count stayed at 4,871 → 4,917 over 73 samples (the kernel's limit is 65,530).
- In docked mode (1600x900 composite) the same port holds 40 fps: frame work p50 24.94 ms, GPU p50 9.78 ms, 10,793 presents over 4.5 minutes.

### Tested devices

| Device | GPU | Vulkan driver | Game version | nx2android | Result |
|---|---|---|---|---|---|
| Lenovo Legion Y700 TB321FU (Snapdragon 8 Gen 3, Adreno 750, Android 16) | Adreno 750 | Turnip (Mesa 26.2.3, `libvulkan.turnip.so`) | 11.1 (v65536) | `v0.5.0` | plays: the title and gameplay; 4.5 minutes docked at 40 fps (0 `[RED]` lines) and 76 minutes handheld at 60 fps with 0 dropped frames |

The device's own Qualcomm driver does not run the port: at frame 3 it dies in a compute pipeline compile (`CRASH sig=11 addr=0x48 pc=libllvm-qgl.so+0x463ed4`).

### Quirks and known issues

- The profile's memory keys come from the survey: the port has not run on the Mac host that checks the heap, and SDK 6's NVN object layouts have not been compared with the host's SDK 16 conversions.
- A Bluetooth A2DP route change while playing stalls the audio device callback for about 200 ms (two `[RED]` lines); the host's silent sink stands in and the AudioUnit restarts, and the callbacks afterwards had no underrun.

## Open

- A first run on a device: start, menus, play, a save, and the frame rate.
