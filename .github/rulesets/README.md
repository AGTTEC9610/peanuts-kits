# Rulesets

The repository's rulesets as files, to import (Settings › Rules › Rulesets › New ruleset › Import a ruleset) or to apply with
`scripts/setup-maintainer.ps1`, which makes or updates them by name.

- `main.json`: main and dev, by their names (dev is the default branch), only through pull requests, linear history, the checks *Kit rules*, *Policy* and *Docs and scripts* (GitHub
  Actions), squash or rebase merges, no force push or deletion. A review is needed only where `.github/CODEOWNERS` names an owner
  (tooling, workflows, trust, catalog, a kit's code); a kit's data needs the checks only. Repository admins may merge a pull request
  without the review (bypass for pull requests only, never a direct push), so a maintainer's own change can land.
- `release-tags.json`: a release's tag (`kits-*`) is never moved or deleted: phones may hold what it released.
