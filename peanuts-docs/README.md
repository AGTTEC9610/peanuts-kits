<p align="center">
  <img src="images/pnk.svg" width="128" height="128" alt="Peanuts Native Kits">
</p>

# peanuts-docs

The documentation of **peanuts-kits**, the home of every build kit of Peanuts Native. A kit (`.pnk`) is everything the app needs to know
about one game: how to build it, its shader tables, its runtime settings and patch tables, and what it was checked on. Kits are released
here, apart from the app, so a game can get better the day its fix is reviewed. Kits are made with Mistel: it reads your own dump, helps find what a game needs and exports the kit folder this repository holds
([Make a kit](creators/README.md)).

## Players

- [Kits for players](players/README.md): what a kit is, where it comes from, updates, and where a problem goes.
- [Supported games](players/supported-games.md): every game a released kit covers.
- [Report a test](players/report-a-test.md): tell others how a game runs on your device.

## Kit creators

- [Make a kit](creators/README.md): from your own dump to a released kit.
- [The kit folder](creators/kit-folder.md): what goes where in `kits/<title ID>/`, versions and notes.
- [How far tested](creators/how-far-tested.md): test reports, and what the app makes of them.
- [What a kit holds](creators/what-a-kit-holds.md): the zero game data rule and the format's limits.
- [The agents' guide](agents/README.md): bring-up, graphics, debugging and the new-game pull request, step by step.
- [The game profile](reference/game-profile.md): every key of `game.tsv`.
- Development pages from Peanuts Native, on what the app does with a kit: [New game](development/NEW-GAME.md),
  [Adding a game](development/adding-a-game.md), [Profile rules](development/profile-rules.md), [Build kits](development/BUILD-KITS.md),
  [Portable .pnk kits](development/pnk-kits.md), [Feature gates](development/feature-gates.md), [Core-to-kit contract](development/core/core-kit-contract.md),
  [Runtime config](development/core/runtime-config.md), [Testing on Android](development/android/TESTING.md),
  [Shaders on Android](development/android/SHADERS.md), [Validation](development/core/validation/README.md).

## Maintainers

- [Maintaining peanuts-kits](maintainers/README.md): reviews, the lanes, the settings this repository needs.
- [Triage](maintainers/triage.md): telling a kit's fault from the app's.
- [Releases](maintainers/releases.md): how kits reach phones.
- [Keys](maintainers/keys.md): the root key, the release key and their ceremony.
- [Moving the core](maintainers/core-lock.md): `core.lock`, the app's pnk-crates and imported profiles.

## Reference

[reference/](reference/README.md) holds the engine's reference pages (rendering, shaders, memory, threads, frame rate, the rewriter, packing),
from Peanuts Native, for whoever needs to know why a game behaves as it does.

The pages under `agents/`, `development/` and `reference/` are Peanuts Native's own pages on game profiles, kept here beside the kits; links
into the app's code lead to Peanuts Native. Where they name a profile file as `games/<title ID>/<file>`, it is in `kits/<title ID>/` here:
[The kit folder](creators/kit-folder.md) says where each file goes. Style: [STYLE.md](STYLE.md).
