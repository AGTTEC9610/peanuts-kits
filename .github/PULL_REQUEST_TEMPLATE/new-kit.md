<!-- A new kit: kits/<title ID>/ and nothing else (CONTRIBUTING.md, "A new kit"). Kit rules checks the format, the size and the notes; the run's
     kits artifact is your kit as a phone gets it. Here go the facts no script can check, each as what was run. -->

## The game

<!-- Its name, title ID, and the game versions the kit builds (display version and the build ID from the log). -->

## What players get

<!-- In a sentence or two. The same words go into NOTES.tsv's first version row. -->

## How it was made

<!-- Mistel (which version), kitctl import of a profile, or by hand; the engine family; anything a reviewer should look at first. -->

## Checked on

- Device: <!-- model, chip, RAM and Android version, e.g. AYN Thor, Snapdragon 8 Gen 2, 16 GB, Android 13 -->
- Drivers: <!-- each driver that ran, with its version; say which did not run -->
- App: <!-- Peanuts Native version, and how the kit was loaded (Library › Kits › Use a kit file, from this run's artifact) -->
- Build ID from the log: <!-- PN_BUILD_ID -->
- Played: <!-- minutes of play past the first scene, on each driver; title, menus, cutscenes and loading do not count; player control reached -->
- Frame times per cap: <!-- median and slowest frame times and the game speed at each cap the kit offers -->
- Memory peak: <!-- at the heaviest place played -->
- Not checked: <!-- every item above that did not run -->

Attached: the log of each run (Settings › Help › Share log) and the `vk_pipelines.keys` of each driver's run.

- [ ] App requirements: if the game depends on any app fix, shader reader, HLE function, or feature not in `0.2.3`, it is listed in `catalog/features.tsv` and `[abi].needs` with matching `min_app` (not only noted in `README.md`)
- [ ] A **Kit in progress** issue, if there is one: closes #<!-- number -->
- [ ] `catalog/games.tsv`: a row is added by a maintainer when the kit is released; leave it out
