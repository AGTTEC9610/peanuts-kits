# Maintaining peanuts-kits

A few people keep this repository: the maintainers (davdxpx, igawa6) merge, and each kit's own authors review the changes of their kit.
A maintainer's review is required only where `.github/CODEOWNERS` names one: `CODEOWNERS`, `release.yml`, `trust/`,
the licence and security files, and a kit's code (`extra/`). Routine scripts, tools, `core.lock`, `catalog/` and kit data need green checks. Scripts and workflows do everything that can be checked, so a review is about what cannot: does the kit make the game
better, and was it played.

## Every day

- **Issues** with the label `triage`: the [triage](triage.md) bot has labelled them `suspect: kit` or `suspect: app` where the answers
  allow it and asked for a log where it is missing. Move what it could not tell with `/kit` or `/app`, then take `triage` off.
- **Pull requests**, the `kit-lane` ones first: one kit, nothing else, its authors asked by the bot. Kit rules, Policy and Docs have to be
  green; the form's "Checked on" has to say what was played, and how long. A kit lane pull request is merged with **Squash and merge** (one
  commit per kit change, the contributor as its author); tooling with **Rebase and merge**.
- **Releases** when a change players are waiting for has landed, or once a week: [releases](releases.md).

## Two branches

- **`dev`** takes every pull request. Green checks and a look at the change are enough; nothing on it reaches a player.
- **`main`** is what a release may be made of, at any time. A kit comes to it once it has been built from its `.pnk` file and played on a
  device: [releases](releases.md#from-dev-to-main).

## The lanes

| Label | What it is | Who reviews |
|---|---|---|
| `kit-lane` | one kit, nothing else | the kit's authors, then a maintainer |
| `new-kit` | a new kit folder | a maintainer; the `catalog` row comes with the release |
| `many-kits` | more than one kit | a maintainer; a format or core move touches all of them on purpose |
| `code` | a kit's `extra/` code | a maintainer, as code of the app |
| `tooling` | kitctl, scripts, workflows, `core.lock` | a maintainer |
| `docs`, `catalog`, `trust` | pages, what is released, keys | a maintainer; `trust` only with the [key ceremony](keys.md) |

## Settings this repository needs

`pwsh -File scripts/setup-maintainer.ps1` makes all of them, with the key ceremony ([keys](keys.md)); `-Only GitHub` makes only the
settings, `-DryRun` says what it would do. The default branch is `main`, as in Peanuts Native; a pull request opened
against it is pointed at `dev` (Edit, next to its title). What it sets:

- **Rulesets** (`.github/rulesets/`, also importable under Settings › Rules › Rulesets): main and dev only through pull requests, the checks
  *Kit rules*, *Policy* and *Docs and scripts* required, a code owner's review only for the paths CODEOWNERS names (admins may merge a
  pull request without it), linear history, no force push; release tags never moved or deleted.
- **Environment `kits-release`**: required reviewers (the maintainers), only the `main` branch, secrets `KITS_CI_KEY` and
  `KITS_CI_PASSPHRASE` ([keys](keys.md)).
- **Discussions** stay off: questions, ideas and device reports go to the Peanuts Native Discord.
- **Actions › General › Workflow permissions**: the default read-only token; each workflow asks for the permissions it uses.
- **Private vulnerability reporting** on ([SECURITY.md](../../SECURITY.md)).
- Every label of `.github/labels.yml` (the **Labels** workflow does the same on main).

## Files the scripts write

`peanuts-docs/players/supported-games.md` (`python3 scripts/catalog.py`) and `.github/ISSUE_TEMPLATE/<n>_*.yml`
(`python3 scripts/issue_forms.py`). Change their sources (`catalog/games.tsv`, a kit, the script), then run the script; Docs refuses a file
that is not what its script writes.
