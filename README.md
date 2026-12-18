<p align="center">
  <img src="peanuts-docs/images/peanuts-native.svg" width="126" height="126" alt="Peanuts Native">
  <img src="peanuts-docs/images/x.svg" width="56" height="126" alt="×">
  <img src="peanuts-docs/images/mistel.svg" width="126" height="126" alt="Mistel">
</p>

# peanuts-kits

The build kits of [Peanuts Native](https://github.com/igawa6/peanuts-native): one signed `.pnk` per game, made with
[Mistel](https://github.com/davdxpx/mistel), reviewed here, and released apart from the app, so a game gets better as soon as its fix is
reviewed, not with the next app release.

A kit holds what the app needs to know about one game: its profile, its shader tables, its runtime settings and patch tables, and what it
was checked on. It never holds the game: every phone builds from the player's own dump ([what a kit holds](peanuts-docs/creators/what-a-kit-holds.md)).

| | |
|---|---|
| **Players** | [Kits for players](peanuts-docs/players/README.md) · [Supported games](peanuts-docs/players/supported-games.md) · [Report a problem](https://github.com/davdxpx/peanuts-kits/issues/new/choose) |
| **Kit creators** | [Make a kit](peanuts-docs/creators/README.md) · [The kit folder](peanuts-docs/creators/kit-folder.md) · [The agents' guide](peanuts-docs/agents/README.md) · [CONTRIBUTING.md](CONTRIBUTING.md) |
| **Maintainers** | [Maintaining](peanuts-docs/maintainers/README.md) · [Triage](peanuts-docs/maintainers/triage.md) · [Releases](peanuts-docs/maintainers/releases.md) · [Keys](peanuts-docs/maintainers/keys.md) |
| **Everything** | [peanuts-docs](peanuts-docs/README.md) |

## Layout

```text
kits/<title ID>/      one kit: kit.toml, profile/, shaders/base/, README.md, NOTES.tsv, extra/
catalog/games.tsv     which kits are released, in the Supported games order
core.lock             the app commit, its pnk-crates and the ABI every kit is checked against
tools/kitctl/         the one tool: import, check, pack, sign, verify, feed, notes
scripts/              catalog, issue forms, triage, lanes, policy, links, release
trust/                the public keys and certificates of the trust chain
peanuts-docs/         the documentation
.github/              checks, the lanes, triage, releases, issue and pull request forms
```

## Quick start

```sh
cd tools/kitctl && cargo build --release && cd ../..
tools/kitctl/target/release/kitctl check 0100152000022000          # check one kit
tools/kitctl/target/release/kitctl pack 0100152000022000 --out dist  # dist/0100152000022000-<version>.pnk, unsigned
python3 -m unittest discover -s tests                                # the scripts' tests
```

## Licence

GPL-3.0-only. Copyright (C) 2026 igawa6, davdxpx and contributors ([NOTICE](NOTICE), [LICENSE](LICENSE)).
