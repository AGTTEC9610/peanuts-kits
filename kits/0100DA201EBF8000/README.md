# Disney Epic Mickey: Rebrushed

Game `0100DA201EBF8000`, update 1.0.4 (base v262144), Unreal Engine 4, the same engine family as games Peanuts Native already supports. This is the first kit for the game.

## Where it stands

The game builds on the phone from this kit and plays. On Turnip T31v2 it ran in two sessions (13 and 12 minutes) at 53 to 56 fps on average (60 fps cap; its cutscenes run at 30), with no crash. The second session was played by hand into the castle quest.
With the system driver it crashed once, in the opening cutscenes. It is **experimental**: one phone, one session per driver, and the play was short and mostly in
the first area. Anyone with the game is welcome to add reports to `tests.toml`.

## What was checked

All runs were on a Retroid Pocket Nova (12 GB RAM, Snapdragon 8 Gen 2 class, Adreno 740, Android 13) with Peanuts Native 0.2.3 built from `dev` as a test app, with the kit loaded from a file
(Library, the game's card, Import .pnk kit).

| | Turnip T31v2 (27.0.0-T31v2-1.4.368) | System driver (Qualcomm 676.53) |
|---|---|---|
| Build on the phone | 14 min 56 s; 1 of 55,123 shaders could not be made | same build |
| Result | played 13 min, stopped from the game menu, no crash | crashed after about 4 min |
| Speed | 55.6 fps average, 1% low 28 fps; 153 five-second windows: median 60.2 fps, lowest 26.2 fps | 32.2 fps average in cutscenes (30 fps), 1% low 27 |
| Stutters (the app's count) | 21 | 3 |
| Memory | about 7.0 of 11 GB on the phone, 2.1 GB the game | 5.7 of 11 GB |
| Heat | SoC peak 89 C, 66 C on the overlay late in the run | SoC peak 88 C |
| Pipelines | 618 graphics and 614 compute, 0 failed, no `[RED]` line in the log | |

The Turnip session: opening cutscenes, then control of Mickey in the first dark castle room. I played to the first gameplay by hand; for part of the time I used `adb` for screenshots and logs, and to send some controller input while I was away from the device, so Mickey
stayed in that area. That shows the game is stable and draws at 60 fps there. It says nothing about later levels.

## Known problems

- **System driver:** the one run crashed with `SIGSEGV` (read of `0xa8`) at `vulkan.adreno.so+0x1ed124`, during the opening cutscenes. One dark cutscene frame before it had
  garbled geometry. Use Turnip until someone shows the system driver works.
- **One shader** of the 55,123 is not made. The build log lists it; some effects may not show.
- **The profile is a first one.** `profile/game.tsv` was made from the game's survey by a script and then run. Its address-region comment says the game's
  regions reach alias +62 GB in the first 15 s, past the profile's 4.38 GB alias region; the game ran anyway on this phone, and that is untouched here.

## Not checked

Saves, audio quality over a long time, any area after the first room, a second phone or GPU, the `.nup` update or DLC layering, long sessions, handheld mode, the
companion. Frame times are the app's own report and the host's pace lines; no external capture.

## Logs

The game log, readiness report, `vk_pipelines.keys` and the system-driver crash log of these runs are attached to the pull request.
