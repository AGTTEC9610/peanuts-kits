#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 igawa6, davdxpx and contributors
"""The lanes of a pull request (.github/workflows/lane.yml runs it with pull_request_target): its labels, and the one comment that asks
the authors of each kit it changes to review. Nothing of the pull request is checked out or run: its file list comes from the API and
the kits' authors from the base branch.

    python3 scripts/lane.py <files file> <pull request author>   # files: "<status>\\t<path>" lines (status as the API gives it)
                                                                  # -> JSON {"labels": [...], "comment": "..."}
"""
from pathlib import Path
import json
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
MARK = '<!-- peanuts-kits lane -->'
KIT_PATH = re.compile(r'kits/([0-9A-F]{16}|fixes)/')
MAX_ASKED = 8   # kits whose authors are asked in one comment; a pull request that touches more is a maintainer's anyway


def lanes(files, author, root=ROOT):
    kits, labels, new = {}, set(), set()
    for status, path in files:
        m = KIT_PATH.match(path)
        if m:
            kits.setdefault(m[1], []).append(path)
            if status == 'added' and path == f'kits/{m[1]}/kit.toml':
                new.add(m[1])
        elif path.startswith(('tools/', 'scripts/', 'tests/', '.github/')) or path == 'core.lock':
            labels.add('tooling')
        elif path.startswith('peanuts-docs/') or (path.endswith('.md') and '/' not in path):
            labels.add('docs')
        elif path.startswith('catalog/'):
            labels.add('catalog')
        elif path.startswith('trust/'):
            labels.add('trust')
    only_kits = len(kits) == 1 and not labels
    if only_kits:
        labels.add('kit-lane')
    if len(kits) > 1:
        labels.add('many-kits')
    if new:
        labels.add('new-kit')
    if any(p.endswith('.py') for ps in kits.values() for p in ps):
        labels.add('code')
    ask = []
    for kid in sorted(kits)[:MAX_ASKED]:
        p = root / 'kits' / kid / 'kit.toml'
        k = tomllib.loads(p.read_text(encoding='utf-8')) if p.is_file() else {}
        others = [a for a in k.get('authors', []) if a.lower() != author.lower()]
        name = k.get('name', kid)
        if kid in new:
            ask.append(f'- **{kid}**: a new kit. Welcome, and thanks.')
        elif others:
            ask.append(f'- **{name}** (`{kid}`): ' + ', '.join(f'@{a}' for a in others[:6]) + ', as authors of this kit, please have a look.')
    comment = ''
    if ask:
        comment = (MARK + '\nThis pull request changes these kits:\n\n' + '\n'.join(ask) + '\n\n'
                   'Its own checks (Kit rules) build every changed kit; the run\'s **kits** artifact holds them as unsigned .pnk files to try on a '
                   'device (Library › Kits › Use a kit file).\n')
    return {'labels': sorted(labels), 'comment': comment}


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    files = [tuple(l.split('\t', 1)) for l in Path(argv[0]).read_text(encoding='utf-8').splitlines() if '\t' in l]
    print(json.dumps(lanes(files, argv[1])))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
