<!-- A change of one kit: kits/<title ID>/ only (CONTRIBUTING.md, "Changing a kit"). Every change gets a new version: a row in NOTES.tsv and the same
     version in kit.toml (Kit rules refuses a released kit that changed without one). -->

## The kit

<!-- The game, its title ID, the kit version before and after. -->

## What players get

<!-- In a sentence or two: the NOTES.tsv row's words. -->

## Checked on

- Device and driver: <!-- model, chip, Android version, each driver -->
- App: <!-- Peanuts Native version; the kit from this run's artifact -->
- Played: <!-- what, for how long, on the version this changes; and that the old problem is gone -->
- The previous version, for comparison: <!-- what it did at the same place -->
- Not checked: <!-- every item above that did not run -->

Attached: the log of a run with the new kit (Settings › Help › Share log).

- [ ] App requirements: if this update adds a dependency on any app fix, shader reader, HLE function, or feature not in `0.2.3`, it is listed in `catalog/features.tsv` and `[abi].needs` with matching `min_app` (not only noted in `README.md`)
