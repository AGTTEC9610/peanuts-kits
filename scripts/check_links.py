#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 igawa6, davdxpx and contributors
"""Every relative link of peanuts-docs, the root pages and .github's Markdown leads to a file or folder of this repository
(.github/workflows/docs.yml). Links to other sites are not fetched. The kits' own README.md files are the games' notes, carried over
from Peanuts Native as they were, and are not checked.

    python3 scripts/check_links.py
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)|!\[[^\]]*\]\(([^)\s]+)\)|<img [^>]*src="([^"]+)"')
CODE = re.compile(r'```.*?```|`[^`\n]*`', re.S)


def pages():
    yield from sorted(ROOT.glob('*.md'))
    yield from sorted((ROOT / 'peanuts-docs').rglob('*.md'))
    yield from sorted((ROOT / '.github').rglob('*.md'))


def problems():
    out = []
    for page in pages():
        text = CODE.sub('', page.read_text(encoding='utf-8'))
        for m in LINK.finditer(text):
            target = next(g for g in m.groups() if g)
            if re.match(r'[a-z][a-z0-9+.-]*:', target, re.I) or target.startswith('#'):
                continue
            path = target.split('#')[0].split('?')[0]
            if not path:
                continue
            dest = (ROOT / path.lstrip('/')) if path.startswith('/') else (page.parent / path)
            if not dest.exists():
                out.append(f'{page.relative_to(ROOT).as_posix()}: {target} leads nowhere')
    return out


def main():
    bad = problems()
    for b in bad:
        print(b)
    print(f'links: {len(bad)} broken')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
