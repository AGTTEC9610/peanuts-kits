#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""The catalog: which kits are released, the Supported games page (peanuts-docs/players/supported-games.md) and the game lists of
README.md (between its <!-- ...:start --> and <!-- ...:end --> marks), from
catalog/games.tsv (order, names, companion, contributors) and each kits/<title ID>/kit.toml (versions, kit version).

    python3 scripts/catalog.py             # write the page
    python3 scripts/catalog.py --check     # exit 1 if the page differs from what this writes, or a row has no kit
    python3 scripts/catalog.py --tested    # print how far each game version was tried: title ID, version, status
    python3 scripts/catalog.py --released  # print the released title IDs, one a line (release.yml packs these)

Standard library only (Python 3.11+), so every workflow and every contributor runs it without installing anything.
"""
from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / 'catalog/games.tsv'
FEATURES_TSV = ROOT / 'catalog/game-features.tsv'
PAGE = ROOT / 'peanuts-docs/players/supported-games.md'
FEATURES_PAGE = ROOT / 'peanuts-docs/players/game-features.md'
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


# How far a game was tried, by its reports in kits/<title ID>/tests.toml: the rules of pnk-crates' KitBuild::from_reports, for the lists.
# Kit rules compares the two (kitctl tested against catalog.py --tested).
RANK = {'untested': 0, 'broken': 1, 'experimental': 2, 'supported': 3, 'verified': 4}
SAYS = {'perfect': 'supported', 'playable': 'supported', 'ingame': 'supported', 'menus': 'experimental', 'boots': 'experimental', 'broken': 'broken'}
DRIVERS = [('turnip', 'turnip purplevk freedreno'), ('panvk', 'panvk panfrost'), ('radv', 'radv'), ('qualcomm', 'qualcomm adreno'),
           ('samsung', 'samsung xclipse'), ('imagination', 'imagination powervr'), ('arm', 'arm mali immortalis')]


def driver_kind(text):
    words = set(re.split(r'[^a-z0-9]+', text.lower()))
    return next((kind for kind, names in DRIVERS if words & set(names.split())), 'other')


def number(version):
    """A kit version's numbers, to compare two (kitctl check lets only X.Y.Z in)"""
    return tuple(int(n) for n in version.split('.'))


def rating(reports, version, kit_version):
    """What the reports say of one game version of a kit"""
    by_gpu = {}
    for r in reports:
        kit_v = r.get('kit_version')
        if r['game_version'] != version or r['status'] not in SAYS or (kit_v and number(kit_v) > number(kit_version)):
            continue
        says = SAYS[r['status']]
        if says == 'supported' and kit_v == kit_version and r.get('minutes', 0) >= 10 and r.get('log', '').startswith('https://'):
            says = 'verified'
        both = 'gpu' in r and 'driver' in r
        key = (r['gpu'], driver_kind(r['driver'])) if both else ('device', r['device'], r.get('driver', ''))
        by_gpu.setdefault(key, []).append((r.get('tested_on', ''), says))
    best = 'untested'
    for runs in by_gpu.values():
        runs.sort(key=lambda x: x[0])   # stable: of one day, the later in the file is newer
        says = 'broken' if runs[-1][1] == 'broken' else max((x[1] for x in runs), key=RANK.get)
        best = max(best, says, key=RANK.get)
    return best


def tested(k, title_id=None, root=ROOT):
    """[(game version, status)] of a kit, in kit.toml's order: by its tests.toml, or by kit.toml's own word without one"""
    p = root / 'kits' / (title_id or k['title_id']) / 'tests.toml'
    builds = k.get('builds', {})
    if not p.is_file():
        return [(v, b['status']) for v, b in builds.items()]
    reports = tomllib.loads(p.read_text(encoding='utf-8')).get('device_reports', [])
    return [(v, rating(reports, v, k['version'])) for v in builds]


def tested_cell(k, title_id, root=ROOT):
    """The Tested cell: one word when a kit's game versions are alike, else each version's"""
    if not k:
        return '?'
    states = [s.capitalize() for _, s in tested(k, title_id, root)]
    words = list(dict.fromkeys(states))
    return words[0] if len(words) == 1 else ', '.join(f'{v}: {s}' for v, s in zip(versions(k), states))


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


def table(root=ROOT):
    """The released games' table (the Supported games page's and the README's) and their count"""
    lines = []
    for r in sorted(rows(root), key=lambda r: r['name'].casefold()):
        k = kit(r['title_id'], root) or {}
        shown = r['update'] or ', '.join(dict.fromkeys(versions(k))) or '?'
        link = f"[{k.get('version', '?')}]({REPO}/tree/main/kits/{r['title_id']})"
        lines.append(f"| {r['name']} | `{r['title_id']}` | {shown} | {tested_cell(k, r['title_id'], root)} | {link} | {'Yes' if r['companion'] == 'yes' else 'No'} | "
                     f"{' '.join(badge(a) for a in r['contributors'])} |")
    head = '| Game | Title ID | Game update | Tested | Kit | Companion | Brought by |\n|---|---|---|---|---|---|---|\n'
    return len(lines), head + '\n'.join(lines) + '\n'


def page(root=ROOT):
    count, rows_md = table(root)
    return ('# Supported games\n\n'
            '<!-- Written by scripts/catalog.py from catalog/games.tsv and the kits. Edit catalog/games.tsv or a kit, not this page. -->\n\n'
            f'peanuts-kits releases a build kit for {count} games. Game update shows the versions a kit builds; Tested how far '
            'the game was played on Android; Kit is the kit\'s version '
            '(the app shows it under Library › Kits); Companion whether the game is in the Eden Duo Companions catalog; Brought by the '
            'community members who brought the game to Peanuts Native.\n\n'
            '- **Verified**: built from this very kit and played for at least 10 minutes on Android, with a log anyone can read.\n'
            '- **Supported**: played on Android, but for a shorter time or not from this very kit.\n'
            '- **Experimental**: it starts on Android. How far it goes from there is not known.\n'
            '- **Untested**: nobody has reported a run on Android yet. It may not start.\n'
            '- **Broken**: it does not run on any GPU someone tried it on.\n\n'
            'This is the best of all GPUs. The app shows it for yours. [Tell us how a game runs](report-a-test.md): it takes a few minutes. '
            'See [Per-game features and requirements](game-features.md) for what each kit uses and which GPUs have reports.\n\n'
            + rows_md)


def kit_profile_summary(title_id, root=ROOT):
    """Machine-derived requirements, features, and tested GPU families for one kit folder."""
    kdir = root / 'kits' / title_id
    k = kit(title_id, root) or {}
    abi = k.get('abi', {})
    game = k.get('game', {})
    tsv = kdir / 'profile' / 'game.tsv'
    gkeys = set()
    if tsv.is_file():
        for line in tsv.read_text(encoding='utf-8', errors='replace').splitlines():
            if line and not line.startswith('#'):
                gkeys.add(line.split('\t', 1)[0].strip())

    reqs = []
    if (kdir / 'profile' / 'patches.tsv').is_file():
        reqs.append('patches')
    extra_dir = kdir / 'extra'
    if extra_dir.is_dir() and any(extra_dir.rglob('*.py')):
        reqs.append('extra-py')
    for key, label in (
        ('needs_firmware_fonts', 'firmware-fonts'),
        ('guest_vulkan', 'guest-vulkan'),
        ('ue_malloc', 'ue-malloc'),
        ('d16_pass_end', 'd16-pass-end'),
        ('push_desc_qcom_old', 'qcom-push-desc'),
        ('ram_saver', 'ram-saver'),
        ('code_word', 'code-word'),
    ):
        if key in gkeys:
            reqs.append(label)

    feats = []
    if {'option', 'option_group', 'option_patch'} & gkeys:
        feats.append('options')
    if 'recommend' in gkeys:
        feats.append('recommend')
    if {'fps_limit', 'fpslocker', 'fps_modes', 'fps_target', 'fps_lock'} & gkeys:
        feats.append('fps')
    if {'aspect', 'aspect_plan'} & gkeys:
        feats.append('aspect')
    if {'local_play', 'link_play'} & gkeys:
        feats.append('local-play')
    if 'online_play' in gkeys:
        feats.append('online-play')
    if 'cheats' in gkeys:
        feats.append('cheats')
    if (kdir / 'shaders' / 'base').is_dir() and any((kdir / 'shaders' / 'base').iterdir()):
        feats.append('shaders')
    if (kdir / 'seeds' / 'vk_prewarm.bin').is_file():
        feats.append('prewarm')

    gpus = []
    tt = kdir / 'tests.toml'
    if tt.is_file():
        reps = tomllib.loads(tt.read_text(encoding='utf-8')).get('device_reports', [])
        seen = set()
        for r in reps:
            g = r.get('gpu', '').strip()
            drv = driver_kind(r.get('driver', '')) if r.get('driver') else ''
            label = f"{g} ({drv})" if g and drv and drv != 'other' else g
            if label and label not in seen:
                seen.add(label)
                gpus.append(label)

    released_ids = {r['title_id'] for r in rows(root)}
    raw_name = k.get('name', title_id).replace('\t', ' ').replace('\n', ' ')
    clean_name = raw_name.replace('\u2014', '-').replace('\u2013', '-').replace('\u00b7', ' ')
    return {
        'title_id': title_id,
        'name': clean_name,
        'released': 'yes' if title_id in released_ids else 'no',
        'min_app': abi.get('min_app', ''),
        'needs': ','.join(abi.get('needs', [])),
        'engine': game.get('engine', ''),
        'engine_baseline': str(abi.get('engine_baseline', '')) if abi.get('engine_baseline') else '',
        'tested': tested_cell(k, title_id, root),
        'requirements': ','.join(reqs),
        'features': ','.join(feats),
        'tested_gpus': ', '.join(gpus),
    }


def all_game_summaries(root=ROOT):
    out = []
    kits_dir = root / 'kits'
    if not kits_dir.is_dir():
        return out
    for d in sorted(kits_dir.iterdir()):
        if len(d.name) == 16 and (d / 'kit.toml').is_file():
            out.append(kit_profile_summary(d.name, root))
    return out


def features_tsv(root=ROOT):
    cols = ('title_id', 'name', 'released', 'min_app', 'needs', 'engine', 'engine_baseline', 'tested', 'requirements', 'features', 'tested_gpus')
    lines = ['\t'.join(cols)]
    for s in all_game_summaries(root):
        lines.append('\t'.join(s[c] for c in cols))
    return '\n'.join(lines) + '\n'


def features_page(root=ROOT):
    items = sorted(all_game_summaries(root), key=lambda s: s['name'].casefold())
    released_n = sum(1 for s in items if s['released'] == 'yes')
    coming_n = len(items) - released_n
    rows_md = []
    for s in items:
        state = 'Released' if s['released'] == 'yes' else 'Coming'
        needs = s['needs'] or '-'
        reqs = s['requirements'].replace(',', ', ') if s['requirements'] else '-'
        feats = s['features'].replace(',', ', ') if s['features'] else '-'
        gpus = s['tested_gpus'] or '-'
        base = s['engine_baseline'] or '-'
        name = s['name'].replace('|', '\\|')
        rows_md.append(f"| {name} | `{s['title_id']}` | {state} | {s['min_app']} | {needs} | {base} | {s['tested']} | {reqs} | {feats} | {gpus} |")
    head = (
        '| Game | Title ID | Catalog | Min app | Needs | Baseline | Tested | Requirements | Features | Tested GPUs |\n'
        '|---|---|---|---|---|---|---|---|---|---|\n'
    )
    return (
        '# Per-game features and requirements\n\n'
        '<!-- Written by scripts/catalog.py from catalog/games.tsv and the kits. Edit a kit or catalog/games.tsv, not this page. -->\n\n'
        f'This table covers {len(items)} game kits ({released_n} released, {coming_n} waiting in `dev`). '
        'It is generated directly from each kit folder so requirements, features, and tested GPU families stay in sync with the files.\n\n'
        '## What app gates mean vs. playtesting\n\n'
        '- **Min app / Needs** (`[abi].min_app`, `[abi].needs` from [catalog/features.tsv](../../catalog/features.tsv)): '
        'hard app compatibility gates. An older app refuses a kit whose `needs` it lacks. '
        'They do not by themselves prove a game is playable.\n'
        '- **Tested** (`tests.toml`): real Android playtest results on listed devices and GPU drivers '
        '([how far tested](../creators/how-far-tested.md)).\n\n'
        '## Requirements and feature tags\n\n'
        '- `patches`: kit carries `profile/patches.tsv`.\n'
        '- `extra-py`: kit carries repository-only Python helper scripts under `extra/`.\n'
        '- `firmware-fonts`: profile asks for firmware fonts (`needs_firmware_fonts`).\n'
        '- `guest-vulkan`: profile uses guest Vulkan (`guest_vulkan`).\n'
        '- `ue-malloc`: profile configures Unreal allocator (`ue_malloc`).\n'
        '- `d16-pass-end`: profile sets `d16_pass_end` shader keys.\n'
        '- `qcom-push-desc`: profile configures `push_desc_qcom_old`.\n'
        '- `ram-saver`: profile sets `ram_saver` auto-default (planned after `pnk-crates` bump).\n'
        '- `code-word`: profile uses startup `code_word` rows (requires `kit.code_word`).\n'
        '- `options`: kit defines its own switches (`option`, `option_group`, `option_patch`).\n'
        '- `recommend`: kit defines recommended settings (`recommend`).\n'
        '- `fps`: kit carries frame-rate controls (`fps_limit`, `fpslocker`, `fps_modes`, `fps_target`, `fps_lock`).\n'
        '- `aspect`: kit carries aspect-ratio controls (`aspect`, `aspect_plan`).\n'
        '- `local-play` / `online-play`: kit carries multiplayer rows.\n'
        '- `cheats`: kit carries cheat metadata.\n'
        '- `shaders`: kit carries `shaders/base/` tables.\n'
        '- `prewarm`: kit carries `seeds/vk_prewarm.bin`.\n\n'
        'Machine-readable version: [catalog/game-features.tsv](../../catalog/game-features.tsv).\n\n'
        + head + '\n'.join(rows_md) + '\n'
    )


def coming(root=ROOT):
    """The kits that are not released yet (a kit folder without a row in catalog/games.tsv), by name"""
    released = {r['title_id'] for r in rows(root)}
    out = []
    for d in sorted((root / 'kits').iterdir()):
        k = kit(d.name, root)
        if k is not None and d.name not in released and len(d.name) == 16:
            out.append((k.get('name', d.name), d.name, ', '.join(dict.fromkeys(versions(k))) or '?'))
    return sorted(out, key=lambda r: r[0].casefold())


def readme(root=ROOT):
    """README.md with its generated parts (badges, the released games, the coming ones) as this writes them"""
    text = (root / 'README.md').read_text(encoding='utf-8')
    count, rows_md = table(root)
    nxt = coming(root)
    parts = {
        'badges': ('<p align="center">\n'
                   f'  <img alt="games" src="https://img.shields.io/badge/games-{count}-1E5B3A">\n'
                   f'  <img alt="coming next" src="https://img.shields.io/badge/coming_next-{len(nxt)}-F2B705">\n'
                   '  <img alt="license" src="https://img.shields.io/badge/license-GPL--3.0--only-blue">\n'
                   '</p>\n'),
        'games': (f'{count} games have a kit. Game update is the version of the game the kit is made for, Tested how far it was played on Android '
                  '([what the words mean](peanuts-docs/players/supported-games.md)), Kit the kit\'s own version, Companion '
                  'whether the game has a companion for the second screen, and Brought by who brought it to Peanuts Native. '
                  'Per-game requirements, features, and tested GPUs are in [game-features.md](peanuts-docs/players/game-features.md).\n\n' + rows_md),
        'next': ('| Game | Title ID | Game update |\n|---|---|---|\n' + ''.join(f'| {n} | `{t}` | {v} |\n' for n, t, v in nxt)),
    }
    for name, body in parts.items():
        start, end = f'<!-- {name}:start -->', f'<!-- {name}:end -->'
        i, j = text.index(start) + len(start), text.index(end)
        text = text[:i] + '\n' + body + text[j:]
    return text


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
    if '--tested' in argv:
        for d in sorted((ROOT / 'kits').iterdir()):
            k = kit(d.name)
            for v, says in tested(k, d.name) if k else []:
                print(f'{d.name}\t{v}\t{says}')
        return 0
    bad = problems()
    want = page()
    want_ftsv = features_tsv()
    want_fpage = features_page()
    if '--check' in argv:
        if not PAGE.is_file() or PAGE.read_text(encoding='utf-8') != want:
            bad.append(f'{PAGE.relative_to(ROOT).as_posix()} is out of date: run python3 scripts/catalog.py')
        if (ROOT / 'README.md').read_text(encoding='utf-8') != readme():
            bad.append('README.md is out of date: run python3 scripts/catalog.py')
        if not FEATURES_TSV.is_file() or FEATURES_TSV.read_text(encoding='utf-8') != want_ftsv:
            bad.append(f'{FEATURES_TSV.relative_to(ROOT).as_posix()} is out of date: run python3 scripts/catalog.py')
        if not FEATURES_PAGE.is_file() or FEATURES_PAGE.read_text(encoding='utf-8') != want_fpage:
            bad.append(f'{FEATURES_PAGE.relative_to(ROOT).as_posix()} is out of date: run python3 scripts/catalog.py')
    else:
        PAGE.parent.mkdir(parents=True, exist_ok=True)
        PAGE.write_text(want, encoding='utf-8', newline='\n')
        (ROOT / 'README.md').write_text(readme(), encoding='utf-8', newline='\n')
        FEATURES_TSV.parent.mkdir(parents=True, exist_ok=True)
        FEATURES_TSV.write_text(want_ftsv, encoding='utf-8', newline='\n')
        FEATURES_PAGE.write_text(want_fpage, encoding='utf-8', newline='\n')
    for b in bad:
        print(b)
    print(f'catalog: {len(rows())} released games, {len(all_game_summaries())} kits' + (f', {len(bad)} problems' if bad else ''))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
