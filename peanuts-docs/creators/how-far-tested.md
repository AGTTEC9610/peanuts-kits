# How far tested

The app shows a player, before they build a game, how far others got with it on the same GPU. That comes out of test reports. They are in `tests.toml`
beside the kit, and are no part of the `.pnk`: a new report needs no new kit version, and nobody has to update or build anything for it. Every release
puts them into the feed.

No git? The [Test report form](https://github.com/davdxpx/peanuts-kits/issues/new?template=8_test_report.yml) asks for the same things. A maintainer puts
your answers into the file. [Report a test](../players/report-a-test.md) is the short guide.

## What a status says

| Status | It says |
|---|---|
| **Verified** | the game was built from exactly this kit version and played for at least 10 minutes, and the log is linked |
| **Supported** | it was played past the first scene, for a shorter time, with another kit version, or without a log |
| **Experimental** | it starts, and only a title screen, a menu or the opening was reached |
| **Broken** | it does not run on this GPU with this driver |
| **Untested** | nobody has reported a run on Android |

Nobody writes these words by hand. `kitctl` works them out of the reports, for each game version, GPU and kind of driver:

- The newest report decides when it says broken. Otherwise the best one counts. So a good run after a fix clears an old broken one.
- A game version has the best status of all its GPUs.
- A new kit version is no longer verified until someone plays it. It stays supported.
- A game version without a report is untested, also when another version of the game was played.

## A report

`kits/<title ID>/tests.toml`. Put yours at the end:

```toml
format = "pnk-tests/1"

[[device_reports]]
device = "AYN Thor"
gpu = "Adreno 740"
driver = "Turnip 27.0.0-R2"
game_version = "1.4.1"
kit_version = "1.2.0"
app_version = "0.2.3"
status = "playable"
minutes = 25
tested_on = "2026-12-24"
log = "https://github.com/user-attachments/files/..."
by = "your-login"
notes = "The first two worlds. Shadows flicker in the forest."
```

| Key | Needed | What goes there |
|---|---|---|
| `device` | yes | the model, without a serial number |
| `gpu` | yes | make and number: `Adreno 740`, `Mali-G57`, `Immortalis-G925`, `Xclipse 940`, `PowerVR BXM-8-256` |
| `driver` | yes | begins with its kind: `Turnip`, `Qualcomm`, `PanVK`, `Mali`, `Samsung`, `RADV` or `Imagination`; then its version |
| `game_version` | yes | as in `kit.toml` |
| `status` | yes | how it went: `perfect`, `playable` or `ingame` (played past the first scene; `ingame` with a serious fault), `menus` or `boots` (it only started), `broken` |
| `tested_on` | yes | the day, `YYYY-MM-DD` |
| `kit_version`, `app_version` | for verified | the versions you played with |
| `minutes` | for verified | minutes of play after the first scene. Title screens, menus, films and loading do not count |
| `log` | for verified | the address of the log, for example of a file in an issue or a pull request |
| `by` | no | your GitHub login, if you want it there |
| `notes` | when broken | how far you got, what goes wrong |

- Runs on a Mac, an iPhone, a PC or an emulator do not count.
- One report for each GPU driver you played with.
- Some reports were made from older notes. They lack what nobody wrote down, and their `notes` say so.

`kitctl check <title ID>` says what is wrong with a report. `kitctl tested <title ID>` prints what comes out of them.

## `status` in `kit.toml`

It is what the app shows for a kit from a file, which has no reports. Write `supported`, `experimental` or `untested`. A change of it alone is no reason
for a new kit version: in the feed the reports decide.
