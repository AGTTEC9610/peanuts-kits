# Contributing to peanuts-kits

Thanks for helping a game run better. Most contributions here are one kit: a new game, another version of one, or a fix. This page has the
rules a pull request is held to; [Make a kit](peanuts-docs/creators/README.md) walks through the work itself.

Pull requests go to **`dev`**: pick it as the base on the compare page, GitHub suggests `main`. A kit moves on to `main`, and from there into a release, once it has been built from its
`.pnk` file and played on a device ([from dev to main](peanuts-docs/maintainers/releases.md#from-dev-to-main)). If you can try the `.pnk` of
your pull request yourself, say so in it: that is the quickest way into a release.

## Issues

Use a form ([New issue](https://github.com/davdxpx/peanuts-kits/issues/new/choose)): Game problem, Build problem, Kit download or install
problem, Kit in progress, Core fix request, Kit tooling or docs problem, Question, Test report. Requests for new games are not accepted as issues.
Problems of the app itself go to [Peanuts Native](https://github.com/igawa6/peanuts-native/issues/new/choose).

## A new kit

- One pull request, one folder: `kits/<title ID>/`, nothing else (the `kit-lane`). The [new-kit form](.github/PULL_REQUEST_TEMPLATE/new-kit.md)
  (`?template=new-kit.md` on the compare page) asks what scripts cannot check.
- `kitctl check <title ID>` says the kit is good. Kit rules runs it again, against the latest release.
- Played on a real device, with the log attached: minutes of play past the first scene on each driver that ran; title screens, menus,
  cutscenes and loading do not count. A build that succeeds is not a game that plays.
- Your run is a report in `tests.toml` ([how far tested](peanuts-docs/creators/how-far-tested.md)).
- Any dependency on an app fix, shader reader, HLE function, or feature not in `0.2.3` goes into `catalog/features.tsv` and `[abi].needs` with matching `min_app` (and `engine_baseline >= 4` requires `min_app = "0.3.0"`), never only in `README.md`.
- `catalog/games.tsv` is left out: a maintainer adds the row when the kit is released.
- The rules a profile is held to, from Peanuts Native: [profile rules](peanuts-docs/development/profile-rules.md) (the smoke route, the
  standard set, the kit notes of a change) and the [new-game pull request](peanuts-docs/development/new-game-pr.md) (device evidence).

## Changing a kit

- A new version in `NOTES.tsv` and `kit.toml` for every change of its files ([versions](peanuts-docs/creators/kit-folder.md#versions)).
- After a `profile/game.tsv` change, `kitctl runtime <title ID>`.
- If the change requires an app fix or feature newer than `0.2.3`, add it to `catalog/features.tsv` and `[abi].needs` with matching `min_app` (`engine_baseline >= 4` requires `min_app = "0.3.0"`).
- The [kit-update form](.github/PULL_REQUEST_TEMPLATE/kit-update.md); the kit's authors are asked to review.

## What a kit holds

Data only, never the game, never keys, never code ([what a kit holds](peanuts-docs/creators/what-a-kit-holds.md)). Policy refuses the file
types; reviewers refuse the rest. A game that only works with a kit key needs a fix in the app: open a Core fix request.

## Tooling and docs

`kitctl` (Rust, `tools/kitctl`), the scripts (Python 3.11+, standard library only) and the workflows: one topic per pull request, with
its tests (`cargo test --release` in `tools/kitctl`, `python3 -m unittest discover -s tests`). Generated files (`peanuts-docs/players/supported-games.md`,
`.github/ISSUE_TEMPLATE/<n>_*.yml`) change through their script. Pages follow [STYLE.md](peanuts-docs/STYLE.md); repository text is English.

## Commits

- LF line ends; kits' tables keep their bytes (they are hashed).
- A commit carries the people who made it, nobody else: no AI tool as author, committer or co-author, no "generated with" lines, in commits,
  pull requests or comments. Policy refuses such a commit. You may use any tool to prepare a change, but you are its author and answer for it.
- No game data, keys or anything extracted from a game, in any commit, issue or comment.

## Licence

By contributing you agree that your contribution is licensed under GPL-3.0-only, as the rest of this repository.
