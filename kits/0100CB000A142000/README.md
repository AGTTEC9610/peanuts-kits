# Phoenix Wright: Ace Attorney Trilogy (`0100CB000A142000`)

Update 1.1.0 (`v196608`) over the base game, Nintendo SDK 5.5.0, Unity 2017.4.8f1 (IL2CPP) on NVN. The profile is adapted from [nxnative](https://github.com/seedds/nxnative/tree/924c55ab992f435b337d79b06f4272b6b472cb35/dm/games/0100CB000A142000).

## Status

**Provisional.** The first Phoenix Wright case reached its opening after starting a new game. The runtime reported about 60 game frames per second. A transient visual glitch was seen on the first-run update notice with the earlier development APK. The notice rendered legibly in the current-dev Turnip run.

The current-dev test APK at `3ae9f5714df6` and a freshly built Windows pack reached interactive dialogue in the first case from an empty test save on Mesa Turnip v27.0.0-20261211 (git-8a34e9a029). Late runtime samples were 59.8–60.0 game FPS (16.7 ms). The Android boot route targets 1,200 frames by 30 seconds, based on the initial no-input portion of that run. Game process PSS sampled in dialogue was about 1511 MiB.

## Tested on

- Retroid Pocket 6, Snapdragon 8 Gen 2 (Adreno 740).
- Qualcomm system Vulkan driver (69e13475cb).
- Peanut Usagi development APK and a Windows-built Android pack. The device run predates the rebase to Peanuts Native `dev`.

## Builds

See [game.tsv](game.tsv) for the module build IDs. The device logged main build `c5b5d28842207c47bd0fc97137e5e75f` for update 1.1.0.

## Graphics and memory

The initial development split used a local layout for stripped Unity 2017.4.8f1 assets. The current upstream reader reproduces all four shader tables without that local layout.

The current PC full split found 21,768 unique shader stages. The full run took 10.05 s and the Fast Prepare targeted run took 5.35 s on Windows. Their shader map, facts, shader pairs and PSO pairs matched byte for byte. The timings were taken with other builds running and do not establish a speedup.

## Open

- Later gameplay, the current-dev Qualcomm driver run, and replay through the automated device harness remain open. The test used the existing baseline 0 renderer defaults.
