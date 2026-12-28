#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""Find open Kit in progress issues completed by a merged kit pull request (.github/workflows/close-kit-in-progress.yml).

    python3 scripts/close_in_progress.py --files <tsv> --author <login> --issues <json>

Standard library only (Python 3.11+).
"""
from pathlib import Path
import argparse
import json
import re
import sys

import triage

KIT_FILE_RE = re.compile(r'^kits/([0-9A-Fa-f]{16})/(.+)$')
TID_RE = re.compile(r'\b([0-9A-Fa-f]{16})\b')


def find_matches(pr_files, pr_author, issues, max_kits=5):
    """Return [{'number': int, 'title_id': str, 'is_new': bool}, ...] for WIP issues completed by this PR."""
    changed_tids = set()
    new_tids = set()
    for status, path in pr_files:
        m = KIT_FILE_RE.match(path.strip())
        if not m:
            continue
        tid = m.group(1).upper()
        rest = m.group(2)
        changed_tids.add(tid)
        if status.strip().lower() == 'added' and rest == 'kit.toml':
            new_tids.add(tid)

    if not changed_tids or len(changed_tids) > max_kits:
        return []

    pr_login = (pr_author or '').strip().lower()
    matches = []
    for issue in sorted(issues, key=lambda x: int(x.get('number', 0))):
        title = (issue.get('title') or '').strip()
        raw_labels = issue.get('labels') or []
        labels = {
            (lbl.get('name') if isinstance(lbl, dict) else str(lbl)).strip().lower()
            for lbl in raw_labels
        }
        is_wip = 'kit-in-progress' in labels or title.lower().startswith('kit in progress:')
        if not is_wip:
            continue

        body = issue.get('body') or ''
        found_tids = {tok.upper() for tok in TID_RE.findall(title + ' ' + body)}
        matched = sorted(found_tids & changed_tids)
        if not matched:
            continue

        what = triage.sections(body).get('What it is', '').strip()
        issue_author = ((issue.get('author') or {}).get('login') or '').strip().lower()
        matched_new = [t for t in matched if t in new_tids]

        if matched_new and (not what or what.lower().startswith('a new game')):
            matches.append({
                'number': int(issue['number']),
                'title_id': matched_new[0],
                'is_new': True,
            })
        elif pr_login and issue_author == pr_login:
            matches.append({
                'number': int(issue['number']),
                'title_id': matched[0],
                'is_new': False,
            })

    return matches


def main(argv=None):
    ap = argparse.ArgumentParser(description='Match open Kit in progress issues to a merged PR.')
    ap.add_argument('--files', required=True, help='TSV file with "<status>\\t<path>" lines from the PR')
    ap.add_argument('--author', default='', help='PR author login')
    ap.add_argument('--issues', required=True, help='JSON file with open issues from gh issue list')
    ap.add_argument('--max-kits', type=int, default=5, help='Skip bulk PRs touching more than this many kits')
    args = ap.parse_args(argv)

    pr_files = [
        tuple(line.split('\t', 1))
        for line in Path(args.files).read_text(encoding='utf-8').splitlines()
        if '\t' in line
    ]
    issues = json.loads(Path(args.issues).read_text(encoding='utf-8'))
    print(json.dumps(find_matches(pr_files, args.author, issues, max_kits=args.max_kits)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
