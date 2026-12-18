# Releases

Kits are released here, apart from the app. A release is a GitHub release named `kits-YYYY.MM.DD` (`.2`, `.3` for more on one day). It
holds every kit that is new or changed since the release before, and three files about all of them:

- `feed.json`: what the app reads. One entry per released kit: title ID, name, kit version, tier, ABI, SHA-256, its download address and
  the oldest app it needs. An unchanged kit keeps the address of the release that first carried it, so every release's feed lists every kit
  and only new kits are uploaded.
- `feed.json.sig`: the feed's Ed25519 signature by the release key.
- `delegations.toml` and `revocations.toml`: the root-signed trust lists of `trust/public/`, so a phone learns a new release key, or a
  revoked one, with the feed. Each carries a serial; the app refuses an older list than one it has.
- `index.json`: this repository's record of the same kits (file, size, digests, release tag), which the next release and Kit rules compare
  against: a kit whose files changed but whose version did not is refused.

The app reads `https://github.com/davdxpx/peanuts-kits/releases/latest/download/feed.json`: only the latest published release, never a
draft. A kit says the oldest app it needs (`[abi] min_app`); an older app shows that instead of the kit.

## Making one

On a computer with gh signed in as a maintainer, in a checkout of this repository:

```sh
sh scripts/release.sh --dry-run   # the tag and commit it would release
sh scripts/release.sh
```

1. It makes the draft release on main's newest commit, with your own gh, and starts the **Release** workflow for it.
2. The workflow waits for an approval of the environment `kits-release` (the link is printed). Approve it.
3. The workflow checks every released kit (the rows of `catalog/games.tsv`), packs and signs them, checks that each opens as Official with
   the app's root key, writes the feed, signs it, writes the index and the notes, and uploads what is new to the draft.
4. The script shows the draft. Read the notes (they come from the kits' `NOTES.tsv`); edit them on GitHub if you want. Say `y` and it is
   published; phones see it from then on.

## Taking a kit back

A release is never deleted and its files never replaced: phones may already have them. To undo a kit version, release a newer one with the
old files (a new row in `NOTES.tsv`: `changed	Back to the kit of 1.3.2, while ... is looked at.`). To stop offering a game's kit, take its
row out of `catalog/games.tsv`: the next feed has no entry for it, and phones keep the kit they have.

## A new game

A kit folder is checked from its first pull request; it is released once a maintainer adds its row to `catalog/games.tsv` (order, the name
players know, companion, contributors). That row is what puts it into the next feed, the Supported games page and the issue forms.
