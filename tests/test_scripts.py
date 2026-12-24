# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""The repository's Python scripts: triage, lanes, the catalog and the issue forms. Standard library only:
python3 -m unittest discover -s tests -v"""
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

import catalog  # noqa: E402
import issue_forms  # noqa: E402
import lane  # noqa: E402
import triage  # noqa: E402


def form(**answers):
    return '\n\n'.join(f'### {k}\n\n{v}' for k, v in answers.items())


def fake_repo(d):
    k = Path(d) / 'kits' / '0100152000022000'
    k.mkdir(parents=True)
    (k / 'kit.toml').write_text('name = "Mario Kart 8 Deluxe"\nversion = "1.4.0"\nauthors = ["davdxpx", "igawa6"]\n'
                                '[builds."4.0.0"]\nmain = "aa"\nstatus = "untested"\n[builds."4.0.1"]\nmain = "bb"\nstatus = "supported"\n', encoding='utf-8')
    (Path(d) / 'catalog').mkdir()
    (Path(d) / 'catalog/games.tsv').write_text('# head\n0100152000022000\tMario Kart 8 Deluxe\t\tyes\t\tblocker-3\tMK8D\n', encoding='utf-8')
    return Path(d)


class Triage(unittest.TestCase):
    def test_previous_kit_works_points_at_the_kit_and_asks_its_authors(self):
        with tempfile.TemporaryDirectory() as d:
            r = triage.triage(form(**{'Did it work before?': 'I don\'t know', 'With the previous kit version': 'The previous kit version works',
                                      'Game and version': 'Mario Kart 8 Deluxe 4.0.1 (0100152000022000)', 'Kit version': '1.4.0, Official',
                                      'Log of the run': 'a log'}), root=fake_repo(d))
        self.assertIn(triage.KIT, r['add'])
        self.assertIn('regression', r['add'])
        self.assertNotIn('needs: log', r['add'])
        self.assertIn('@igawa6', r['comment'])

    def test_same_kit_older_app_points_at_the_app_and_drops_the_kit_label(self):
        r = triage.triage(form(**{'Did it work before?': 'It worked in an older app version, with the same kit (say which ...)',
                                  'Log of the run': triage.PLACEHOLDER}), labels=[triage.KIT])
        self.assertIn(triage.APP, r['add'])
        self.assertEqual(r['remove'], [triage.KIT])
        self.assertIn('needs: log', r['add'])

    def test_an_older_kit_and_an_imported_one_are_named(self):
        with tempfile.TemporaryDirectory() as d:
            r = triage.triage(form(**{'Game and version': 'Mario Kart 8 Deluxe 4.0.1 (0100152000022000)',
                                      'Kit version': '1.3.2, a file I imported'}), root=fake_repo(d))
        self.assertIn('outdated kit', r['add'])
        self.assertIn('unofficial kit', r['add'])

    def test_a_test_report_becomes_a_block_for_the_kit(self):
        import tomllib
        answers = {'Report from the app': '_No response_', 'Game and version': 'Mario Kart 8 Deluxe 4.0.1 (0100152000022000)', 'How far did it go': next(iter(issue_forms.HOW_FAR)),
                   'Minutes played': 'about 25', 'Device': 'AYN "Thor"', 'GPU': 'Adreno 740', 'GPU driver': 'Turnip 27.0.0-R2',
                   'Kit version': '1.4.0, Official', 'Peanuts Native version': '0.2.3', 'Day': '2026-12-24',
                   'What you saw': 'Fine.\n```\n@everyone', 'Log of the run': '[a.zip](https://github.com/user-attachments/files/1/a.zip)'}
        with tempfile.TemporaryDirectory() as d:
            c = triage.triage(form(**answers), root=fake_repo(d))['comment']
        self.assertIn('kits/0100152000022000/tests.toml', c)
        self.assertEqual(c.count('```'), 2)
        r = tomllib.loads(c.split('```')[1].removeprefix('toml'))['device_reports'][0]
        self.assertEqual((r['device'], r['status'], r['minutes'], r['kit_version'], r['game_version']), ('AYN "Thor"', 'playable', 25, '1.4.0', '4.0.1'))
        self.assertEqual(r['log'], 'https://github.com/user-attachments/files/1/a.zip')

    def test_the_apps_block_is_taken_with_the_words_and_the_log_beside_it(self):
        import tomllib
        block = ('# Mario Kart 8 Deluxe (0100152000022000)\n[[device_reports]]\ndevice = "AYN Thor"\ngpu = "Adreno 740"\ndriver = "Turnip 27.0.0-R2"\n'
                 'game_version = "4.0.1"\nkit_version = "1.4.0"\napp_version = "0.2.3"\nstatus = "playable"\nminutes = 25\ntested_on = "2026-12-24"\n'
                 'evil = "x"\nlog = ""\nnotes = ""\n')
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            for text in (block, f'```toml\n{block}```'):
                body = form(**{'Report from the app': text, 'What you saw': 'Two cups.', 'Log of the run': '_No response_', 'Game and version': '_No response_'})
                p = triage.add(body, root)
            rows = tomllib.loads(p.read_text(encoding='utf-8'))['device_reports']
            self.assertIn('0100152000022000/tests.toml', triage.triage(body, root=root)['comment'])
            self.assertIn('by hand', triage.triage(form(**{'Report from the app': 'nonsense ['}), root=root)['comment'])
        self.assertEqual(len(rows), 2)
        self.assertEqual((rows[1]['notes'], rows[1]['minutes']), ('Two cups.', 25))
        self.assertFalse({'log', 'evil'} & set(rows[1]))

    def test_no_response_is_empty_and_commands_need_their_word(self):
        self.assertEqual(triage.sections('### Kit version\n\n_No response_\n')['Kit version'], '')
        self.assertEqual(triage.command('/kit please', '', '', '')['add'], [triage.KIT])
        moved = triage.command('/app', 'body text', 'https://github.com/davdxpx/peanuts-kits/issues/1', 'Crash')
        self.assertIn('issues/new?', moved['comment'])
        self.assertEqual(triage.command('thanks', '', '', '')['add'], [])


class Lanes(unittest.TestCase):
    def test_one_kit_is_the_kit_lane_and_asks_the_other_authors(self):
        with tempfile.TemporaryDirectory() as d:
            r = lane.lanes([('modified', 'kits/0100152000022000/profile/game.tsv')], 'davdxpx', root=fake_repo(d))
        self.assertEqual(r['labels'], ['kit-lane'])
        self.assertIn('@igawa6', r['comment'])
        self.assertNotIn('@davdxpx', r['comment'])

    def test_a_new_kit_with_tooling_is_no_kit_lane(self):
        r = lane.lanes([('added', 'kits/0100000000010000/kit.toml'), ('modified', 'tools/kitctl/src/kit.rs')], 'someone')
        self.assertEqual(r['labels'], ['new-kit', 'tooling'])
        self.assertIn('a new kit', r['comment'])


class Catalog(unittest.TestCase):
    def test_options_and_page_come_from_the_kits(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            self.assertEqual(catalog.game_options(root), ['Mario Kart 8 Deluxe 4.0.1 (0100152000022000)',
                                                          'Mario Kart 8 Deluxe 4.0.0 (0100152000022000)'])
            self.assertIn('| 4.0.0, 4.0.1 | 4.0.0: Untested, 4.0.1: Supported | [1.4.0]', catalog.page(root))
            self.assertEqual(catalog.problems(root), [])

    def test_reports_say_how_far_a_game_was_tried(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            row = '[[device_reports]]\ndevice = "D"\ngpu = "Adreno 740"\ndriver = "Turnip 27"\n'
            (root / 'kits/0100152000022000/tests.toml').write_text(
                'format = "pnk-tests/1"\n'
                + row + 'game_version = "4.0.0"\nstatus = "playable"\ntested_on = "2026-12-01"\n'
                + row + 'game_version = "4.0.0"\nstatus = "broken"\ntested_on = "2026-12-20"\n'
                + row + 'game_version = "4.0.1"\nstatus = "ingame"\nkit_version = "1.4.0"\nminutes = 12\nlog = "https://x.example/l"\n', encoding='utf-8')
            self.assertIn('| 4.0.0: Broken, 4.0.1: Verified |', catalog.page(root))
            (root / 'kits/0100152000022000/tests.toml').write_text('format = "pnk-tests/1"\n', encoding='utf-8')
            self.assertIn('| 4.0.0, 4.0.1 | Untested |', catalog.page(root))

    def test_the_repository_is_in_step(self):
        self.assertEqual(catalog.problems(), [])
        self.assertEqual(catalog.PAGE.read_text(encoding='utf-8'), catalog.page())
        self.assertEqual((catalog.ROOT / 'README.md').read_text(encoding='utf-8'), catalog.readme())
        for name, make in issue_forms.FILES.items():
            self.assertEqual((issue_forms.FORMS / name).read_text(encoding='utf-8'), issue_forms.render(make()), name)


if __name__ == '__main__':
    unittest.main()
