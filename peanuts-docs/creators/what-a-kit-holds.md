# What a kit holds

A kit holds what the app needs to know about a game, never the game. Every phone that gets a kit builds the game from the player's own dump.

**Never** in a kit or anywhere in this repository: game files or anything extracted from them (code, RomFS files, textures, models, sounds,
compiled shaders of the game), keys (`prod.keys`, `title.keys`), firmware, containers (`.nsp`, `.xci`, `.nca`, `.nup` and their compressed
forms), links to any of them. Policy and Kit rules refuse the file types; a reviewer refuses the rest.

**Yes:** the profile (`game.tsv`), patch tables (offsets, patterns, the bytes a patch expects and writes), the shader chain's tables (hashes,
names, pairs), runtime settings, smoke routes, device reports, the fix table and the SPIR-V of its fixes, screen-fill rules, controller
layouts, and the licence of anything a table was made from.

**No code.** A kit carries data only. A profile's Python (`patches.py`, `thread_cuts.py`) is in `extra/`; the app's own tools carry it, and
the app refuses a kit with a `.py` file. Patches the app should run go in typed patch tables.

## Limits

The app's reader ([pnk-crates](https://github.com/davdxpx/pnk-crates), the same code Kit rules uses) takes a kit within these limits:

| | Limit |
|---|---|
| The `.pnk` file | 64 MiB |
| All its files, unpacked | 256 MiB |
| One shader table (`shaders/**.tsv`) | 64 MiB |
| Any other `.tsv` or `.toml` | 16 MiB |
| Files | 4096 |
| A path | 512 bytes, `/` separated, no `..` |

A kit over a limit is refused by `kitctl check` with the file and its size.
