#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""Triage of an issue made with one of the forms (.github/workflows/triage.yml runs it): which labels it gets and the one comment the bot
keeps on it. Nothing of the issue is run; its body is only read.

    python3 scripts/triage.py issue <body file> [--labels a,b]          # -> JSON {"add": [...], "remove": [...], "comment": "..."}
    python3 scripts/triage.py command <comment file> <issue body file> <issue URL> <issue title>
                                                                         # a maintainer's /app or /kit comment -> the same JSON
    python3 scripts/triage.py add <issue body file>                      # puts a Test report into its kit's tests.toml

Kit or app: a game here is the app and the game's kit together. The forms ask two things that tell them apart in most reports:
  - Did it work before? "before a kit update (the app stayed the same)" points at the kit; "in an older app version, with the same kit"
    at the app.
  - With the previous kit version: "the previous kit version works" points at the kit.
What neither answer settles stays unlabelled for a maintainer, who moves it with /kit or /app. /app also opens the issue's text as a new
issue of Peanuts Native (a link, so nothing is posted there without a person).
"""
from pathlib import Path
import json
import re
import sys
import tomllib
import urllib.parse

from issue_forms import HOW_FAR

ROOT = Path(__file__).resolve().parents[1]
APP_REPO = 'https://github.com/igawa6/peanuts-native'
MARK = '<!-- peanuts-kits triage -->'
KIT, APP = 'suspect: kit', 'suspect: app'
PLACEHOLDER = 'paste the log here, or delete this block when you attach the file'


def sections(body):
    """An issue form's answers: the text under each '### <label>' heading, '_No response_' as empty"""
    out, key = {}, None
    for line in body.replace('\r\n', '\n').split('\n'):
        if line.startswith('### '):
            key = line[4:].strip()
            out[key] = []
        elif key is not None:
            out[key].append(line)
    return {k: ('' if '\n'.join(v).strip() == '_No response_' else '\n'.join(v).strip()) for k, v in out.items()}


def kit_info(title_id, root=ROOT):
    p = root / 'kits' / title_id / 'kit.toml'
    return tomllib.loads(p.read_text(encoding='utf-8')) if p.is_file() else None


def newer(a, b):
    try:
        return tuple(map(int, a.split('.'))) > tuple(map(int, b.split('.')))
    except ValueError:
        return False


REPORT_KEYS = ['device', 'gpu', 'driver', 'game_version', 'kit_version', 'app_version', 'status', 'minutes', 'tested_on', 'log', 'by', 'notes']


def reported(s, root=ROOT):
    """A Test report's title ID and its row: the app's block, or the answers without one. (None, {}) when it names no game"""
    block = s.get('Report from the app', '')
    log_re = r'https://github\.com/user-attachments/files/[^\s)>"\]]+'
    if block.strip():
        m = re.search(r'\b([0-9A-F]{16})\b', block)
        try:
            row = tomllib.loads(re.sub(r'(?m)^```.*$', '', block))['device_reports'][0]
        except (tomllib.TOMLDecodeError, KeyError, IndexError, TypeError):
            return None, {}
        title = m and m[1]
        builds = (kit_info(title, root) or {}).get('builds', {}) if title else {}
        if not row.get('game_version') and s.get('Game and version'):
            gv_raw = s.get('Game and version', '').strip()
            mv = re.match(r'.* (\S+) \([0-9A-F]{16}\)$', gv_raw)
            shown = mv[1] if mv else gv_raw
            row['game_version'] = next((v for v in builds if shown in (v, v.split(' (')[0], v.strip('()'))), shown)
        if not row.get('minutes') and s.get('Minutes played'):
            mm = re.search(r'\d+', s.get('Minutes played', ''))
            if mm:
                row['minutes'] = int(mm[0])
    else:
        m = re.match(r'.* (\S+) \(([0-9A-F]{16})\)$', s.get('Game and version', ''))
        title, shown = (m[2], m[1]) if m else (None, None)
        builds = (kit_info(title, root) or {}).get('builds', {}) if title else {}
        minutes, kit_version = re.search(r'\d+', s.get('Minutes played', '')), re.search(r'\d+\.\d+\.\d+', s.get('Kit version', ''))
        row = {'device': s.get('Device'), 'gpu': s.get('GPU'), 'driver': s.get('GPU driver'),
               # the list names a version as catalog.versions does; the report has kit.toml's own key
               'game_version': next((v for v in builds if shown in (v, v.split(' (')[0], v.strip('()'))), shown),
               'kit_version': kit_version and kit_version[0], 'app_version': s.get('Peanuts Native version'),
               'status': HOW_FAR.get(s.get('How far did it go', '')), 'minutes': minutes and int(minutes[0]), 'tested_on': s.get('Day')}
    log = re.search(log_re, s.get('Log of the run', '')) or re.search(log_re, s.get('What you saw', ''))
    row['log'] = log[0] if log else row.get('log')
    row['notes'] = s.get('What you saw') or row.get('notes')
    return title, {k: row[k] for k in REPORT_KEYS if isinstance(row.get(k), (str, int, float)) and row[k] != ''}


def as_toml(row):
    """A report for tests.toml. One line each: json's escapes are TOML's too. No backtick, so the text stays inside a comment's block"""
    said = lambda v: json.dumps(' '.join(v.split())[:300].replace('`', "'"), ensure_ascii=False) if isinstance(v, str) else v
    return '[[device_reports]]\n' + ''.join(f'{k} = {said(v)}\n' for k, v in row.items())


def test_report(s, root=ROOT):
    """The bot's answer to a Test report: the block for the kit's tests.toml. A maintainer reads it, and kitctl check judges it"""
    title, row = reported(s, root)
    k = kit_info(title, root) if title else None
    if not k or not row.get('status'):
        return {'add': [], 'remove': [], 'comment': f'{MARK}\nThank you. The game or how far it went is not clear from the answers, so a maintainer '
                                                    'reads this one by hand.\n'}
    return {'add': [], 'remove': [], 'comment': (
        f'{MARK}\nThank you. For a maintainer: this goes to the end of `kits/{title}/tests.toml` ({k["name"]}), with a look at the text first '
        f'(`python3 scripts/triage.py add <file with this issue\'s text>` does it). `kitctl check {title}` says whether a word is off.\n\n'
        f'```toml\n{as_toml(row)}```\n')}


def add(body, root=ROOT):
    """Puts a Test report at the end of its kit's tests.toml; the file's path"""
    title, row = reported(sections(body), root)
    if not title or not kit_info(title, root):
        raise SystemExit('the report names no game with a kit')
    p = root / 'kits' / title / 'tests.toml'
    old = p.read_text(encoding='utf-8') if p.is_file() else 'format = "pnk-tests/1"\n'
    p.write_text(old.rstrip('\n') + '\n\n' + as_toml(row), encoding='utf-8', newline='\n')
    return p


def triage(body, labels=(), root=ROOT):
    s = sections(body)
    if 'Report from the app' in s:
        return test_report(s, root)
    add, remove, notes = set(), set(), []
    regression = s.get('Did it work before?', '')
    previous = s.get('With the previous kit version', '')
    if 'before a kit update' in regression or previous.startswith('The previous kit version works'):
        add |= {KIT, 'regression'}
        notes.append('The answers point at the **kit**: it worked before a kit update, or the previous kit version works. Its authors are '
                     'asked below.')
    elif 'with the same kit' in regression:
        add |= {APP, 'regression'}
        notes.append('The answers point at the **app**: the same kit worked with an older app version. A maintainer carries this to '
                     f'[Peanuts Native]({APP_REPO}) with /app.')
    elif previous.startswith('The same problem with the previous kit version'):
        notes.append('Both kit versions show it, so it is likely in the app or in what both kit versions share.')
    if KIT in add:
        remove.add(APP)
    if APP in add:
        remove.add(KIT)
    log = s.get('Log of the run', s.get('Build log', None))
    if log is not None and (not log.strip() or PLACEHOLDER in log):
        add.add('needs: log')
        notes.append('The log is missing. It is what a problem is traced with: the form says how to get it in a minute.')
    elif 'needs: log' in labels:
        remove.add('needs: log')
    source = s.get('Kit version', '')
    if re.search(r'\b(import|imported|file|creator|unsigned)\b', source, re.I):
        add.add('unofficial kit')
        notes.append('The kit is not the official one. The official kit, if the game has one, is the first thing to try.')
    m = re.search(r'\(([0-9A-F]{16})\)', s.get('Game and version', '')) or re.search(r'\b([0-9A-F]{16})\b', s.get('Game', '') + ' ' +
                                                                                       s.get('Game and version, if not in the list', ''))
    if m:
        k = kit_info(m[1], root)
        if k:
            v = re.search(r'\d+\.\d+\.\d+', source)
            if v and newer(k['version'], v[0]):
                add.add('outdated kit')
                notes.append(f"The newest kit of {k['name']} is **{k['version']}** (this report has {v[0]}): please update it under Library › "
                             'Kits and say whether the problem stays.')
            authors = [a for a in k.get('authors', [])][:6]
            if authors and KIT in add:
                notes.append('Kit authors: ' + ', '.join(f'@{a}' for a in authors) + '.')
            add.add('game')
        else:
            notes.append(f'{m[1]} has no kit here.')
    add -= set(labels)
    comment = (MARK + '\n' + '\n\n'.join(notes) + '\n') if notes else ''
    return {'add': sorted(add), 'remove': sorted(remove & set(labels)), 'comment': comment}


def command(comment, body, url, title):
    word = comment.strip().split()[0] if comment.strip() else ''
    if word == '/kit':
        return {'add': [KIT], 'remove': [APP], 'comment': ''}
    if word == '/app':
        text = (f'Moved from {url}\n\n' + body)[:6000]
        link = f'{APP_REPO}/issues/new?' + urllib.parse.urlencode({'title': title, 'body': text})
        return {'add': [APP, 'moved: app'], 'remove': [KIT],
                'comment': (f'This looks like a problem of the app, not of the kit. [Open it in Peanuts Native]({link}) (the form is filled in '
                            'with this issue\'s text), then link it here; this issue is closed once that one exists.')}
    return {'add': [], 'remove': [], 'comment': ''}


def main(argv):
    if argv[:1] == ['issue'] and len(argv) >= 2:
        labels = argv[argv.index('--labels') + 1].split(',') if '--labels' in argv else []
        print(json.dumps(triage(Path(argv[1]).read_text(encoding='utf-8'), [l for l in labels if l])))
        return 0
    if argv[:1] == ['command'] and len(argv) == 5:
        print(json.dumps(command(Path(argv[1]).read_text(encoding='utf-8'), Path(argv[2]).read_text(encoding='utf-8'), argv[3], argv[4])))
        return 0
    if argv[:1] == ['add'] and len(argv) == 2:
        print(add(Path(argv[1]).read_text(encoding='utf-8')))
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
