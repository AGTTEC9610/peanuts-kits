#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""Collect open Test report issues into one standing pull request (.github/workflows/collect-test-reports.yml).

Each issue is parsed with scripts/triage.py, checked against its kit's existing tests.toml to skip duplicates, and validated
with `kitctl check <title ID>` before being kept. Reports that fail parsing or kitctl check are rolled back and listed in
the pull request body under "Needs a human look" so the standing pull request always stays green.

    python3 scripts/collect_reports.py --issues <issues.json> [--existing-pr-body <body.md>]
        [--kitctl <path>] [--root <repo>] [--dry-run] [--out-body <pr-body.md>] [--out-json <summary.json>]

Standard library only (Python 3.11+).
"""
from pathlib import Path
import argparse
import datetime
import json
import re
import subprocess
import sys
import tomllib

import triage

ROOT = Path(__file__).resolve().parents[1]
SEEN_RE = re.compile(r'<!--\s*peanuts-kits-reports-seen:\s*([0-9,\s]*?)\s*-->')
ADDED_RE = re.compile(r'<!--\s*peanuts-kits-reports-added:\s*([0-9,\s]*?)\s*-->')
GPU_FIX_RE = re.compile(r'gpu is "([^"]+)", write "([^"]+)"')
DUP_KEYS = ('device', 'gpu', 'driver', 'game_version', 'status', 'tested_on', 'log')


def parse_id_marker(text, pattern):
    """Read a comma-separated list of issue numbers from an HTML marker comment."""
    m = pattern.search(text or '')
    if not m:
        return set()
    return {int(tok) for tok in re.findall(r'\d+', m.group(1))}


def existing_rows(path):
    """Parsed device_reports rows from an existing tests.toml, or an empty list."""
    if not path.is_file():
        return []
    try:
        data = tomllib.loads(path.read_text(encoding='utf-8'))
        rows = data.get('device_reports', [])
        return rows if isinstance(rows, list) else []
    except tomllib.TOMLDecodeError:
        return []


def norm_key(row):
    """Normalized tuple used to detect duplicate reports already in tests.toml."""
    return tuple(str(row.get(k, '') or '').strip().casefold() for k in DUP_KEYS)


def normalize_gpu(gpu):
    """Strip stray unbalanced trailing closing parentheses from GPU names (e.g. 'Xclipse 540)')."""
    text = str(gpu or '').strip()
    while text.endswith(')') and text.count(')') > text.count('('):
        text = text[:-1].rstrip()
    return text


def normalize_driver(driver):
    """Prefix bare TurnipZ driver names with 'Turnip ' so kitctl recognizes the driver family."""
    text = str(driver or '').strip()
    if text.casefold().startswith('turnipz'):
        return 'Turnip ' + text
    return text


def clamp_tested_on(tested_on, created_at='', today=None):
    """Clamp a future tested_on date (e.g. a device clock set ahead) to created_at or today (UTC)."""
    text = str(tested_on or '').strip()
    try:
        parsed = datetime.date.fromisoformat(text)
    except ValueError:
        return tested_on
    cap = today or datetime.datetime.now(datetime.timezone.utc).date()
    if parsed <= cap:
        return text
    created_prefix = str(created_at or '').strip()[:10]
    try:
        created_date = datetime.date.fromisoformat(created_prefix)
        if created_date <= cap:
            return created_prefix
    except ValueError:
        pass
    return cap.isoformat()


def match_build_version(game_version, kit):
    """Match a reported game_version uniquely to a key in kit.toml [builds], or infer it when only one build exists."""
    builds = list((kit or {}).get('builds', {}).keys())
    if not game_version:
        return builds[0] if len(builds) == 1 else game_version
    if not builds or game_version in builds:
        return game_version
    matches = [b for b in builds if game_version in (b.split(' (')[0], b.strip('()'))]
    return matches[0] if len(matches) == 1 else game_version


def append_row(path, row):
    """Append one report block to tests.toml using LF line ends and no BOM."""
    old = path.read_text(encoding='utf-8') if path.is_file() else 'format = "pnk-tests/1"\n'
    path.write_text(old.rstrip('\n') + '\n\n' + triage.as_toml(row), encoding='utf-8', newline='\n')


def restore_file(path, prev_bytes):
    """Restore a file to its previous bytes, or delete it when it did not exist before."""
    if prev_bytes is None:
        if path.exists():
            path.unlink()
    else:
        path.write_bytes(prev_bytes)


def run_kitctl_check(kitctl, root, title_id):
    """Run `kitctl check <title_id>` inside root. Returns (ok, output_text)."""
    proc = subprocess.run(
        [str(kitctl), 'check', title_id],
        cwd=str(root),
        capture_output=True,
        encoding='utf-8',
        errors='replace',
    )
    out = '\n'.join(part.strip() for part in (proc.stdout, proc.stderr) if part and part.strip())
    return proc.returncode == 0, out


def short_reason(text):
    """Compact single-line reason suitable for a Markdown table cell."""
    lines = [line.strip() for line in (text or '').splitlines() if line.strip()]
    joined = ' | '.join(lines) if lines else 'kitctl check failed'
    return joined.replace('|', '/').replace('`', "'")[:240]


def cell(value):
    """Escape a value for a Markdown table cell without line breaks."""
    return ' '.join(str(value or '').split()).replace('|', '/').replace('`', "'")


def extract_prior_table_rows(existing_body):
    """Keep previously listed included-report table rows when updating a standing PR."""
    rows = []
    if not existing_body:
        return rows
    in_section = False
    for line in existing_body.splitlines():
        if line.strip() == '## Included reports':
            in_section = True
            continue
        if in_section and line.startswith('## '):
            break
        if in_section and re.match(r'^\|\s*#\d+\s*\|', line):
            rows.append(line.rstrip())
    return rows


def render_pr_body(added_now, prior_rows, added_ids, seen_ids, needs_review):
    """Render the standing pull request description with hidden state markers."""
    lines = [
        'Collected test reports from open `test-report` issues.',
        '',
        'Each added report passed `kitctl check` against its kit folder. Review, edit, or drop any entry before merging. '
        'Merging this pull request closes the accepted issues listed below automatically.',
        '',
    ]
    new_rows = []
    for item in added_now:
        gpu_driver = ' / '.join(x for x in (item.get('gpu'), item.get('driver')) if x)
        note = ' (GPU name normalized)' if item.get('auto_fixed_gpu') else ''
        new_rows.append(
            f"| #{item['number']} | {cell(item['game_name'])} (`{item['title_id']}`) | {cell(item.get('device'))} "
            f"| {cell(gpu_driver)}{note} | {cell(item.get('status'))} |"
        )
    all_rows = list(prior_rows) + new_rows
    if all_rows:
        lines += [
            '## Included reports',
            '',
            '| Issue | Game | Device | GPU / Driver | Status |',
            '|---|---|---|---|---|',
            *all_rows,
            '',
        ]
    if added_ids:
        lines += [f'Closes #{n}' for n in sorted(added_ids)]
        lines.append('')
    if needs_review:
        lines += [
            '## Needs a human look',
            '',
            'These open issues were left out so this pull request stays green. Edit the issue or add the report by hand:',
            '',
            '| Issue | Title ID | Reason |',
            '|---|---|---|',
        ]
        for item in needs_review:
            tid = f"`{item['title_id']}`" if item.get('title_id') else 'unknown'
            lines.append(f"| #{item['number']} | {tid} | {cell(item['reason'])} |")
        lines.append('')
    seen_str = ','.join(str(n) for n in sorted(seen_ids))
    added_str = ','.join(str(n) for n in sorted(added_ids))
    lines.append(f'<!-- peanuts-kits-reports-seen: {seen_str} -->')
    lines.append(f'<!-- peanuts-kits-reports-added: {added_str} -->')
    return '\n'.join(lines) + '\n'


def collect(issues, existing_body='', kitctl=None, root=ROOT, dry_run=False):
    """Process issues into kits/*/tests.toml and return summary dict + rendered PR body."""
    root = Path(root)
    seen_ids = parse_id_marker(existing_body, SEEN_RE)
    added_ids = parse_id_marker(existing_body, ADDED_RE)
    prior_rows = extract_prior_table_rows(existing_body)

    added_now = []
    skipped_seen = []
    skipped_duplicate = []
    needs_review = []
    originals = {}

    def snapshot(path):
        if path not in originals:
            originals[path] = path.read_bytes() if path.is_file() else None

    try:
        for issue in sorted(issues, key=lambda x: int(x.get('number', 0))):
            num = int(issue['number'])
            if num in seen_ids:
                skipped_seen.append(num)
                continue

            body = issue.get('body') or ''
            author = (issue.get('author') or {}).get('login') if isinstance(issue.get('author'), dict) else ''
            title_id, row = triage.reported(triage.sections(body), root=root)
            if not title_id:
                needs_review.append({'number': num, 'title_id': '', 'reason': 'could not read game title ID or report block'})
                continue

            kit = triage.kit_info(title_id, root=root)
            if not kit:
                needs_review.append({'number': num, 'title_id': title_id, 'reason': f'no kit folder for {title_id}'})
                continue

            if not row.get('by') and author:
                row['by'] = author
            if row.get('gpu'):
                row['gpu'] = normalize_gpu(row['gpu'])
            if row.get('driver'):
                row['driver'] = normalize_driver(row['driver'])
            if row.get('tested_on'):
                row['tested_on'] = clamp_tested_on(row['tested_on'], issue.get('createdAt', ''))
            gv = match_build_version(str(row.get('game_version') or '').strip(), kit)
            if gv:
                row['game_version'] = gv

            # Keep column order consistent with triage.REPORT_KEYS.
            ordered = {k: row[k] for k in triage.REPORT_KEYS if k in row and row[k] != ''}
            if not ordered.get('status'):
                needs_review.append({'number': num, 'title_id': title_id, 'reason': 'missing status'})
                continue

            tests_path = root / 'kits' / title_id / 'tests.toml'
            existing = existing_rows(tests_path)
            if norm_key(ordered) in {norm_key(r) for r in existing}:
                skipped_duplicate.append(num)
                seen_ids.add(num)
                continue

            snapshot(tests_path)
            prev_bytes = tests_path.read_bytes() if tests_path.is_file() else None
            append_row(tests_path, ordered)

            auto_fixed_gpu = None
            if kitctl is not None:
                ok, out = run_kitctl_check(kitctl, root, title_id)
                if not ok:
                    m = GPU_FIX_RE.search(out)
                    if m and ordered.get('gpu') == m.group(1):
                        restore_file(tests_path, prev_bytes)
                        ordered['gpu'] = m.group(2)
                        auto_fixed_gpu = f'{m.group(1)} -> {m.group(2)}'
                        append_row(tests_path, ordered)
                        ok, out = run_kitctl_check(kitctl, root, title_id)
                if not ok:
                    restore_file(tests_path, prev_bytes)
                    needs_review.append({'number': num, 'title_id': title_id, 'reason': short_reason(out)})
                    continue

            seen_ids.add(num)
            added_ids.add(num)
            added_now.append({
                'number': num,
                'title_id': title_id,
                'game_name': kit.get('name', title_id),
                'device': ordered.get('device', ''),
                'gpu': ordered.get('gpu', ''),
                'driver': ordered.get('driver', ''),
                'game_version': ordered.get('game_version', ''),
                'status': ordered.get('status', ''),
                'auto_fixed_gpu': auto_fixed_gpu,
            })
    finally:
        if dry_run:
            for path, prev_bytes in originals.items():
                restore_file(path, prev_bytes)

    pr_body = render_pr_body(added_now, prior_rows, added_ids, seen_ids, needs_review)
    summary = {
        'dry_run': bool(dry_run),
        'added': added_now,
        'added_count': len(added_now),
        'skipped_seen': skipped_seen,
        'skipped_duplicate': skipped_duplicate,
        'needs_review': needs_review,
        'seen_ids': sorted(seen_ids),
        'added_ids': sorted(added_ids),
    }
    return summary, pr_body


def main(argv=None):
    ap = argparse.ArgumentParser(description='Collect valid Test report issues into tests.toml files.')
    ap.add_argument('--issues', required=True, help='JSON file with open test-report issues from gh issue list')
    ap.add_argument('--existing-pr-body', help='File containing the current standing PR body, if one is open')
    ap.add_argument('--kitctl', help='Path to kitctl binary for validating each candidate report')
    ap.add_argument('--root', default=str(ROOT), help='Repository root path')
    ap.add_argument('--dry-run', action='store_true', help='Validate everything without keeping edits to tests.toml')
    ap.add_argument('--out-body', help='Write rendered PR body markdown to this path')
    ap.add_argument('--out-json', help='Write JSON summary to this path')
    args = ap.parse_args(argv)

    issues = json.loads(Path(args.issues).read_text(encoding='utf-8'))
    existing_body = Path(args.existing_pr_body).read_text(encoding='utf-8') if args.existing_pr_body and Path(args.existing_pr_body).is_file() else ''
    kitctl = Path(args.kitctl) if args.kitctl else None

    summary, pr_body = collect(issues, existing_body=existing_body, kitctl=kitctl, root=Path(args.root), dry_run=args.dry_run)
    if args.out_body:
        Path(args.out_body).write_text(pr_body, encoding='utf-8', newline='\n')
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8', newline='\n')
    else:
        print(json.dumps(summary, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
