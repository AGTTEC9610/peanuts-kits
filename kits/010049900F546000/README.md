# Super Mario 3D All-Stars (`010049900F546000`)

Update 1.1.4 (v393216), SDK 10.8.1. One game of four programs, as on the cartridge: this profile is program 0, the launcher (the menu and the soundtrack player: sead / agl / gsys with NintendoWare layouts on NVN, the opening and each tile's artwork as H.264 movies through the SDK's movie library in `subsdk0`). It starts the games with `oe::ExecuteProgram`, each in a new process through the launcher ([`hle_oe.c`](../../host/hle_oe.c)).

| Program | What it is | Here |
|---|---|---|
| 0, the launcher (this profile) | NVN, SDK 10.8.1 | NVN shaders from the shader tables BananaNative made (`shader_map.tsv`, 3,900 keys) |
| 1, [Super Mario 64](../010049900F546001/README.md) | Nintendo's N64 layer: recompiled MIPS in an NRO, the rest through a JIT plugin under `nn::jit`, on Vulkan | guest Vulkan, the host's `nn::jit` |
| 2, [Super Mario Sunshine](../010049900F546002/README.md) | NERD's Hagi GameCube layer: recompiled PowerPC in an LZ4-packed NRO, on Vulkan with shaders generated at run time | guest Vulkan |
| 3, Super Mario Galaxy | the Wii game built for **32-bit ARM** (its NPDM's 64-bit flag clear) on NERD's Hagi Wii layer, **on Vulkan** | no profile: the 32-bit path has no Vulkan bridge ([Program 3](#program-3-super-mario-galaxy)). Its tile shows "not supported yet" (`ProgramSwitchActivity.notReady`). [Super Mario Galaxy](../010099C022B96000/README.md), the later 64-bit release, has its own |

## What it needs

| Setting | Where | Why |
|---|---|---|
| 4 GB layout: `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`, `sys_resource 0x0` | `game.tsv` | `main` sets a heap of the pool − 64 MB |
| `modules main subsdk0 sdk` | `game.tsv` | `subsdk0` plays the menu's movies |
| `render_cond on` | `game.tsv` | the menu wraps its clears in conditional rendering; without evaluating it every frame is black (the default here too) |
| the extension font's rings | [`dm/tools/make_ext_font.py`](../../tools/make_ext_font.py) | the launcher takes U+E06B as its font's alternate character at boot without a null check (`main+0x63780` on 1.1.4): the stand-in draws a ring for every code point of U+E000-E1FF it has no icon for (also from BananaNative) |

BananaNative's `programs` key (`1=010049900F546001 2=010049900F546002`) is not read by this tree: each program is a profile of its own title ID, as Kingdom Hearts HD 1.5+2.5 ReMIX's and SONIC X SHADOW GENERATIONS'.

## Status

Not prepared or run on a phone here yet. On BananaNative (AYN Thor, Adreno 740, Qualcomm's driver and Turnip v27.0.0-R3) the launcher plays at 60 fps (the opening movie, the title, the menu with its movies and the soundtrack) and hands off to Super Mario 64 and Sunshine from a complete pack.

## Program 3, Super Mario Galaxy

Read from a player's own `.nup` of update 1.1.4 (`program/3/update/393216`, title ID `010049900F546003`, 2026-12-21; no game file was kept here):

- Modules, build IDs (first 16 bytes): `main` `1f1cb275438e7b0fc6bb2b3ccc7edc77` (bss 0x164bf760, about 357 MB: the emulated Wii memory), `sdk` `1b311275604e09eb7edb18727a97e51c`, `subsdk0` `87513fab3620601795556b0b894b73ed` (the movie library), `subsdk1` `ed41ac97838b20bd85a54e6d7a0f4263` (GLSLC), `subsdk2` `4141d0a75c8cb4f44763b6485ea8a52c` (`nn::pcm`), `subsdk3` `e9dd08f5194cddaeb8c67356fa5a9e98` (NVIDIA's OpenGL driver), `subsdk4` `67cbf90b3f82394207d70ee2dc38a2af` (NVIDIA's Vulkan driver). Every module is A32 code (no AArch64 `ret`, thousands of `bx lr`).
- The same layout as the 64-bit [Super Mario Galaxy](../010099C022B96000/README.md): Hagi (`hagi.config`: `Cpu` `Jit false`, `Statifier true`, the PowerPC code recompiled into `main`, no NRO), the Wii disc files in `data/`, `data/database/pip/pipelineDB.pip` and a Vulkan pipeline cache in `data/database/vulkan/`, so SPIR-V generated at run time. `main` imports about 100 `vk*` functions (from `subsdk4`) and no `nvnBootstrapLoader`.
- What is missing is not a profile but a piece of the host: a 32-bit game's imports go through the a32 bridge (`dm/host/a32/a32_host_app.c` `bind`, `dm/tools/a32/hostsigs.py`), which places arguments only for the host's `HLE_FORCE` functions (with NVN's arrays widened: kinds `S`, `E`, `M`). No `vk*` function is among them, and the guest Vulkan path (`dm/gfx/vk_android`) hands a 64-bit game's calls to the phone's driver as they are: from a 32-bit game every Vulkan struct (4-byte pointers, `pNext` chains, arrays of handles, dispatchable handles) would have to be widened on the way in and narrowed on the way out, for each of the ~100 functions, and the driver's callbacks and mapped memory kept below 4 GB. Without that, the first `vkCreateInstance` lands on a slot "no module defines it and the host does not replace it".
- After such a bridge, the rest looks like the 64-bit Galaxy's profile: `guest_vulkan` on the main build above, `baseline 4`, `modules main subsdk0 sdk`, `op_mode handheld`, `pad_layout full`, a 32-bit memory layout as New Super Mario Bros. U Deluxe's (`mem_reserve 0xe0000000` …, to be measured), and the launch parameter through the launcher as programs 1 and 2. Its core lock (`core_preempt lock_always`, the 64-bit Galaxy's water-level crash) may be needed too.

## Open

- The offline HTML page each game's pause menu opens (`web::OfflineWebSession`, `launcher_pause_menu.htdocs/html/<language>/index.html?game=…`) is the title's
  HtmlDocument content. Since 2026-12-21 (unreleased, untested on a phone) the importer keeps it as each package's `html/` folder
  ([NUP.md](../../../peanuts-docs/development/android/NUP.md), Offline web pages) and [`hle_web_session.c`](../../host/hle_web_session.c) shows it in a WebView over
  the game (`WebApplet.java`, a `window.nx` stand-in in `WebNx.java`), returning the page's messages and its `http://localhost/…` URL to the game; without
  the page (a `.nup` made before, so the game must be imported again) or when the WebView fails, the game carries on as in 1.5.8.
  First phone test (1.6.1 test build, Fold6, 2026-12-21): the page is program 2's update's (`program/2/update/393216/html`), it loads hidden and shows on
  Minus, Back closes it and the game goes on; the on-screen controls and taps did nothing, it covered the whole screen, and the game presented unpaced
  (about 2,000 fps) under it. What the page reads (its `js/index.js`): A as a `keydown` of key code 32 (the space bar's) on the focused item and the D-pad as
  the arrows' 37–40; B, X, Y, + and − from `navigator.getGamepads()[0]` (buttons 0, 3, 2, 9, 8) in a `requestAnimationFrame` loop, which is also the only
  place it goes to its callback URL; no click handlers; the body is 1280x720. Its choices: `http://localhost/continue?camera_h=…&camera_v=…&pump_v=…&fpcamera_h=…&fpcamera_v=…`
  (each `normal` or `reverse`, Sunshine's five; Continue, B, + and −), `http://localhost/return_to_launcher` (Game selection, Yes), `request_play_1p` /
  `request_play_2p` (Galaxy's co-op). The second round (unreleased, untested): `WebNx.SHIM` gives pad 0 and those key codes, a tap moves the page's own
  cursor to the item with the D-pad keys and then presses A (Right on an item with a normal / reverse value), Back and B press the page's B, the on-screen
  controls drive the page while it shows (a touch on a control stays the controls'), the page sits on the game's picture at 1280x720 scaled, and the game
  presents at 30 at most under it (`hle_fpslock.c`, `hle_web_page_shows`). Checked on the PC in headless Chrome with the page and the stand-in: tap Options,
  tap Camera (reverse), tap Pump, B, B → `http://localhost/continue?camera_h=reverse&camera_v=normal&pump_v=reverse&fpcamera_h=normal&fpcamera_v=normal`.
  Second phone test (2026-12-21): controls, Options, Right and B, B work and the camera setting comes back in the reloaded page's query; 30 fps under it.
  Left then: the page sat at the window's top left (it took the touchscreen's rectangle, but a guest-Vulkan game's picture is its own smaller view,
  `GameActivity.guestView`; now `GameActivity.picture`), its images were missing (the CSS asks `../../img/` from `css/`, which climbs to the site root: the
  console serves the `.htdocs` folder as the root, so `img/x.png` is looked up there too, `WebNx.underRoot`), and the hints' button icons were boxes
  (private-use characters of the shared font's extension: the page now gets the firmware's `nintendo_ext.ttf`, else the app's stand-in, as a web font for
  U+E000–E1FF). The view is now the picture's size with the page's viewport set to 1280 CSS pixels (no view scaling).

## Shader files read by Prepare

[`shader_files.tsv`](shader_files.tsv) lists the 7 RomFS files a full scan found shaders in, 1 more than `shader_map.tsv` names. From [BananaNative](https://github.com/Kaoz625/BananaNative/commit/72566c7ee) (Wick3dPhant0m, MIT), measured on an AYN Thor; its `shader_map.tsv`, `shader_pairs.tsv` and `shader_facts.tsv` are byte for byte the ones here.

It helps only when a dump's first, short scan would miss a pairing and every file would be read again: the short scan then reads these files too. A result that differs from the profile's tables still leads to the full scan. **Not tested in this app yet.**
