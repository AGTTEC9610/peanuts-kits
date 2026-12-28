<p align="center">
  <img src="../images/peanuts-native.svg" width="126" height="126" alt="Peanuts Native">
  <img src="../images/x.svg" width="56" height="126" alt="x">
  <img src="../images/mistel.svg" width="126" height="126" alt="Mistel">
</p>

# Make a kit

A kit is made from your own dump of a game you own, tested on a device, and sent as a pull request that changes one folder,
`kits/<title ID>/`. Once a maintainer merges it, the next release signs it and every phone with the game gets it.

## What you need

- Your own dump of the game (base game and the update the kit is for), made with your own console.
- A device with the Peanuts Native test app, and its log (Settings › Help › Share log).
- [Mistel](https://github.com/davdxpx/mistel) on a computer: it reads the dump, finds the game's engine, build IDs and shaders, and its
  Kit Studio exports a kit folder.
- kitctl, this repository's tool: `cargo build --release` in `tools/kitctl` (Rust 1.85 or newer), then `tools/kitctl/target/release/kitctl`.
  Every command is in `kitctl help`.
- A **Kit in progress** issue, so no one does the same game twice. Search the open ones first.

## The way

1. **Bring the game up.** The [agents' guide](../agents/README.md) goes step by step: [extract](../agents/01-extract.md),
   [survey](../agents/02-survey.md), [bring-up](../agents/03-bringup.md), [graphics](../agents/04-graphics.md),
   [debugging](../agents/05-debugging.md) and the [dev loop](../agents/06-dev-loop.md). [The game profile](../reference/game-profile.md) lists
   every key of `game.tsv`, [symptoms](../agents/symptoms.md) what a symptom has meant before, [game patches](../agents/game-patches.md) how
   patches are written.
2. **Make the folder.** Mistel's Kit Studio exports it, or start from the kit of a game on the same engine. [The kit folder](kit-folder.md)
   says what goes where; [what a kit holds](what-a-kit-holds.md) what may not.
3. **Check it.** `kitctl runtime <title ID>` writes `profile/runtime.toml` from `profile/game.tsv`; `kitctl check <title ID>` checks
   everything a phone will check, and more. Fix what it names until it says the kit is good.
4. **Try it on the device.** `kitctl pack <title ID> --out dist` writes `dist/<title ID>-<version>.pnk`. Copy it to the device and pick it
   under Library › Kits › Use a kit file (or on the game's Not Supported Yet card). An unsigned kit is a local one: the app shows what it may
   change before it takes it. Build the game and play it; the [new-kit checklist](../../.github/PULL_REQUEST_TEMPLATE/new-kit.md) says what a
   reviewer wants to know. Put how it went into `tests.toml`: [how far tested](how-far-tested.md).
5. **Send the pull request** to `dev`, with the [new-kit form](../../.github/PULL_REQUEST_TEMPLATE/new-kit.md): add `?template=new-kit.md` to the
   compare page's address. Its checks build the kit again; the run's **kits** artifact is the kit as a phone would get it, for anyone who
   wants to try it.
6. **Review and release.** A maintainer reviews, asks the authors of a kit it changes, and merges. A maintainer adds the game to
   `catalog/games.tsv` when it is released; the next release signs it.

## Changing a kit

The same way, from step 3, with the [kit-update form](../../.github/PULL_REQUEST_TEMPLATE/kit-update.md). Every change is a new version:
a row in `NOTES.tsv` and the same version in `kit.toml` ([The kit folder](kit-folder.md#versions)). Its authors are asked to review.

## When the app is the cause

A kit makes a game better than it is on the console; it should never be what makes a game work. When a game needs a key or a `DM_` switch
to draw or run at all, the cause is in the app's core: open a **Core fix request**, keep the key in your kit meanwhile, and link the issue
in your pull request ([core-to-kit contract](../development/core/core-kit-contract.md)).
