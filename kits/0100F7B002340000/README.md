# FIFA 18 (`0100F7B002340000`)

<!-- PEANUTS: a Peanuts Native profile and note (Banana Native has none for this title). -->

Base game 1.0.0 (v0), no update tested. SDK 3.4.0, NVN. EA's FIFA engine for the Switch (EA basekit: AssetStream, the RNA renderer `fifarna`, Apt UI, EAThread). Modules `main`, `subsdk0` (NVN's GLSLC, which `main` imports but never calls: `nn::gfx::detail::GlslcDll` is linked and unused) and `sdk`. The RomFS ships `fifazf.nss`, an unstripped ELF of `main` (symbols and DWARF), which makes every crash report and every disassembly readable by name.

Uses the EA BIG4 reader of `shader_split.py` (its shaders) and the profile key `image_raw32` (the close-up kits and faces).

## Status

**Plays whole matches at 60 fps on Turnip and on Qualcomm's system driver; faces in the kit preview and in some close-ups are wrong on both (see Open).** What ran ([Tested on](#tested-on)):

- AYN Odin 2, docked 1080p, default settings, `image_raw32 on`, a fresh pipeline cache before each driver's run (the run posted on pull request #98, 30 Nov 2026):
  - Import and Prepare on the phone, base game only: 16 min 5 s, no errors. The import took 910 s; Prepare took 55 s. Its targeted split read only `datax.big` (3 s) and gave 330 shaders, byte for byte the profile's tables (`sh_irradiance_prefilter.cs` `ad6448a83337e2ef` included). All 330 translated, and the 363 SPIR-V modules pass `spirv-val`.
  - On each driver, a whole Kick Off match (6-minute halves, about 10.5 minutes of play) plus the menus, training, the walkout, replays and celebrations: no crash, no `VK_ERROR` or device loss, no failed pipeline. The menus' text, the training arena, and the players, crowd, shadows, pitch and HUD in matches are right. The players show in replays, celebrations, the walkout and the goalkeeper's camera on both drivers.
- Retroid Pocket 6, 17 Nov 2026, test builds from before the host changes were split out: the menus with their text and whole matches at 60 fps at 1080p (docked; GPU about 10 ms a frame), with the players, crowd, shadows and rain right, on both drivers. On Turnip T30 the replays, celebrations, training, the goalkeeper's camera and the kit preview's faces were right as well; on Qualcomm's driver 0676.53 they are open items.

Frame rate: the game's own pacing (60 fps in play, 30 in replays and cut scenes). The profile offers no cap. On the Odin 2 (60 Hz panel; SurfaceFlinger's present intervals over each run of about 17 minutes, menus and replays included):

| Driver | Median | p95 | p99 | Slowest | 15 s windows, median / lowest | Game speed |
|---|---|---|---|---|---|---|
| Turnip 27.0.0-R2 | 16.67 ms | 16.67 ms | 33.33 ms | 366.7 ms | 56.9 / 47.7 fps | 1.00x (6.25 match minutes in 50 s) |
| Qualcomm `1a285a84ae` | 16.67 ms | 16.67 ms | 33.33 ms | 383.3 ms | 56.9 / 47.6 fps | 0.98x (6.50 match minutes in 53 s) |

With 6-minute halves, 6.25 match minutes take 50 s at full speed.

## Tested on

- AYN Odin 2: Snapdragon 8 Gen 2 (QCS8550), Adreno 740, 16 GB, Android 13 (API 33), 60 Hz panel. Turnip 27.0.0-R2 (`Mesa 27.0.0-devel (git-2648b2059f)`, Vulkan 1.4.367, through `DM_VK_DRIVER`) and Qualcomm's system driver (build `1a285a84ae`, Vulkan 1.3.128). Test app built from `dev` `ccce9f15` with this profile (build `53b4b25bbd39`).
- Retroid Pocket 6: Snapdragon 8 Gen 2, Adreno 740. Qualcomm's system driver 0676.53 and Turnip T30 (`26.3.0-T30-1.4.359`). Test apps built from this profile and the host changes it uses, before they were split into their own pull requests.

## Builds

| Version | Display | `main` | `subsdk0` (GLSLC) | `sdk` |
|---|---|---|---|---|
| `v0` | `1.0.0` | `36cffaaac1363c53a9aafb9488b502cd` | `83af90f1f9f3551423636eff2f123f00` | `a26029f675095f3910c45a9fef585bbc` |

## Files and shaders

- RomFS: EA BIG4 archives (`data0` … `data7`, `datax`, one per language, with `.bh` tables beside them). Their members are chunk-compressed (`chunkzip`, `chunzstd`); `datax.big`'s are also EASF-encrypted.
- 330 shaders (160 vertex, 160 pixel, 10 compute) from 189 NXSHADER effects (`.fxo`: an `NXSHADER` header and one whole GLSLC output each, a vertex + pixel program or a compute one) in `data/fifarna/shader.big` and `shaderboot.big` inside `datax.big`. All 330 translate and pass `spirv-val`.

## Memory

- Peak resident memory (`VmHWM`) over a whole match on the Odin 2: 1,527,928 kB (1,492 MiB) on Turnip 27.0.0-R2, 1,209,872 kB (1,182 MiB) on Qualcomm's driver.
- The memory layout (`mem_reserve`, `mem_alias`, `mem_stack`, `app_pool`) is the survey's guess. `mem_used` comes from the size of the Android rewrite (111.5 MB: `main` 86.2, `subsdk0` 14.4, `sdk` 10.9), as its line in `game.tsv` says.

## Found on this game

- **No shader container found:** the shaders are NXSHADER effects in BIG4 archives behind EASF and chunkzip ([reference](../../../docs/reference/shaders.md#nxshader-effects-in-ea-big4-archives-behind-easf-and-chunkzip)). `shader_split.py` reads the archive's table, then only the members named `.big` or `.fxo`; the EASF key is found in `main`'s code at split time and never stored.
- **Players and crowd drew black in matches:** `sh_irradiance_prefilter.cs` (the compute shader that bakes the spherical-harmonic lighting, key `ad6448a83337e2ef`) was missing from the map. SDK 3.4's GLSLC writes its control section 0x180 bytes longer than its +0x20 says, and the bytes after +0x20's length (float constants) passed as headerless compute code. `glslc_shaders` takes the output's own section header there (the Trails in the Sky rule, widened to code that starts with a scheduling word). 1 of the 189 outputs.
- **The menus had no text:** the glyph cache (`EA::Text::GlyphCache_RNA`, a 1024x1024 R8 linear texture) is filled first by a GPU copy and then by the CPU through `nvnMemoryPoolMap`. Fixed by the general rule that a GPU-written linear texture follows the CPU's writes once its copy-back has run (`vka_wbfollow.h`, found on Mario Tennis Fever's glyph cache).
- **Close-up kits and faces red with alpha 0, orange shadows:** the runtime texture compressors (`compress_bc1.cs`, `compress_bc3.cs`, `SportsRNA::Utility::DXTBatchJob`) load the composited RGBA8 textures with `SULD.D .B32`, and an `R8G8B8A8_UINT` view returns only the red byte ([reference](../../../docs/reference/shaders.md#raw-32-bit-loads-of-integer-storage-images-over-4-byte-textures-of-another-class)). This profile sets `image_raw32 on`.

## Open

- **Faces, on both drivers.** The kit preview's faces: black on Qualcomm's driver (0676.53 and `1a285a84ae`) from a fresh cache; on Turnip 27.0.0-R2, dark and yellow patches on first entry, and other textures (a club crest, magenta, kit stripes) on re-entry with warm pipelines. In close-ups (the walkout, replays, a celebration) a few players' and an assistant referee's faces show other textures (kit stripes, yellow-green) while the others in the same frame are right, on Turnip 27.0.0-R2 and on Qualcomm `1a285a84ae`. On Turnip T30 (Retroid Pocket 6) the kit preview's faces were right. Not looked into: the faces are composited at run time, like the kits that `image_raw32` fixed, and which texture they end up sampling is not known.
- **The crowd drew black for the first match on Qualcomm `1a285a84ae` from a fresh cache**, and right in the next match once the pipelines were cached. Not looked into; one guess is that a pipeline was not ready when the crowd's lighting was first baked.
- **Replays, celebrations, training, the goalkeeper's camera and similar close-up views: the players are not visible, on Qualcomm's driver 0676.53 (Retroid Pocket 6) only.** Turnip, and Qualcomm's `1a285a84ae` on the Odin 2, show them. They are drawn (with the pitch's pixel shaders skipped through `DM_VK_SKIP_FS`, every player shows, textured), but the pitch, drawn after them in the next render pass on the same targets with the same less-or-equal test, covers them. In a normal match the passes come in the same order and the players show, so the players' depth in these camera modes is wrong or lost there. Not yet found which part of that driver's handling of these passes does it.
- Not run: handheld mode (720p), an update, a companion, the Mac, penalty and free-kick cameras, a frame rate cap. Rain was seen only on the Retroid Pocket 6.
- `nvnCommandBufferSetSubpixelPrecisionBias` and `nvnQueueGetTotal*MemoryUsed` / `nvnQueueResetMemoryUsageCounts` are unimplemented (red lines, no visible effect).
