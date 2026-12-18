# Rulesets

The repository's rulesets as files, to import (Settings › Rules › Rulesets › New ruleset › Import a ruleset) or to apply with
`scripts/setup-maintainer.ps1`, which makes or updates them by name.

- `main.json`: main only through pull requests, linear history, one approving review from a code owner, the checks *Kit rules*, *Policy*
  and *Docs and scripts* (GitHub Actions), squash or rebase merges, no force push or deletion. Repository admins may merge a pull request
  without the review (bypass for pull requests only, never a direct push), so a maintainer's own change can land.
- `release-tags.json`: a release's tag (`kits-*`) is never moved or deleted: phones may hold what it released.
