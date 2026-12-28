#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""The repository's policy, over every tracked file and the commits of a pull request (.github/workflows/policy.yml):

  - no game data: no game, key, firmware or container file anywhere, no file larger than MAX_FILE;
  - the kit files people write (kit.toml, NOTES.tsv, runtime.toml, compat.toml, tests.toml, Markdown) have LF line ends and no byte order mark;
  - every top-level entry is one this repository has (TOP);
  - no em dash, en dash or middle dot in the text this repository writes (everything outside kits/);
  - no commit names an AI tool as its author, committer or co-author (the project's rule: commits carry the people who made them).

    python3 scripts/policy.py [--commits <base>..<head>]
"""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MAX_FILE = 32 << 20
TOP = {'.gitattributes', '.github', '.gitignore', 'AGENTS.md', 'CLAUDE.md', 'CONTRIBUTING.md', 'LICENSE', 'NOTICE', 'README.md', 'SECURITY.md',
       'catalog', 'core.lock', 'kits', 'peanuts-docs', 'scripts', 'tests', 'tools', 'trust'}
FORBIDDEN_EXT = {'.nsp', '.nsz', '.xci', '.xcz', '.nca', '.ncz', '.nso', '.nro', '.nup', '.keys', '.key', '.pem', '.p12', '.romfs',
                 '.bfres', '.szs', '.sarc', '.bntx', '.pak', '.ucas', '.utoc', '.dll', '.exe', '.so'}
FORBIDDEN_NAME = {'prod.keys', 'title.keys', 'dev.keys', 'main', 'main.npdm', 'rtld', 'sdk', 'dmsh_vk.lib'}
# The kit files people write here. A profile's tables are data the packer hashes as they are (some came with a CR from Peanuts Native,
# and changing a byte would change the game's shader inputs), so they are left as they are.
AUTHORED = {'kit.toml', 'NOTES.tsv', 'runtime.toml', 'compat.toml', 'tests.toml'}
# Text this repository writes outside the kits (pages, forms, scripts): no em or en dashes and no middle dots
WRITTEN = {'.md', '.yml', '.yaml', '.py', '.rs', '.toml', '.tsv', '.sh', '.ps1', '.json', '.txt'}
AI = re.compile(r'\b(claude|anthropic|chatgpt|openai|codex|copilot|gemini|cursor ?ai|devin)\b', re.I)
TRAILER = re.compile(r'^(co-authored-by|signed-off-by|generated-by|assisted-by):(.*)$', re.I | re.M)
GENERATED = re.compile(r'generated (with|by) .*(claude|chatgpt|copilot|gemini|codex|ai\b)', re.I)


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, encoding='utf-8', errors='replace', check=True).stdout


def files_problems():
    out = []
    for rel in git('ls-files', '-z').split('\0'):
        if not rel:
            continue
        p = ROOT / rel
        name, top = p.name, rel.split('/')[0]
        if top not in TOP:
            out.append(f'{rel}: no such top-level entry in this repository ({", ".join(sorted(TOP))})')
        spv = p.suffix.lower() == '.spv' and not re.fullmatch(r'kits/[^/]+/compat/[^/]+\.spv', rel)   # a fix table's SPIR-V only (pnk-kits.md)
        if re.fullmatch(r'kits/[^/]+/extra/vk_prewarm\.bin', rel):
            out.append(f'{rel}: prewarm seeds belong in seeds/vk_prewarm.bin so kitctl packs them into the .pnk')
        if p.suffix.lower() in FORBIDDEN_EXT or name in FORBIDDEN_NAME or spv:
            out.append(f'{rel}: a game, key or binary file; this repository holds none (peanuts-docs/creators/what-a-kit-holds.md)')
        if not p.is_file():
            continue
        size = p.stat().st_size
        if size > MAX_FILE:
            out.append(f'{rel}: {size >> 20} MiB, files here stay under {MAX_FILE >> 20} MiB')
        if not rel.startswith('kits/') and p.suffix.lower() in WRITTEN:
            text = p.read_text(encoding='utf-8', errors='replace')
            for ch, what in (('\u2014', 'an em dash'), ('\u2013', 'an en dash'), ('\u00b7', 'a middle dot')):
                if ch in text:
                    out.append(f'{rel}: {what}; write a comma, a colon, a hyphen or | instead')
        if rel.startswith('kits/') and (name in AUTHORED or p.suffix.lower() == '.md'):
            b = p.read_bytes()
            if b'\r' in b:
                out.append(f'{rel}: CR line ends; kits use LF only (the digests hash the bytes)')
            if b.startswith(b'\xef\xbb\xbf'):
                out.append(f'{rel}: a UTF-8 byte order mark; kits have none')
    return out


def commit_problems(span):
    out = []
    for sha in git('rev-list', span).split():
        meta = git('show', '-s', '--format=%an%n%ae%n%cn%n%ce%n%B', sha)
        who, body = meta.split('\n')[:4], '\n'.join(meta.split('\n')[4:])
        hits = [w for w in who if AI.search(w)] + [m.group(0) for m in TRAILER.finditer(body) if AI.search(m.group(2))]
        if GENERATED.search(body):
            hits.append(GENERATED.search(body).group(0))
        if hits:
            out.append(f'commit {sha[:10]}: names an AI tool ({"; ".join(h.strip() for h in hits)}); commits carry the people who made them only')
    return out


def main(argv):
    problems = files_problems()
    if '--commits' in argv:
        problems += commit_problems(argv[argv.index('--commits') + 1])
    for p in problems:
        print(p)
    print(f'policy: {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
