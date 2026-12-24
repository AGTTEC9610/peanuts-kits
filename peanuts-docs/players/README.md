# Kits for players

A **kit** is what Peanuts Native knows about one game: how to build it from your own dump, its shaders, its settings and fixes. The kits of
every supported game come from this repository, signed, and the app keeps them up to date by itself, apart from app updates: a game can get
better without a new app.

- **Where they are in the app**: Library › Kits lists each game's kit, its version, its notes and where it came from.
- **Official** kits are the ones released here: reviewed, signed, and the app takes them without asking. A kit from a creator or a file you
  picked yourself shows what it may change before the app takes it.
- **Updates** come by themselves. A kit update that changes only settings applies at the next start; one that changes shaders or code asks
  you to build the game again.
- **Use previous version** (Library › Kits › the game) goes back to the kit before. If a game got worse with a kit update, this tells at once
  whether the kit is the cause: say so in the issue.

[Supported games](supported-games.md) lists every game a kit is released for, and how far each was played.
[Report a test](report-a-test.md): tell others how a game runs on your device.

## A problem

Pick the form at [New issue](https://github.com/davdxpx/peanuts-kits/issues/new/choose): **Game problem** while playing, **Build problem**
when adding the game fails, **Kit download or install problem** for the kit itself. The forms ask for the kit's version and whether the
previous one shows the problem too: that is what sends the report to the right people. Problems of the app itself (keys, firmware, the
library, drivers) go to [Peanuts Native](https://github.com/igawa6/peanuts-native/issues/new/choose).

Never attach game files, keys or firmware. Logs, saves and screenshots are fine.
