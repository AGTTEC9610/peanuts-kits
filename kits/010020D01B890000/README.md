# Apollo Justice: Ace Attorney Trilogy (`010020D01B890000`)

> **Cherry Native:** profile imported from Banana Native (`03effde7`) on 2026-12-19, not yet run in Cherry. It has never been run on Android: the status below comes from the Mac port.

Update 1.0.1 (`v65536`) over the base NSP. The collection uses Capcom's RE Engine on NVN, Nintendo SDK 15.3.2, Havok and Wwise. It loads `main`, `subsdk0` (NintendoSDK_movie) and `sdk` with the existing host and rewriter.

**Android (current): ported from upstream nxnative `5dfc86ae8`; not run on Android.** The profile and the notes below are upstream's (seedds/nxnative, commit `5dfc86ae8`): their status, measurements and open items are from the Mac. No readiness rows, so the launcher does not list the game as supported on Android. Upstream's `geo_pairs.tsv` and `mesh_pairs.tsv` are left out: upstream's own profile rules say a profile does not commit the split's `geo_pairs.tsv`, nothing in this tree reads either table, and the mesh table has no rows.

On an Apple M6 (macOS 27.2.1, Xcode 27.2), the collection created a save, accepted English in the language menu and rendered the title, all three game selections and the Museum menu. Apollo Justice: Ace Attorney played the Turnabout Trump intro movie and rendered the first playable dialogue in the courthouse lobby. Wwise started a six-channel output. The smoke test had no `[RED]` lines.

## What it needs

- The [profile](game.tsv) leaves 3.25 GiB for the heap, which covers the 3.14 GiB request seen at boot. The NPDM declares zero system resource memory.
- **Android:** the game sizes its heap as pool − used memory − bss and does not retry. The Android rewrite's three modules take 185.5 MB (0xb980000) beside a 2.5 MB bss, so with the default 64 MB of used memory `SetHeapSize(0xc9200000)` was refused (`[mem] SetHeapSize 0xc9200000 + modules 0xb980000 > app pool 0xcd500000`) and the game aborted in `nninitStartup` (AYN Thor, app 1.6.2, report #305). `mem_used 0xbd80000` (the image rounded to 2 MB, without its bss, plus 4 MB: `profile_guess.mem_used`) gives a 3.02 GiB heap (0xc1500000). Not run on a phone yet: whether RE Engine's own heaps fit in 3.02 GiB is open.
- The game sets near depth to zero at NVN device initialization. The profile carries that mode for offline pipeline building.
- RomFS contains `natives/NSW/runtime.args`, `re_chunk_000.pak` and `re_chunk_000.pak.patch_001.pak`. The existing [RE Engine SDF reader](../../../peanuts-docs/reference/shaders.md#sdf-definitions-in-re-engine-paks) found 9,717 shader keys and 11,173 vertex and pixel pairs. All 9,717 shaders compiled for Mac with Metal 32023.922 on chain `d1d792adc17b`.

## On the Mac

Build the base NSP and update together with `scripts/build_ipa_from_nsp.py <NSP folder> -k <prod.keys> --platform mac-app`. On first boot, dismiss the autosave notice and choose a language. Choose **Game Selection & Museum** at the title, use L and R to select a game, and choose **New Game**. The Mac keyboard's A button is J.

## Frame rate

**Open:** the game runs at its own 30 fps here. Upstream targets 60 fps since [`41cf6091f`](https://github.com/seedds/nxnative/commit/41cf6091f49215ffeeff89581a1bb94e3d4d0ce0): RE Engine's `MaxFps` (at `[main+0xa430e40]+0x43c` on 1.0.1, found from the frame loop and its accessors) is a float, and upstream's `dm/tools/fps_target.py`, the loader and `hle_fpslock.c` gained a float target (`fps_target_f32`) to write it. This tree's frame target writes an int32 only, so `fps_target 60` is not set in this profile until that host and rewriter change is ported.

## Open

- **The fingerprint powder does not show** (reports #525 and #529, Adreno 740, 1.7.0): the host named pixel shader `aacc006fdaec6fd0` as blended with a second source it has no module for. [`dual_want.tsv`](dual_want.tsv) now lists it; the picture is not checked on a phone yet, nor whether the puzzle then sees the finished print.
Only 1.0.1 was tested. Dual Destinies and Spirit of Justice were checked at their menus. Later gameplay, other Museum screens and iPhone gameplay remain unverified.
