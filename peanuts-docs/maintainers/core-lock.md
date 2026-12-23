# Moving the core

`core.lock` names what every kit is checked against:

- `[peanuts_native]`: the app commit whose game profiles were imported, and whose rules the kits follow;
- `[pnk_crates]`: the `.pnk` reader of that app. `tools/kitctl/Cargo.toml` pins the same commit; kitctl refuses to run when they differ;
- `[abi]`: what every `kit.toml` names in `[abi]`. Kit rules refuses a kit that names anything else. `min_app` is the first app that reads
  kits, and stays: a kit that needs a later feature says so itself (`needs`, [catalog/features.tsv](../../catalog/features.tsv)).

The **Core watch** workflow keeps one issue open while the app has moved: game profiles that changed there (while profiles are still in the
app's `games/`), or a new pnk-crates pin of the app.

## A move

One pull request (label `tooling`, every kit checked by Kit rules):

1. A new pnk-crates pin: the commit in `core.lock` and the four `rev =` of `tools/kitctl/Cargo.toml`, then `cargo update -p pnk` in
   `tools/kitctl` (Cargo.lock).
2. Game profiles changed in the app: `kitctl import <app checkout> --only <title ID>` for each (the app's large tables first: in its
   checkout, `python3 scripts/tables.py get`), `kitctl verify-import` with the same IDs, a `NOTES.tsv` row and version for each kit that
   changed, and `core.lock`'s commit.
3. A new ABI (`core_api`, `profile_schema`, `shader_chain`): `core.lock`'s `[abi]` and every `kit.toml`'s `[abi]`, a new
   version of every kit (their files changed), and a release once the app that reads it is out.

4. A new feature of the app that kits can need: a row in `catalog/features.tsv` with the name from the app's `FEATURES` and the release it
   comes with. No kit changes for it but the ones that use it.

Then `kitctl check` must say every kit is good.
