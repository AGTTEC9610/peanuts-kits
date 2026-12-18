# Triage: the kit or the app

A game on a phone is the app and the game's kit together, and a report rarely says which of them is wrong. The issue forms ask the two
things that tell them apart, and `scripts/triage.py` labels from the answers when an issue is opened or edited:

| The report says | Label | Where it goes |
|---|---|---|
| It worked before a kit update, the app stayed the same | `suspect: kit`, `regression` | the kit's authors are asked in the bot's comment |
| The previous kit version works (Library › Kits › Use previous version) | `suspect: kit`, `regression` | the same |
| It worked in an older app version, with the same kit | `suspect: app`, `regression` | Peanuts Native, with `/app` |
| Both kit versions show it | none | likely the app, or what both versions share: read the log |
| The log is missing | `needs: log` | the reporter |
| An older kit than the newest | `outdated kit` | the reporter updates first |
| A creator's or an imported kit | `unofficial kit` | the reporter tries the official kit first |

## Reading the rest

The log names the kit and its version, the app version and the driver. Signs that point at the **app**: several games of one engine
family show it, it follows a driver or a device rather than a game, it is in a part every game shares (the overlay, audio, saves, the
library). Signs that point at the **kit**: it is one game, at one place, and it changed with a kit version; a key of the kit
(`game.tsv`) switches it. A game that only works with a kit key is the app's ([core fix request](../development/core/core-kit-contract.md)).

## Commands

A maintainer's comment that starts with one of these words:

- `/kit`: label `suspect: kit`, take `suspect: app` off.
- `/app`: label `suspect: app` and `moved: app`, and the bot's comment links a new Peanuts Native issue filled in with this one's text. Open
  it, link it here, and close this one. Nothing is posted there by the bot.

## Closing

An issue is closed when the kit version that fixes it is released (its pull request says `Fixes #<n>`; GitHub closes it on merge, so reopen
it if the release is still to come and say which), when the app issue it moved to exists, or when the reporter does not answer a question
for two weeks.
