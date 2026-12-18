<!-- kitctl, scripts, workflows, core.lock, the catalog or the docs. -->

## What changes

<!-- And why. -->

## Checked

- [ ] `cargo test --release` in tools/kitctl, if it changes
- [ ] `kitctl check` on every kit, if kitctl or core.lock changes (Kit rules runs it too): <!-- N of N kits good -->
- [ ] `python3 -m unittest discover -s tests`, `python3 scripts/catalog.py --check`, `python3 scripts/issue_forms.py --check`
- [ ] A core.lock move: the app's pnk-crates pin and the imported profiles are the commit it names
