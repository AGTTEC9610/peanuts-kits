#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
# A release of the kits, by a maintainer on their own machine (peanuts-docs/maintainers/releases.md):
#   1. makes the draft release kits-YYYY.MM.DD (.2, .3 for more on one day) on main's newest commit, with the maintainer's own gh;
#   2. starts .github/workflows/release.yml for it, which waits for an approval of the environment kits-release, then checks, packs,
#      signs and uploads the kits that changed, the feed, its signature, the index and the notes to the draft;
#   3. shows the draft and publishes it when the maintainer says so. The app reads only the latest published release.
#     sh scripts/release.sh            # as above
#     sh scripts/release.sh --dry-run  # only say what the tag and commit would be
set -eu
export GODEBUG=tlsmlkem=0
REPO=davdxpx/peanuts-kits
git fetch --quiet origin main
sha=$(git rev-parse origin/main)
day=$(date -u +%Y.%m.%d)
tag=kits-$day
n=2
while gh release view "$tag" --repo "$REPO" >/dev/null 2>&1; do tag=kits-$day.$n; n=$((n + 1)); done
echo "Release $tag of $sha ($(git log -1 --format=%s "$sha"))"
[ "${1:-}" = --dry-run ] && exit 0
gh release create "$tag" --repo "$REPO" --draft --target "$sha" --title "Peanuts Native Kits, $(LC_ALL=C date -u +'%d %b %Y')" \
  --notes "The release run writes these notes."
prev_run=$(gh run list --repo "$REPO" --workflow release.yml --limit 1 --json databaseId --jq '.[0].databaseId // ""')
gh workflow run release.yml --repo "$REPO" -f tag="$tag" -f sha="$sha"
run=""
for _ in 1 2 3 4 5 6; do
  sleep 5
  cand=$(gh run list --repo "$REPO" --workflow release.yml --limit 1 --json databaseId --jq '.[0].databaseId // ""')
  if [ -n "$cand" ] && [ "$cand" != "$prev_run" ]; then run="$cand"; break; fi
done
[ -n "$run" ] || { echo "Could not find the dispatched release.yml run for $tag" >&2; exit 1; }
echo "Approve the run (environment kits-release): https://github.com/$REPO/actions/runs/$run"
gh run watch "$run" --repo "$REPO" --exit-status
gh release view "$tag" --repo "$REPO"
printf 'Publish %s now? [y/N] ' "$tag"
read -r answer
if [ "$answer" = y ]; then
  gh release edit "$tag" --repo "$REPO" --draft=false --latest
  echo "Published: https://github.com/$REPO/releases/tag/$tag"
else
  echo "Left as a draft: https://github.com/$REPO/releases/tag/$tag (publish it with gh release edit $tag --draft=false --latest)"
fi
