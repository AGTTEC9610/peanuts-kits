#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 igawa6, davdxpx and contributors
"""The catalog: which kits are released, and the Supported games page (peanuts-docs/players/supported-games.md), from
catalog/games.tsv (order, names, companion, contributors) and each kits/<title ID>/kit.toml (versions, kit version).

    python3 scripts/catalog.py             # write the page
    python3 scripts/catalog.py --check     # exit 1 if the page differs from what this writes, or a row has no kit
    python3 scripts/catalog.py --released  # print the released title IDs, one a line (release.yml packs these)

Standard library only (Python 3.11+), so every workflow and every contributor runs it without installing anything.
"""
from pathlib import Path
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'catalog/games.tsv'
PAGE = ROOT / 'peanuts-docs/players/supported-games.md'
REPO = 'https://github.com/davdxpx/peanuts-kits'


def rows(root=ROOT):
    """catalog/games.tsv's rows as dicts, in the file's order"""
    out = []
    for n, line in enumerate((root / 'catalog/games.tsv').read_text(encoding='utf-8').split('\n'), 1):
        if not line or line.startswith('#'):
            continue
        c = line.split('\t') + [''] * 7
        out.append({'line': n, 'title_id': c[0], 'name': c[1], 'update': c[2], 'companion': c[3], 'since': c[4],
                    'contributors': [a for a in c[5].split(',') if a], 'aka': [a for a in c[6].split(',') if a]})
    return out


def kit(title_id, root=ROOT):
    """A kit folder's kit.toml, parsed; None without one"""
    p = root / 'kits' / title_id / 'kit.toml'
    return tomllib.loads(p.read_text(encoding='utf-8')) if p.is_file() else None


def versions(k):
    """A kit's game versions as players see them, newest last ([builds] keys in file order, a build tag in brackets dropped)"""
    return [v.split(' (')[0] if not v.startswith('(') else v.strip('()') for v in k.get('builds', {})]


def problems(root=ROOT):
    out, seen = [], set()
    for r in rows(root):
        if r['title_id'] in seen:
            out.append(f"catalog/games.tsv line {r['line']}: {r['title_id']} is listed twice")
        seen.add(r['title_id'])
        if kit(r['title_id'], root) is None:
            out.append(f"catalog/games.tsv line {r['line']}: {r['title_id']} has no kit folder kits/{r['title_id']}/")
        if r['companion'] not in ('yes', 'no'):
            out.append(f"catalog/games.tsv line {r['line']}: companion is yes or no")
    return out


def badge(login):
    return (f'<a href="https://github.com/{login}"><img src="https://img.shields.io/badge/{login.replace("-", "--")}-181717?style=flat-square'
            f'&logo=github&logoColor=white" style="vertical-align: middle;" alt="{login}"></a>')


def page(root=ROOT):
    lines = []
    for r in sorted(rows(root), key=lambda r: r['name'].casefold()):
        k = kit(r['title_id'], root) or {}
        shown = r['update'] or ', '.join(dict.fromkeys(versions(k))) or '?'
        link = f"[{k.get('version', '?')}]({REPO}/tree/main/kits/{r['title_id']})"
        lines.append(f"| {r['name']} | `{r['title_id']}` | {shown} | {link} | {'Yes' if r['companion'] == 'yes' else 'No'} | "
                     f"{' '.join(badge(a) for a in r['contributors'])} |")
    count = len(lines)
    return ('# Supported games\n\n'
            '<!-- Written by scripts/catalog.py from catalog/games.tsv and the kits. Edit catalog/games.tsv or a kit, not this page. -->\n\n'
            f'peanuts-kits releases a build kit for {count} games. Game update shows the versions a kit builds; Kit is the kit\'s version '
            '(the app shows it under Library › Kits); Companion whether the game is in the Eden Duo Companions catalog; Brought by the '
            'community members who brought the game to Peanuts Native.\n\n'
            '| Game | Title ID | Game update | Kit | Companion | Brought by |\n|---|---|---|---|---|---|\n' + '\n'.join(lines) + '\n')


def game_options(root=ROOT):
    """One issue-form option per released game and version, in name order: '<name> <version> (<title ID>)'"""
    out = []
    for r in sorted(rows(root), key=lambda r: r['name'].casefold()):
        k = kit(r['title_id'], root) or {}
        for v in reversed(versions(k) or ['base game']):
            out.append(f"{r['name']} {v} ({r['title_id']})")
    return list(dict.fromkeys(out))


def main(argv):
    if '--released' in argv:
        print('\n'.join(r['title_id'] for r in rows()))
        return 0
    bad = problems()
    want = page()
    if '--check' in argv:
        if not PAGE.is_file() or PAGE.read_text(encoding='utf-8') != want:
            bad.append(f'{PAGE.relative_to(ROOT).as_posix()} is out of date: run python3 scripts/catalog.py')
    else:
        PAGE.parent.mkdir(parents=True, exist_ok=True)
        PAGE.write_text(want, encoding='utf-8', newline='\n')
    for b in bad:
        print(b)
    print(f'catalog: {len(rows())} released games' + (f', {len(bad)} problems' if bad else ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
