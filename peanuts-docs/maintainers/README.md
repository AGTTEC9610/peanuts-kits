# Maintaining peanuts-kits

A few people keep this repository: the maintainers (CODEOWNERS: davdxpx, igawa6) review and merge, and each kit's own authors review the
changes of their kit. Scripts and workflows do everything that can be checked, so a review is about what cannot: does the kit make the game
better, and was it played.

## Every day

- **Issues** with the label `triage`: the [triage](triage.md) bot has labelled them `suspect: kit` or `suspect: app` where the answers
  allow it and asked for a log where it is missing. Move what it could not tell with `/kit` or `/app`, then take `triage` off.
- **Pull requests**, the `kit-lane` ones first: one kit, nothing else, its authors asked by the bot. Kit rules, Policy and Docs have to be
  green; the form's "Checked on" has to say what was played, and how long. A kit lane pull request is merged with **Squash and merge** (one
  commit per kit change, the contributor as its author); tooling with **Rebase and merge**.
- **Releases** when a change players are waiting for has landed, or once a week: [releases](releases.md).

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

Once, in the repository's settings (none of them is in a file):

- **Branch protection of main**: pull requests only, the checks *Kit rules*, *Policy* and *Docs and scripts* required, a review by a code
  owner required, no force push.
- **Environment `kits-release`**: required reviewers (the maintainers), only the `main` branch, secrets `KITS_CI_KEY` and
  `KITS_CI_PASSPHRASE` ([keys](keys.md)).
- **Discussions** on, with the categories General, Ideas, Q&A and Show and tell (their forms are in `.github/DISCUSSION_TEMPLATE/`).
- **Actions › General › Workflow permissions**: the default read-only token; each workflow asks for the permissions it uses.
- Run the **Labels** workflow once, so every label the bots set exists.

## Files the scripts write

`peanuts-docs/players/supported-games.md` (`python3 scripts/catalog.py`) and `.github/ISSUE_TEMPLATE/<n>_*.yml`
(`python3 scripts/issue_forms.py`). Change their sources (`catalog/games.tsv`, a kit, the script), then run the script; Docs refuses a file
that is not what its script writes.
