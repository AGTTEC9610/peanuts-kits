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
import close_in_progress  # noqa: E402
import collect_reports  # noqa: E402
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

    def test_app_block_falls_back_to_game_version_and_minutes(self):
        block = ('# Mario Kart 8 Deluxe, 0100152000022000\n[[device_reports]]\ndevice = "AYN Thor"\ngpu = "Adreno 740"\n'
                 'driver = "Turnip 27.0.0-R2"\nkit_version = "1.4.0"\napp_version = "0.2.3"\nstatus = "ingame"\n'
                 'tested_on = "2026-12-26"\nlog = ""\nnotes = ""\n')
        body = form(**{'Report from the app': block, 'Game and version': '1.308e', 'Minutes played': '21', 'What you saw': 'Sprite glitch.'})
        with tempfile.TemporaryDirectory() as d:
            title, row = triage.reported(triage.sections(body), root=fake_repo(d))
        self.assertEqual(title, '0100152000022000')
        self.assertEqual((row['game_version'], row['minutes']), ('1.308e', 21))

    def test_app_block_extracts_log_from_what_you_saw(self):
        url = 'https://github.com/user-attachments/files/999/0100152000022000-test.log'
        block = ('# Mario Kart 8 Deluxe, 0100152000022000\n[[device_reports]]\ndevice = "Phone"\ngpu = "Adreno 650"\n'
                 'driver = "Turnip"\ngame_version = "4.0.1"\nstatus = "ingame"\ntested_on = "2026-12-26"\nlog = ""\nnotes = ""\n')
        body = form(**{'Report from the app': block, 'What you saw': f'GPU hung:\n[test.log]({url})', 'Log of the run': '_No response_'})
        with tempfile.TemporaryDirectory() as d:
            _, row = triage.reported(triage.sections(body), root=fake_repo(d))
        self.assertEqual(row['log'], url)

    def test_app_block_keeps_existing_fields_over_form_fallback(self):
        url_block = 'https://github.com/user-attachments/files/1/from-block.log'
        url_notes = 'https://github.com/user-attachments/files/2/from-notes.log'
        block = ('# Mario Kart 8 Deluxe, 0100152000022000\n[[device_reports]]\ndevice = "AYN Thor"\ngpu = "Adreno 740"\n'
                 'driver = "Turnip"\ngame_version = "4.0.1"\nminutes = 15\nstatus = "playable"\ntested_on = "2026-12-26"\n'
                 f'log = "{url_block}"\nnotes = ""\n')
        body = form(**{'Report from the app': block, 'Game and version': '9.9.9', 'Minutes played': '99',
                       'What you saw': f'Saw {url_notes}', 'Log of the run': '_No response_'})
        with tempfile.TemporaryDirectory() as d:
            _, row = triage.reported(triage.sections(body), root=fake_repo(d))
        self.assertEqual((row['game_version'], row['minutes']), ('4.0.1', 15))
        # Log of the run is empty, so What you saw link is found before row['log'] as before; test existing Log of the run keeps priority
        body2 = form(**{'Report from the app': block, 'Game and version': '9.9.9', 'Minutes played': '99',
                        'What you saw': 'Clean.', 'Log of the run': '_No response_'})
        with tempfile.TemporaryDirectory() as d:
            _, row2 = triage.reported(triage.sections(body2), root=fake_repo(d))
        self.assertEqual((row2['game_version'], row2['minutes'], row2['log']), ('4.0.1', 15, url_block))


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

    def test_game_features_matrix_derives_requirements_and_gpus(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            kdir = root / 'kits/0100152000022000'
            (kdir / 'profile').mkdir(parents=True, exist_ok=True)
            (kdir / 'profile/game.tsv').write_text('name\tMario Kart 8 Deluxe\nlocal_play\t1\nfps_limit\t60\nneeds_firmware_fonts\ton\noption\tx\n', encoding='utf-8')
            (kdir / 'profile/patches.tsv').write_text('format\t1\n', encoding='utf-8')
            (kdir / 'shaders/base').mkdir(parents=True, exist_ok=True)
            (kdir / 'shaders/base/shader_map.tsv').write_text('a\tb\n', encoding='utf-8')
            (kdir / 'tests.toml').write_text(
                'format = "pnk-tests/1"\n[[device_reports]]\ndevice = "AYN Thor"\ngpu = "Adreno 740"\n'
                'driver = "Turnip 27.0.0-R2"\ngame_version = "4.0.1"\nstatus = "playable"\ntested_on = "2026-12-24"\n',
                encoding='utf-8',
            )
            s = catalog.kit_profile_summary('0100152000022000', root)
            self.assertEqual(s['requirements'], 'patches,firmware-fonts')
            self.assertEqual(s['features'], 'options,fps,local-play,shaders')
            self.assertEqual(s['tested_gpus'], 'Adreno 740 (turnip)')
            self.assertIn('0100152000022000\tMario Kart 8 Deluxe\tyes', catalog.features_tsv(root))
            self.assertIn('patches, firmware-fonts', catalog.features_page(root))

    def test_the_repository_is_in_step(self):
        self.assertEqual(catalog.problems(), [])
        self.assertEqual(catalog.PAGE.read_text(encoding='utf-8'), catalog.page())
        self.assertEqual((catalog.ROOT / 'README.md').read_text(encoding='utf-8'), catalog.readme())
        self.assertEqual(catalog.FEATURES_TSV.read_text(encoding='utf-8'), catalog.features_tsv())
        self.assertEqual(catalog.FEATURES_PAGE.read_text(encoding='utf-8'), catalog.features_page())
        for name, make in issue_forms.FILES.items():
            self.assertEqual((issue_forms.FORMS / name).read_text(encoding='utf-8'), issue_forms.render(make()), name)


class CollectReports(unittest.TestCase):
    @staticmethod
    def app_issue(number, login='tester', gpu='Adreno 740', driver='Turnip 27.0.0-R2', status='playable',
                  notes='Runs nicely.', log='', tested_on='2026-12-25', game_version='4.0.1'):
        block = (
            '# Mario Kart 8 Deluxe, 0100152000022000\n'
            '[[device_reports]]\n'
            'device = "AYN Thor"\n'
            f'gpu = "{gpu}"\n'
            f'driver = "{driver}"\n'
            f'game_version = "{game_version}"\n'
            'kit_version = "1.4.0"\n'
            'app_version = "0.2.3"\n'
            f'status = "{status}"\n'
            'minutes = 15\n'
            f'tested_on = "{tested_on}"\n'
            f'log = "{log}"\n'
            'notes = ""\n'
        )
        return {
            'number': number,
            'author': {'login': login},
            'body': form(**{'Report from the app': block, 'What you saw': notes, 'Log of the run': log or '_No response_'}),
        }

    def test_collects_valid_report_with_by_and_closes(self):
        import tomllib
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            summary, pr_body = collect_reports.collect([self.app_issue(209, login='Lma333Prog')], root=root)
            self.assertEqual(summary['added_count'], 1)
            self.assertEqual(summary['added_ids'], [209])
            self.assertEqual(summary['seen_ids'], [209])
            self.assertIn('Closes #209', pr_body)
            self.assertIn('<!-- peanuts-kits-reports-seen: 209 -->', pr_body)
            rows = tomllib.loads((root / 'kits/0100152000022000/tests.toml').read_text(encoding='utf-8'))['device_reports']
            self.assertEqual(rows[0]['by'], 'Lma333Prog')
            self.assertEqual(rows[0]['status'], 'playable')

    def test_skips_seen_and_duplicate_reports(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            p = root / 'kits/0100152000022000/tests.toml'
            p.write_text(
                'format = "pnk-tests/1"\n\n[[device_reports]]\ndevice = "AYN Thor"\ngpu = "Adreno 740"\n'
                'driver = "Turnip 27.0.0-R2"\ngame_version = "4.0.1"\nstatus = "playable"\ntested_on = "2026-12-25"\n',
                encoding='utf-8',
            )
            existing = '<!-- peanuts-kits-reports-seen: 201 -->\n<!-- peanuts-kits-reports-added: 201 -->\n'
            issues = [self.app_issue(201, notes='Already handled'), self.app_issue(202, notes='Duplicate row')]
            summary, pr_body = collect_reports.collect(issues, existing_body=existing, root=root)
            self.assertEqual(summary['added_count'], 0)
            self.assertEqual(summary['skipped_seen'], [201])
            self.assertEqual(summary['skipped_duplicate'], [202])
            self.assertIn('<!-- peanuts-kits-reports-seen: 201,202 -->', pr_body)
            self.assertIn('Closes #201', pr_body)

    def test_rolls_back_failing_kitctl_and_autofixes_gpu_name(self):
        import tomllib
        from unittest import mock
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            issues = [
                self.app_issue(210, gpu='Qualcomm Adreno 740'),
                self.app_issue(211, status='broken', notes=''),
            ]
            def fake_check(kitctl, r, tid):
                txt = (r / 'kits' / tid / 'tests.toml').read_text(encoding='utf-8')
                if 'Qualcomm Adreno 740' in txt:
                    return False, 'tests.toml: report 1 (AYN Thor): gpu is "Qualcomm Adreno 740", write "Adreno 740"'
                if 'status = "broken"' in txt:
                    return False, 'tests.toml: report 2 (AYN Thor): a broken game needs notes: what goes wrong'
                return True, 'ok'
            with mock.patch.object(collect_reports, 'run_kitctl_check', side_effect=fake_check):
                summary, pr_body = collect_reports.collect(issues, kitctl=Path('kitctl'), root=root)
            self.assertEqual(summary['added_ids'], [210])
            self.assertEqual(summary['seen_ids'], [210])
            self.assertEqual([x['number'] for x in summary['needs_review']], [211])
            self.assertEqual(summary['added'][0]['auto_fixed_gpu'], 'Qualcomm Adreno 740 -> Adreno 740')
            self.assertIn('## Needs a human look', pr_body)
            self.assertIn('#211', pr_body)
            rows = tomllib.loads((root / 'kits/0100152000022000/tests.toml').read_text(encoding='utf-8'))['device_reports']
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]['gpu'], 'Adreno 740')

    def test_dry_run_restores_tests_toml(self):
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            p = root / 'kits/0100152000022000/tests.toml'
            summary, _ = collect_reports.collect([self.app_issue(220)], root=root, dry_run=True)
            self.assertEqual(summary['added_count'], 1)
            self.assertFalse(p.exists())

    def test_normalizes_gpu_driver_and_infers_single_build_version(self):
        import tomllib
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            (root / 'kits/0100152000022000/kit.toml').write_text(
                'name = "Mario Kart 8 Deluxe"\nversion = "1.4.0"\nauthors = ["davdxpx"]\n'
                '[builds."4.0.1"]\nmain = "bb"\nstatus = "supported"\n',
                encoding='utf-8', newline='\n',
            )
            issue = {
                'number': 230,
                'author': {'login': 'tester'},
                'body': (
                    '### Report from the app\n\n'
                    '# Mario Kart 8 Deluxe, 0100152000022000\n'
                    '[[device_reports]]\n'
                    'device = "Phone X"\n'
                    'gpu = "Xclipse 540)"\n'
                    'driver = "TurnipZ 0.3.0 (Mesa 27.0.0-devel)"\n'
                    'app_version = "0.2.3"\n'
                    'status = "ingame"\n'
                    'minutes = 10\n'
                    'tested_on = "2026-12-25"\n'
                ),
            }
            summary, _ = collect_reports.collect([issue], root=root)
            self.assertEqual(summary['added_count'], 1)
            rows = tomllib.loads((root / 'kits/0100152000022000/tests.toml').read_text(encoding='utf-8'))['device_reports']
            self.assertEqual(rows[0]['gpu'], 'Xclipse 540')
            self.assertEqual(rows[0]['driver'], 'Turnip TurnipZ 0.3.0 (Mesa 27.0.0-devel)')
            self.assertEqual(rows[0]['game_version'], '4.0.1')

    def test_clamps_future_tested_on_to_issue_created_date(self):
        import tomllib
        with tempfile.TemporaryDirectory() as d:
            root = fake_repo(d)
            issue = self.app_issue(240, tested_on='2099-01-01')
            issue['createdAt'] = '2026-12-28T05:25:47Z'
            summary, _ = collect_reports.collect([issue], root=root)
            self.assertEqual(summary['added_count'], 1)
            rows = tomllib.loads((root / 'kits/0100152000022000/tests.toml').read_text(encoding='utf-8'))['device_reports']
            self.assertEqual(rows[0]['tested_on'], '2026-12-28')


class CloseInProgress(unittest.TestCase):
    def test_new_kit_closes_labeled_and_unlabeled_wip_issues(self):
        files = [('added', 'kits/0100152000022000/kit.toml'), ('added', 'kits/0100152000022000/profile/game.tsv')]
        issues = [
            {'number': 10, 'title': 'Mario Kart 8 Deluxe (0100152000022000)', 'labels': [{'name': 'kit-in-progress'}],
             'author': {'login': 'alice'}, 'body': '### What it is\n\nA new game (no kit yet)\n'},
            {'number': 11, 'title': 'Kit in progress: Mario Kart 8 Deluxe (0100152000022000)', 'labels': [],
             'author': {'login': 'bob'}, 'body': 'Working on it.'},
        ]
        res = close_in_progress.find_matches(files, 'charlie', issues)
        self.assertEqual(res, [
            {'number': 10, 'title_id': '0100152000022000', 'is_new': True},
            {'number': 11, 'title_id': '0100152000022000', 'is_new': True},
        ])

    def test_update_pr_closes_only_same_author_wip_issue(self):
        files = [('modified', 'kits/0100152000022000/kit.toml')]
        issues = [
            {'number': 20, 'title': 'Kit in progress: Mario Kart 8 Deluxe (0100152000022000)', 'labels': [{'name': 'kit-in-progress'}],
             'author': {'login': 'Alice'}, 'body': '### What it is\n\nA fix or improvement of an existing kit\n'},
            {'number': 21, 'title': 'Kit in progress: Mario Kart 8 Deluxe (0100152000022000)', 'labels': [{'name': 'kit-in-progress'}],
             'author': {'login': 'bob'}, 'body': '### What it is\n\nAnother version of a game that has a kit\n'},
        ]
        res = close_in_progress.find_matches(files, 'alice', issues)
        self.assertEqual(res, [{'number': 20, 'title_id': '0100152000022000', 'is_new': False}])

    def test_ignores_regular_bug_issues_and_bulk_prs(self):
        new_files = [('added', 'kits/0100152000022000/kit.toml')]
        bug_issue = [{'number': 30, 'title': 'Crash in MK8D (0100152000022000)', 'labels': [{'name': 'bug'}],
                      'author': {'login': 'alice'}, 'body': '0100152000022000 crashes'}]
        self.assertEqual(close_in_progress.find_matches(new_files, 'alice', bug_issue), [])

        bulk_files = [(f'added', f'kits/010000000000000{i}/kit.toml') for i in range(6)]
        wip_issue = [{'number': 31, 'title': 'Kit in progress: Test (0100000000000001)', 'labels': [{'name': 'kit-in-progress'}],
                      'author': {'login': 'alice'}, 'body': ''}]
        self.assertEqual(close_in_progress.find_matches(bulk_files, 'alice', wip_issue), [])


if __name__ == '__main__':
    unittest.main()
