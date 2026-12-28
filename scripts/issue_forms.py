#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 davdxpx
"""Writes the GitHub issue forms (.github/ISSUE_TEMPLATE/<n>_*.yml) from one source, so the fields the forms share stay alike.

    python3 scripts/issue_forms.py          # write the forms
    python3 scripts/issue_forms.py --check  # exit 1 if a form differs from what this script writes

The games and their versions are the released kits' (scripts/catalog.py). The forms follow Peanuts Native's own (its
scripts/issue_forms.py): the fields come from what issues had to ask for again and again. What is new here is the kit: its
version and source, and whether the previous kit version shows the problem too. With those two answers scripts/triage.py can
tell a kit's fault from the app's in most reports, and labels the issue so (suspect: kit, suspect: app).
"""
from pathlib import Path
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
FORMS = ROOT / '.github/ISSUE_TEMPLATE'
REPO = 'https://github.com/davdxpx/peanuts-kits'
APP_REPO = 'https://github.com/igawa6/peanuts-native'
DISCORD = 'https://discord.gg/r6vBWKAqCK'
OTHER_VERSION = 'One of these games, but another update or the base game (say which below)'
ANOTHER_GAME = 'Another game a kit exists for (say which below; not for requests)'
NO_REQUESTS = ('**Requests for new games are not accepted.** Issues are for problems with the games and versions a released kit covers '
               f'(the [Supported games]({REPO}/blob/main/peanuts-docs/players/supported-games.md) list). An issue asking for a game, another '
               'version or DLC is closed. Making a kit yourself? Use **Kit in progress**.\n')

_spec = importlib.util.spec_from_file_location('catalog', Path(__file__).with_name('catalog.py'))
catalog = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(catalog)


# ---- Elements ----

def md(text):
    return {'type': 'markdown', 'attributes': {'value': text}}


def field(kind, id_, label, description=None, placeholder=None, value=None, options=None, multiple=False, required=False):
    a = {'label': label}
    if description: a['description'] = description
    if multiple: a['multiple'] = True
    if options is not None: a['options'] = options
    if placeholder: a['placeholder'] = placeholder
    if value: a['value'] = value
    e = {'type': kind, 'id': id_, 'attributes': a}
    if required: e['validations'] = {'required': True}
    return e


def text(id_, label, description=None, placeholder=None, value=None, required=False):
    return field('textarea', id_, label, description, placeholder, value, required=required)


def line(id_, label, description=None, placeholder=None, required=False):
    return field('input', id_, label, description, placeholder, required=required)


def save_zip(label, why):
    """The optional save field (Game problem, Setup or app problem): the app's Back up saves, or the backup folder with its manifest zipped"""
    return text('save', label, why + (
        "Hold the game's cover › **Saves** › **Back up saves**. If it makes a `.zip`, drag that file into this box. Otherwise zip the newest "
        "folder in `Switch2/save-backups/<title ID>/` together with the `.manifest.tsv` beside it (then **Import save** checks every file), "
        "and drag the zip in. GitHub takes files up to 25 MB.\n"
        "A save holds your progress, not game data, so it is fine to attach; it can hold the names you gave in the game.\n"),
        'Drag the save .zip here')


def pick(id_, label, options, description=None, multiple=False, required=True):
    return field('dropdown', id_, label, description, options=options, multiple=multiple, required=required)


def checks(id_, label, options, description=None):
    """options: [(text, required)]"""
    return {'type': 'checkboxes', 'id': id_, 'attributes': {'label': label, **({'description': description} if description else {}),
                                                              'options': [{'label': t, **({'required': True} if r else {})} for t, r in options]}}


LANGUAGE = 'Write in English if you can; another language is fine too.'
NO_FILES = 'Never attach game files, keys, firmware or anything extracted from a game. Logs, saves and screenshots are fine.'


def rules(play='I play a dump of a game I own, made with my own console.'):
    return checks('rules', 'Rules', [(play, True), ('I am not attaching, offering or linking game files, keys or firmware.', True)],
                  'Posts that share, offer or ask for game files, keys or links are edited or removed.')


def what(description):
    return text('what', 'What happened', description, required=True)


OFTEN = pick('often', 'How often', ['Every time', 'Sometimes', 'Once so far'])

REGRESSION = pick('regression', 'Did it work before?', [
    'It never worked, or this is the first try',
    'It worked before a kit update (the app stayed the same)',
    'It worked in an older app version, with the same kit (say which app version in "Anything else")',
    'It worked before both the app and the kit were updated',
    'It worked before a game update',
    'It worked before I changed a setting, the driver or a mod',
    "I don't know",
], 'Kit updates come by themselves (Library › Kits lists them with their notes); app updates from the app\'s update page.')


def example_game(root=ROOT):
    """The example in the free text boxes: the catalog's first game (name order) with a display version, as (name, title ID, version), so
    the forms name a game a kit exists for without this script naming one"""
    for r in sorted(catalog.rows(root), key=lambda r: r['name'].casefold()):
        vs = [v for v in catalog.versions(catalog.kit(r['title_id'], root) or {}) if v and v[0].isdigit()]
        if vs:
            return r['name'], r['title_id'], vs[-1]
    raise SystemExit('issue forms: no released kit has a display version')


def game_fields(which):
    """The game and its version as one pick (a form cannot make one list depend on another), and a line for one that is not listed"""
    name, title, shown = example_game()
    return [
        pick('game', 'Game and version', catalog.game_options() + [OTHER_VERSION, ANOTHER_GAME],
             f'Every game with every version a released kit builds: pick {which}, as its card shows it. Not listed? Pick one of the last '
             'two lines and write it below.'),
        line('game_other', 'Game and version, if not in the list', 'The name, the title ID (16 characters, on the game\'s sheet) and the '
             f'update, in either form ({shown} or v65536).', f'{name}, {title}, {shown}'),
    ]


def release():
    return line('release', 'Peanuts Native version', 'Settings › About shows it. In an older version, please try the newest first: many '
                'problems are fixed there.', '0.3.0', required=True)


KIT = [
    line('kit_version', 'Kit version', 'Library › Kits › the game shows it, with where it came from (Official, a creator, or a file you '
         'imported). Write the source too.', '1.4.0, Official', required=True),
    pick('kit_previous', 'With the previous kit version', [
        'The same problem with the previous kit version',
        'The previous kit version works',
        'Not tried',
        'There is no previous version (the first kit of this game)',
    ], 'Library › Kits › the game › **Use previous version**, then play the same place again. This is the quickest way to tell whether the '
       'kit or the app is the cause, so it is worth the minute.'),
]


DEVICE = [
    pick('device', 'Device', [
        'AYN Thor',
        'AYN Odin (2, 3 or another)',
        'Retroid Pocket Duo',
        'Retroid Pocket with the Dual Screen add-on',
        'Another Retroid Pocket',
        'AYANEO Pocket DS',
        'Another handheld',
        'Phone',
        'Foldable phone',
        'Tablet',
    ]),
    line('model', 'Model', 'The exact model, and for the Thor its variant (Base, Pro or Max).', 'AYN Thor Max', required=True),
    pick('chip', 'Chip', [
        'Snapdragon 8 Elite Gen 5 (Adreno 840)',
        'Snapdragon 8 Elite (Adreno 830)',
        'Snapdragon 8s Gen 4 (Adreno 825)',
        'Snapdragon 8 Gen 3 (Adreno 750)',
        'Snapdragon 8s Gen 3 (Adreno 735)',
        'Snapdragon 8 Gen 2 (Adreno 740), as in the AYN Thor',
        'Snapdragon 8 Gen 1 or 8+ Gen 1 (Adreno 730)',
        'Snapdragon 888, 870 or 865 (Adreno 660 or 650)',
        'Snapdragon 7 series (for example 7+ Gen 2 or 7+ Gen 3)',
        'Snapdragon G series (G3x Gen 2, G3 Gen 3, ...)',
        'Qualcomm Dragonwing (as in the Retroid Pocket Duo)',
        'Snapdragon 6 or 4 series, or older',
        'MediaTek Dimensity or Helio (Mali GPU)',
        'Samsung Exynos (Xclipse or Mali GPU)',
        'Google Tensor',
        "Another chip, or I don't know",
    ], 'The device\'s settings show it under About phone, or look the model up. The chip, not the GPU alone.'),
    pick('ram', 'RAM', ['Less than 8 GB', '8 GB (Android may show 7.x GB)', '12 GB', '16 GB', '24 GB or more']),
    pick('android', 'Android version', ['Android 12 or 12L', 'Android 13', 'Android 14', 'Android 15', 'Android 16', 'Android 17', 'Newer than Android 17',
                                        'Older than Android 12']),
]

DRIVER = [
    pick('driver', 'GPU driver (Settings › GPU driver, or the game\'s own)', [
        'System driver',
        'Turnip by Mr. Purple (T-numbers, for example T30)',
        'Turnip Gen8 by StevenMXZ (V-numbers, for example V39)',
        'Another Turnip (mainline Mesa, TurnipZ, Turnip Duo, ...)',
        'PanVK (Mali)',
        'RADV (Xclipse)',
        'Another custom driver',
        "I don't know",
    ], 'The one the game used: a game can have its own. Its log says which driver it really loaded.'),
    line('driver_version', 'Driver name and version, if not the system driver', 'As Settings › GPU driver lists it.', 'Turnip Gen8 V39'),
]

READINESS = pick('readiness', 'Readiness check (Settings › Readiness check)', ['Ready', 'Ready, with limits', 'Not ready', 'Not run'],
                 'Its **Copy report** copies the full text: paste it into "Anything else" when it says more than Ready.')

STORAGE = ['Internal storage', 'microSD card', 'USB drive or SSD', "I don't know"]

LOG_BLOCK = '<details>\n<summary>Log (click to expand)</summary>\n\n```text\npaste the log here, or delete this block when you attach the file\n```\n\n</details>\n'

BUILD_LOG_HOW = ("Tap **Share log** on the game's card on Home (it shows while a build has stopped or failed), on the Prepare card, or hold the "
                 "game's cover › **Help** › **Share log…**, and pick **Newest build** when it asks; then **Save to a folder**, and drag that .zip "
                 "into this box as it is.")


def searched(extra=()):
    return checks('checks', 'Before sending', [('I searched the open issues, and this is not one of them.', False)] + list(extra))


def anything(description):
    return text('extra', 'Anything else', description)



# ---- The forms ----

def game_problem():
    return {
        'name': 'Game problem',
        'description': 'A game crashes, freezes, shows a black screen, draws wrong, runs slowly, sounds wrong, or its controls or saves misbehave',
        'labels': ['bug', 'triage'],
        'body': [
            md('Thanks for the report. Your device is probably not the one this was tested on, so these details are what a problem is traced '
               'with. Most fields are a pick from a list.\n'
               'A game here is the app and the game\'s **kit** together: the kit says how the app builds and runs the game. The two kit fields '
               'below tell which of them is at fault, so a report reaches the right people at once.\n'
               '**Adding a game went wrong** (the import, Prepare or the companion)? Use **Build problem**. **The kit does not download, '
               'install or update**? Use **Kit download or install problem**. Keys, firmware, the library, storage, a driver or the app '
               f'itself go to [Peanuts Native]({APP_REPO}/issues/new/choose).\n'
               f'{NO_FILES} {LANGUAGE}\n'),
            what('What you did and what you saw, and where in the game (a level, a menu, a scene, a race). Text on the screen is worth '
                 'copying in, word for word.'),
            pick('kind', 'What goes wrong', [
                'The game closes or crashes',
                'The game freezes (the picture stops; say whether sound goes on)',
                'Black or blank screen',
                'Objects, characters, water or sky are black, missing or invisible',
                'Flicker, glow, particles or effects look wrong',
                'Text, menus or videos look wrong',
                'It runs slowly, stutters or the frame rate drops',
                'The game runs too fast or too slow (its speed, not the frame rate)',
                'The device gets hot, or the app says it is too hot',
                'Sound (crackling, missing, out of sync)',
                'Controls, gyro or touch',
                'Saves (not saved, lost, or will not load)',
                'The companion on the second screen',
                'Something else (say what in "What happened")',
            ], multiple=True, description='Pick all that apply.'),
            pick('when', 'When', [
                'When the game starts, before its title screen',
                'In the game\'s menus',
                'While playing',
                'After playing for a while (minutes or hours)',
                'After coming back to the game (from Home, or closing and opening the lid)',
                'Other (say when in "What happened")',
            ]),
            OFTEN,
            REGRESSION,
            *game_fields('the one the game runs with'),
            *KIT,
            release(),
            *DEVICE,
            *DRIVER,
            pick('driver_tried', 'With another driver', [
                'The same problem with another driver',
                'Only with this driver',
                'Not tried',
            ]),
            READINESS,
            pick('settings', 'Settings you changed for this game', [
                'Nothing, all as they came',
                'Console mode (docked or handheld)',
                'Resolution, its scale, or Dynamic resolution',
                'Upscaler or FSR sharpness',
                'Frame rate cap (not "Game owned")',
                'Hold 60 fps',
                'Frame generation',
                'Use fast cores',
                'RAM saver',
                'Advanced switches, Tester settings or extra environment',
                'Swap screens',
                'Mods (say which in "Anything else")',
            ], 'Pick all that apply, and give the values in "Anything else".', multiple=True, required=False),
            pick('controls', 'Controls used, if the problem is with controls', [
                'The device\'s own buttons',
                'A Bluetooth controller (Switch Pro, Xbox, DualSense, ...)',
                'A USB controller',
                'On-screen controls',
                'The device\'s gyro',
                'A controller\'s gyro',
            ], multiple=True, required=False),
            text('log', 'Log of the run', (
                "Right after the problem, before you start the game again: hold the game's cover › **Help** › **Share log…** and pick "
                "**Newest game run** when it asks, or Settings › Help › **Share log**. After \"The game stopped unexpectedly\", the dialog's "
                "**Share log** works too. Its file name starts with the game's title ID. The log names the kit and its version, so it is the "
                "proof of which kit ran.\n"
                "Best: save the file, zip it and drag the .zip into this box. Or paste the whole log into the block below (it is collapsed in "
                "the issue), and keep the `<details>` lines.\n"), value=LOG_BLOCK, required=True),
            text('build_log', 'Build log, if the problem began after a build',
                 'When the game ran before and the problem began after it was built, prepared or updated again (a kit update can ask for '
                 'that). ' + BUILD_LOG_HOW, 'Drag the build log .zip here'),
            save_zip('Save zip, to reproduce it', (
                "With your save, the problem can be played on another device instead of guessed at: most of all when it happens at a certain "
                "place or point in the game (for a crash before the title screen it is not needed). Back up right where the problem starts.\n")),
            line('save_from', 'From the save to the problem',
                 'Which slot or file to load and what to do from there. Say so if the save comes from another game version than the one '
                 'picked above, a console or an emulator.', 'Slot 2: walk north out of the village; it freezes on the bridge'),
            anything('The values of the settings you changed, the readiness report, a phone cooler or charger, other apps open, screenshots '
                     'or a short video (a link to YouTube or similar is fine).'),
            searched([
                ("The log is from the run with the problem, of this game (its file name starts with the game's title ID).", True),
                ("I built the game again after the last app or kit update when the app asked for it, or it was built with these versions.",
                 False),
            ]),
            rules(),
        ],
    }


def build_problem():
    return {
        'name': 'Build problem',
        'description': 'Adding a game went wrong: the import, Prepare or the companion failed, stopped or never finished, or the app closed during it',
        'labels': ['bug', 'build', 'triage'],
        'body': [
            md('Thanks for the report. A build is traced with its **build log**, so that field matters most. Most other fields are a pick '
               'from a list.\n'
               '**The game was built and then misbehaves** when you play? Use **Game problem**. **The kit does not download or install**? '
               f'Use **Kit download or install problem**. Not listed, no Build button, Wrong version or File gone: [Peanuts Native]({APP_REPO}/issues/new/choose).\n'
               f'{NO_FILES} The build log holds none of them. {LANGUAGE}\n'),
            what('What you did and what you saw.'),
            line('message', 'The message on the card', 'Word for word, as the game\'s card or the Prepare card shows it.',
                 'Finding the shaders stopped'),
            pick('stage', 'Where it stopped', [
                'Getting the build kit',
                'Importing (reading the NSP, XCI or dump folder)',
                'Converting the game\'s code',
                'Finding or translating the shaders',
                'Companion (downloading or installing it)',
                'It finished, but the card still asks to build or prepare',
                "I don't know",
            ], 'The step the card showed last, with its percentage in "What happened" if it had one.'),
            pick('outcome', 'What the build did', [
                'It failed with a message',
                'It stopped or paused, and Resume does not get further',
                'The progress stands still for a long time',
                'The app closed during it',
                'The device restarted, or got very hot',
                'Something else (say what in "What happened")',
            ]),
            OFTEN,
            REGRESSION,
            *game_fields('the one you built (another update means Build anyway)'),
            *KIT,
            pick('source', 'What you built it from', [
                'An NSP',
                'An XCI',
                'A dump folder (exefs and romfs)',
                'A .nup package',
                'Something else (say what in "What happened")',
            ]),
            pick('mods', 'Mods', ['No mods', 'With mods (say which and their version in "What happened")']),
            pick('game_storage', 'Where the game files are', STORAGE),
            pick('build_storage', 'Where the build goes (Settings › Library › Build folder)', STORAGE),
            line('free', 'Free space before the build', 'Roughly, on the storage the build went to. The build log\'s summary has it too.',
                 '40 GB'),
            release(),
            *DEVICE,
            READINESS,
            text('build_log', 'Build log', BUILD_LOG_HOW + (
                '\nIt holds the build\'s own log, its step logs, the job\'s state and a summary (the app, the kit, the device, memory, free '
                'space, and why Android ended the app if it did). Never keys, game files, `.nup` files or saves. If you tried again since, '
                'that is fine: the log keeps the recent tries one after the other.\n'), 'Drag the build log .zip here', required=True),
            anything('The readiness report, what you tried (Resume, Retry, Rebuild, a restart, the previous kit version), whether another '
                     'game builds, a screenshot of the card.'),
            searched([("The build log is of this game (its file name has the game's title ID).", True)]),
            rules('I build from a dump of a game I own, made with my own console.'),
        ],
    }


def kit_problem():
    return {
        'name': 'Kit download or install problem',
        'description': 'A kit does not download, install or update, Library › Kits shows something wrong, or a .pnk file will not import',
        'labels': ['bug', 'kit-delivery', 'triage'],
        'body': [
            md('For a game that misbehaves while you play, use **Game problem**; for a build that fails, **Build problem**.\n'
               f'{NO_FILES} {LANGUAGE}\n'),
            pick('area', 'What it is about', [
                'A kit does not download (Library › Kits, or while a game builds)',
                'A kit update is offered again and again, or never',
                'The app says a kit needs a newer app version',
                'A .pnk file I picked does not import ("Not Supported Yet" card or Library › Kits › Use a kit file)',
                'The kit\'s source (Official, a creator, unsigned) or its warning looks wrong',
                'Use previous version does not work',
                'The kit\'s notes or version in the app are wrong',
                'Something else',
            ]),
            what('What you did, step by step, and what you saw.'),
            line('message', 'The message the app shows', 'Word for word.', 'This kit needs Peanuts Native 0.3.1 or newer'),
            OFTEN,
            line('game', 'Game', 'Its name and title ID, as its card or sheet shows them.', 'Mario Kart 8 Deluxe, 0100152000022000'),
            *KIT[:1],
            line('pnk_file', 'The .pnk file, for an import', 'Where it came from (a pull request\'s artifact, a creator, Mistel) and its '
                 'file name. Attach it only if it is your own kit.', 'kits-pr-123 artifact, 0100152000022000-1.4.1.pnk'),
            pick('network', 'Network', ['Wi-Fi', 'Mobile data', 'No internet (offline)', 'A VPN or private DNS']),
            release(),
            *DEVICE,
            text('log', 'Log or screenshots', "Settings › Help › **Share log** right after it happened, or a screenshot of Library › Kits.",
                 'Drag the log or screenshots here'),
            anything('What you tried, anything that differs from a usual setup (a firewall, a custom ROM).'),
            searched(),
            rules(),
        ],
    }


def kit_in_progress():
    return {
        'name': 'Kit in progress',
        'description': 'Tell others you are making the kit of a game (a new game, another version, or a fix), so no one does the same work twice',
        'labels': ['kit-in-progress'],
        'body': [
            md('Thanks for building one. This issue is a claim, not a request: it says who works on which kit, and is closed by the kit\'s pull '
               'request. Start from [Make a kit](' + REPO + '/blob/main/peanuts-docs/creators/README.md): it walks from your own dump to the '
               'pull request with Mistel and kitctl. Search the open **Kit in progress** issues first.\n'
               f'{NO_FILES} {LANGUAGE}\n'),
            line('game', 'Game', 'Its name and title ID.', 'Super Mario Odyssey, 0100000000010000', required=True),
            line('versions', 'Game versions', 'The versions the kit will cover (display version, and the build ID from a log if you have it).',
                 '1.3.0 and 1.4.1', required=True),
            pick('work', 'What it is', [
                'A new game (no kit yet)',
                'Another version of a game that has a kit',
                'A fix or improvement of an existing kit',
                'Better shaders or prewarm data for an existing kit',
            ]),
            text('plan', 'What you plan and how far you are', 'What works already, what you are on, what you need help with.', required=True),
            pick('devices', 'Device you test on', ['AYN Thor', 'Another Snapdragon handheld or phone', 'A Mali or Xclipse device', 'Several devices']),
            checks('rules', 'Rules', [('I make the kit from a dump of a game I own, made with my own console.', True),
                                      ('The kit will hold no game files, keys or anything extracted from a game, only what the format allows.',
                                       True)]),
        ],
    }


def host_gap():
    return {
        'name': 'Core fix request',
        'description': 'A game works only with a profile key or option (for example core_preempt). Ask for the fix in the app\'s core so every '
                       'game gets it',
        'labels': ['host-gap', 'suspect: app'],
        'body': [
            md('A kit makes a game better than on the console; it should never be what makes the game work. When a game needs a key or a DM_ '
               'switch to draw or run correctly, the cause is in the shared core, and this form asks for that fix so every game gets it. You can '
               'keep the key in your kit pull request meanwhile: link this issue in it. A maintainer carries it to Peanuts Native with /app. '
               f'{LANGUAGE}\n'),
            line('game', 'Game', 'Its name, title ID and version, as its card or sheet shows them.', 'Super Mario Odyssey, 0100000000010000, 1.4.1',
                 required=True),
            line('workaround', 'Key or switch that makes it work', 'The game.tsv key or DM_ switch, and its value.', 'core_preempt lock',
                 required=True),
            text('without', 'What happens without it', 'What you see or hear, and where in the game.', required=True),
            line('device', 'Device and GPU driver', 'Device, chip, Android version, and the driver (Turnip and its version, or the system driver).',
                 'AYN Thor Pro, Snapdragon 8 Gen 2, Android 13, Turnip 27.0.0-R2', required=True),
            line('pr', 'Kit pull request', 'Its number, if there is one.', '#123'),
            text('log', 'Log, if you can', 'Drag in the log of a run without the key: hold the game\'s cover › **Help** › **Share log…** and '
                 'pick **Newest game run** when it asks.'),
            checks('rules', 'Rules', [("My post has no game files, keys, firmware or links to them, and doesn't ask for any.", True)]),
        ],
    }


def tooling_problem():
    return {
        'name': 'Kit tooling or docs problem',
        'description': 'kitctl, a check of this repository, a workflow, the release, or a page of peanuts-docs is wrong or fails',
        'labels': ['tooling'],
        'body': [
            md('A problem with Mistel itself goes to [its own issues](https://github.com/davdxpx/mistel/issues). Give paths only as far as '
               f'they matter. {LANGUAGE}\n'),
            pick('area', 'What it is about', [
                'kitctl (check, pack, import)',
                'A check on my pull request (Kit rules, Policy, Docs, Kit lane)',
                'The release, the feed or the index',
                'A page of peanuts-docs',
                'The issue forms or the labels',
                'Something else',
            ]),
            what('What you ran or read, and what happened.'),
            line('where', 'Where', 'The command, the check\'s name and pull request, or the page.', 'kitctl check 0100152000022000'),
            line('version', 'Commit', 'git rev-parse --short HEAD, or the pull request.', '79aa6e2'),
            pick('os', 'Computer', ['Linux', 'macOS', 'Windows', 'Windows with WSL', 'Only on GitHub (a check or the release)']),
            text('output', 'The output', 'The whole output of the failing step, from its start.', value=LOG_BLOCK, required=True),
            anything('What you tried, what you expected.'),
            searched(),
        ],
    }


def question():
    return {
        'name': 'Question or development topic',
        'description': 'Ask how kits work, or discuss how to make, test or review one',
        'body': [
            md('For a problem, use one of the problem forms: their logs and details are what a problem is traced with. How a game runs on '
               f'your device goes into a **Test report**, a chat about it on the [Discord]({DISCORD}); requests for new games are not accepted.\n'
               '**No game files, keys, firmware or links to them**: don\'t share them, offer them or ask where to get them. Peanuts Native '
               f'works with your own dump of a game you own. Posts that break this are edited or removed. {LANGUAGE}\n'),
            pick('kind', 'What is this?', [
                'A question about kits (what they are, where they come from, updates)',
                'A development topic (making, testing or reviewing a kit)',
                'A mistake in peanuts-docs',
                'Something else',
            ]),
            text('body', 'Your post', 'What you want to know or tell, and why. For development, the kit and the part you are looking at, and '
                                      'what you have read or tried so far.', required=True),
            line('context', 'Device, app version, kit and game, if they matter', placeholder='AYN Thor Max, Peanuts Native 0.3.0, Mario Kart 8 '
                 'Deluxe kit 1.4.0'),
            text('links', 'Logs, screenshots or links', 'Anything that goes with the post.'),
            checks('rules', 'Rules', [("My post has no game files, keys, firmware or links to them, and doesn't ask for any.", True)]),
        ],
    }


# What a test report can say (kits/<title ID>/tests.toml): the answer, and the status it stands for. scripts/triage.py reads the answers.
HOW_FAR = {
    'I played on, past the first scene, and nothing serious was wrong': 'playable',
    'I played on, past the first scene, but something serious was wrong (say what below)': 'ingame',
    'It reached its title screen, a menu or the opening, no further': 'menus',
    'It showed something and stopped before that': 'boots',
    'It does not run, or cannot be played (say what happens below)': 'broken',
}


def test_report():
    return {
        'name': 'Test report',
        'description': 'Tell others how a game runs on your device, good or bad. No git, no files to edit',
        'labels': ['test-report'],
        'body': [
            md('Thank you! Your report is what the app shows to players with the same GPU before they build a game. Good news counts as much '
               'as bad news.\n'
               'Want a problem fixed? Use **Game problem** instead, it asks for what a fix needs.\n'
               f'{NO_FILES} {LANGUAGE}\n'),
            # The app opens this form with the box filled in (?template=8_test_report.yml&report=...): its name and the id "report" stay.
            text('report', 'Report from the app', 'The app fills this in: leave it as it is, and go on with **What you saw** and the log. Empty? Then '
                 'answer the questions below instead.'),
            text('notes', 'What you saw', 'One or two sentences: how far you got, and what went wrong if something did.'),
            text('log', 'Log of the run', "With a log, ten minutes and the newest kit, the game counts as verified. Hold the game's cover › **Help** › "
                 '**Share log…** › **Newest game run**, save the file and drag it into this box.'),
            md('### Only if the first box is empty\n'),
            pick('game', 'Game and version', catalog.game_options() + [OTHER_VERSION, ANOTHER_GAME], 'Not listed? Pick one of the last two lines '
                 'and write it in **What you saw**.', required=False),
            pick('status', 'How far did it go', list(HOW_FAR), required=False),
            line('minutes', 'Minutes played', 'After the first scene, in one go. A number is enough.', '25'),
            line('device', 'Device', 'Its model.', 'AYN Thor'),
            line('gpu', 'GPU', 'As Settings › About shows it.', 'Adreno 740'),
            line('driver', 'GPU driver', 'Turnip and its version, or Qualcomm, Mali or Xclipse for the system driver. Settings › GPU driver shows it.',
                 'Turnip 27.0.0-R2'),
            line('kit_version', 'Kit version', 'Library › Kits › the game shows it.', '1.4.0'),
            line('app_version', 'Peanuts Native version', 'Settings › About shows it.', '0.2.3'),
            line('tested_on', 'Day', 'Year-month-day.', '2026-12-24'),
            rules(),
        ],
    }


def with_notice(make):
    """The form, its first text block starting with NO_REQUESTS (so the notice is the first thing a form shows)"""
    def made():
        f = make()
        first = f['body'][0]['attributes']
        first['value'] = NO_REQUESTS + '\n' + first['value']
        return f
    return made


FILES = {
    '1_game_problem.yml': with_notice(game_problem),
    '2_build_problem.yml': with_notice(build_problem),
    '3_kit_problem.yml': with_notice(kit_problem),
    '4_kit_in_progress.yml': kit_in_progress,
    '5_core_fix_request.yml': host_gap,
    '6_tooling_problem.yml': tooling_problem,
    '7_question.yml': with_notice(question),
    '8_test_report.yml': test_report,
}


# ---- YAML ----

def q(s):
    return json.dumps(s, ensure_ascii=False)


def block(lines, key, s, indent):
    lines.append(' ' * indent + f'{key}: |')
    for ln in s.rstrip('\n').split('\n'):
        lines.append((' ' * (indent + 2) + ln) if ln else '')


def render(form):
    out = ['# Written by scripts/issue_forms.py: change that script, then run it.', f'name: {q(form["name"])}',
           f'description: {q(form["description"])}']
    if form.get('labels'):
        out.append('labels: [' + ', '.join(q(x) for x in form['labels']) + ']')
    out.append('body:')
    for e in form['body']:
        out.append(f'  - type: {e["type"]}')
        if 'id' in e:
            out.append(f'    id: {e["id"]}')
        out.append('    attributes:')
        for k, v in e['attributes'].items():
            if k == 'options':
                out.append('      options:')
                for o in v:
                    if isinstance(o, dict):
                        out.append(f'        - label: {q(o["label"])}')
                        if o.get('required'):
                            out.append('          required: true')
                    else:
                        out.append(f'        - {q(o)}')
            elif isinstance(v, bool):
                out.append(f'      {k}: {"true" if v else "false"}')
            elif '\n' in v:
                block(out, k, v, 6)
            else:
                out.append(f'      {k}: {q(v)}')
        if e.get('validations'):
            out.append('    validations:')
            out.append('      required: true')
    return '\n'.join(out) + '\n'


def main(argv):
    check = '--check' in argv
    bad = []
    FORMS.mkdir(parents=True, exist_ok=True)
    for name, make in FILES.items():
        path = FORMS / name
        want = render(make())
        if check:
            if not path.is_file() or path.read_text(encoding='utf-8') != want:
                bad.append(name)
        else:
            path.write_text(want, encoding='utf-8', newline='\n')
    extra = sorted(p.name for p in FORMS.glob('*.yml') if p.name != 'config.yml' and p.name not in FILES)
    if extra:
        print('forms this script does not write: ' + ', '.join(extra))
        return 1
    if bad:
        print('out of date (run python3 scripts/issue_forms.py): ' + ', '.join(bad))
        return 1
    print('issue forms: ' + ('up to date' if check else 'written') + f' ({len(FILES)})')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
