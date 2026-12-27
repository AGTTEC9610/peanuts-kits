# The kit folder

Every kit is one folder, `kits/<title ID>/` (16 upper-case hex digits; the cross-game fix kit is `kits/fixes/`). It holds the archive's
files where the archive holds them, and three things that stay in this repository. `kitctl pack` makes the `.pnk` from it, the same bytes
every time.

| Path | In the .pnk | What it is |
|---|---|---|
| `kit.toml` | yes | The manifest (`pnk/1`): name, version, authors, `[abi]`, `[game]`, one `[builds."<version>"]` per game version, `[capabilities]`. No `[modules]`: `kitctl pack` writes it from the files. |
| `profile/game.tsv` | yes | The game profile ([every key](../reference/game-profile.md)). The app's packer reads it. |
| `profile/runtime.toml` | yes | `game.tsv` in pnk-profile's form (`pnk-runtime/1`), which the app compiles into `profile.bin`. Written by `kitctl runtime`; `kitctl check` refuses one that says something else than `game.tsv`. |
| `profile/patches.tsv` and the files its rows name | yes | The patch tables ([game patches](../agents/game-patches.md)). |
| `profile/smoke.tsv`, `profile/*.tsv`, licences | yes | The smoke route, the profile's other tables, and the licence of anything a table was made from. |
| `shaders/base/` | yes | The shader chain's tables: `shader_map.tsv`, `shader_pairs.tsv`, `shader_facts.tsv`, `shader_edits.bin`, `shader_edits_optional.bin`, `shader_first.tsv`, `pso_*.tsv`, `bf_want.tsv`, `vk_delta.tsv` and the others. |
| `compat.toml`, `compat/`, `display/`, `seeds/`, `ux/` | yes | Optional modules ([portable .pnk kits](../development/pnk-kits.md)): device reports, the fix table, screen fill, prewarm seeds, controller layouts. |
| `README.md` | no | The game's notes: what it is, what works, what was checked and on what. |
| `NOTES.tsv` | no | The kit's versions and what each changed ([below](#notes)). |
| `tests.toml` | no | Who played the game with the kit, on what, and how far: [how far tested](how-far-tested.md). |
| `extra/` | no | What no kit carries: code (`*.py`, which the app's own tools carry), `vk_programs.bin` (a release's prewarm input list), `pc_build.tsv` (the PC builder's), `mod_ports/`. |

A profile of Peanuts Native (`games/<title ID>/`) became a kit folder by these rules (`kitctl import`): `README.md` stays, `vk_prewarm.bin` goes to
`seeds/`, code and the remaining release inputs go to `extra/`, the shader chain's tables to `shaders/base/`, everything else to `profile/`. `kitctl verify-import` proves for every
kit that each file of its profile is in its folder, byte for byte.

## kit.toml

Change by hand: `name`, `version`, `released` (the date of the version), `authors` (GitHub logins), `[game]`, `[builds]` (one table per game
version: `main` and `sdk` build IDs from the log, `status` one of `supported`, `experimental`, `untested`: [how far tested](how-far-tested.md#status-in-kittoml)), `[capabilities]`.
`core_api`, `profile_schema` and `shader_chain` of `[abi]` are the same for every kit and move with
[core.lock](../maintainers/core-lock.md). `engine_baseline` is the `baseline` of `game.tsv` (left out without one). `kitctl check` refuses
another.

A kit that does not work without something newer than the first app that reads kits names it:

```toml
[abi]
min_app = "0.2.4"
needs = ["fix.some-name"]
```

- `needs`: names from [catalog/features.tsv](../../catalog/features.tsv), formatted as `<area>.<feature>` (for example `kit.*`, `nvn2.*`, `hid.*`, `friends.*`, `rewriter.*`, `movies.*`, `arch.*`). The app has its own list and takes the kit when it has them all,
  whatever its version is called. So a kit runs in a build from source that already has the fix. Name only what the game does not start or
  play right without, and omit features already in `core.lock`'s `min_app` (`0.2.3`: `kitctl check` refuses base features in `needs`). A `game.tsv` key that an older app does not know must be named, and `kitctl check` says which.
- `min_app`: the first release with all of them, from the same table: words for the player. Without `needs` it is `core.lock`'s, except that `engine_baseline >= 4` requires at least `"0.3.0"` because `0.2.3` supports up to epoch `3`.

A player whose app lacks something keeps the newest version of the kit that works there, and the app says which one waits for its update.
See [Feature gates and architecture gating](../development/feature-gates.md) for how `[abi].needs`, `FEATURES`, 32-bit builds, and UI refusals work together.

## Notes

`NOTES.tsv` is the kit's history, newest first, in the words players read in the app and in the release notes. Columns are separated by
one tab:

```text
# kit notes	format 1
known	An issue players should know, for as long as it is true.
version	1.4.1	2026-12-20	0.3.0
fixed	Wheels on extra cup tracks no longer glow white.	your-login	123
version	1.4.0	2026-12-09	0.2.0
new	Play together on the same Wi-Fi.	login-a,login-b	1225,1226
```

- `version`: the version, its date, the app line it was made for.
- Under each version, one row per change: its kind (`new`, `fixed`, `changed`, `shaders`, `game` for a new game version, `not` for something
  taken out, `about`), the text for players, the authors (GitHub logins, comma-separated) and the pull requests (numbers, comma-separated).
- `known`: a known issue, above the versions, for as long as it is true.

## Versions

Every change of a kit's files is a new version, `X.Y.Z`: Z for a fix, Y for something new (a feature, a game version, new shaders), X when
the kit needs a newer app than before. The newest `version` row of `NOTES.tsv` and `kit.toml`'s `version` are the same. Kit rules refuses a
released kit whose files changed while its version did not, and a release refuses a version that is not newer than the one released.
