# GOD EATER 3 (`01001C700873E000`)

Base version 2.5.1 (`v0`, NCM v720896), BANDAI NAMCO Entertainment, Nintendo SDK 6.4.2, NVN and CRIWARE. The host loads `main`, `subsdk0` (NintendoSDK_movie) and `sdk`. Engine not separately verified.

Profile made from a survey of the user's own `.nup`, read in place (no unpacking/extraction); **bring-up is still open** — no Mac, iPhone or Android run has been made.

## Identity

- Title ID / program ID `01001C700873E000` (NACP and NPDM `ACI0`), one `base` package, no updates or add-ons.
- NACP title `GOD EATER™ 3`, version `2.5.1`, publisher `BANDAI NAMCO Entertainment Inc.`.
- `main` 21.7 MB + 96.3 MB bss, `subsdk0` 3.6 MB, `sdk` 5.2 MB, `rtld` 7.4 KB; `nvnBootstrapLoader` in `main` and `sdk` (NVN); CRIWARE strings in `main`.
- `build v0 2.5.1` keyed by NSO build ID: `main=c0f144f5139f542ef1aedc8cdfe34251`, `subsdk0=16577266bb9797abf6029f85025f6d35`, `sdk=184751379007f9c50fc96ba4d26a5dca`.

## Memory

- NPDM declares **0 MB of system resource** (`sys_resource 0x0`, `IsVirtualAddressMemoryEnabled` false).
- `main` sets its own heap of at most pool − 64 MB − 96 MB of bss (96 MB `main` bss counted as used); no profile key from a boot yet.
- Initial keys from `dm/games/profile_guess.py` (provisional, refine on a real boot): `mem_reserve 0x100000000`, `mem_alias 0x10000000`, `mem_stack 0x10000000`, `app_pool 0xCD500000`, `sys_resource 0x0`.

## Files and shaders

- RomFS: 43 files, 15.17 GB; `romfs_marker resource/common/boot_config.ini`.
- `resource/target/nx/pack/mount/retail/archive*.pk` / `.pkh` / `.pfs` (CRI packs, `archive_patch10` overlay), CRI USM `.usm` videos under `resource/target/nx/video`, `config.ini` / `boot_config.ini`.
- NVN shaders are embedded in `main` as BNSH: `dm/gfx/tools/shader_split.py` read the `.nup` in place (no extraction) and found **4,735 shaders** (194 vertex, 4,537 pixel, 4 compute; 164 variation pairs; 4 compute answers in `shader_facts.tsv`), `shader_map.tsv` packages `vs_main.bin` / `ps_main.bin` / `cs_main.bin`, no PC shader pairing. `shader_groups` left empty (all sources are `main`).
- `pso_pairs.tsv` empty; `pso_manifest.tsv`, Android shader library and PSO prewarm not built yet.

## Found on this game

No recorded findings yet.
