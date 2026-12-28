# Feature Gates and Architecture Gating

Peanuts Native and **peanuts-kits** decide whether a build kit works on a given app by matching declared capability names, never by comparing app version strings alone. This keeps `0.2.3`, source builds, and `0.3.0+` / `core-v2` safe when new engine features, `game.tsv` keys, or CPU architectures land.

For the low-level `.pnk` bundle and `PnEngineConfig` contract, see [Core-to-kit contract](core/core-kit-contract.md) and [Portable .pnk kits](pnk-kits.md). For updating `core.lock`, see [Moving the core](../maintainers/core-lock.md).

## 1. How `[abi].needs` and `FEATURES` work

Two lists stay synchronized 1:1:

- **App side:** `FEATURES` in `crates/android-pack-jni/src/lib.rs` of Peanuts Native lists every capability the installed app build implements.
- **Catalog side:** [catalog/features.tsv](../../catalog/features.tsv) defines every feature name a kit may declare in `kit.toml` under `[abi].needs`, using four tab-separated columns (`name`, `app`, `keys`, `what`).

| Column | Purpose |
|---|---|
| `name` | Lower-case capability name in `<area>.<feature>` form (`kit.*`, `nvn2.*`, `hid.*`, `friends.*`, `rewriter.*`, `movies.*`, `arch.*`). Names are never removed or given a new meaning. |
| `app` | First release version that ships the feature (`X.Y.Z`), used as the human-readable `min_app` shown to players. |
| `keys` | Optional comma-separated `profile/game.tsv` keys that require this feature. Leave empty for runtime or binary capabilities that have no exclusive `game.tsv` key yet. |
| `what` | Short plain-English description for contributors and players. |

A kit is accepted by an app when **every** name in `[abi].needs` appears in that app's `FEATURES` list, regardless of what the app's version string says. That lets a fork or source build that already includes a fix run the kit immediately while older release apps refuse it cleanly before download or build.

`[abi].needs` is separate from two other fields:

- **`engine_baseline` (epoch window):** pins verified core default behavior across Vulkan, NVN, Host, and Packer ([Core-to-kit contract](core/core-kit-contract.md#universal-epoch-gates-pnepochegateid-and-baseline-pinning)). Because `0.2.3` only supports up to epoch `3`, any kit with `engine_baseline >= 4` must declare `min_app = "0.3.0"`.
- **`tests.toml` / `[builds.<ver>].status`:** tracks real-device playtesting (`verified`, `supported`, `experimental`, `broken`, `untested`). Feature gates answer whether the app *can* run the kit; test reports answer how *well* it ran ([How far tested](../creators/how-far-tested.md)).

### Feed fallback for older apps

When a newer version of a kit adds a feature gate (for example `0.3.0`), the signed feed keeps the newest compatible version under `older`. An older app (`0.2.3`) keeps using the newest kit it supports and tells the player that a newer kit version is waiting for an app update. After the app updates, the cached feed is re-evaluated against the new `FEATURES` list without extra network traffic.

## 2. Enforcement in `kitctl` and catalog CI

`kitctl check` (`tools/kitctl/src/kit.rs`) and [scripts/catalog.py](../../scripts/catalog.py) enforce the contract automatically across every kit in `kits/`:

1. **Known feature names:** every entry in `[abi].needs` must exist in [catalog/features.tsv](../../catalog/features.tsv).
2. **Required key gates:** for every feature whose `app` is newer than `core.lock`'s `[abi].min_app` (`0.2.3`), any kit whose `profile/game.tsv` contains a key from the `keys` column must list that feature in `[abi].needs` and set `[abi].min_app` to at least that feature's `app` version.
3. **No base features in `needs`:** features already shipped in `core.lock`'s `[abi].min_app` (`0.2.3`, currently `kit.options` and `kit.recommend`) must not be listed in `[abi].needs`.
4. **Epoch baseline floor:** kits with `engine_baseline >= 4` must declare `min_app = "0.3.0"` or newer.
5. **Capability consistency:** `[capabilities]` in `kit.toml` must match what the kit actually declares and carries.
6. **Generated player and catalog tables:** `python3 scripts/catalog.py --check` verifies [catalog/game-features.tsv](../../catalog/game-features.tsv) and [peanuts-docs/players/game-features.md](../players/game-features.md) stay in sync with every kit's `kit.toml` and `profile/game.tsv`.

### Current 0.3.0+ gates

The live source of truth is [catalog/features.tsv](../../catalog/features.tsv). As of `core.lock` on `pnk-crates` `093ee326a887`:

- `nvn2.mesh` (`0.3.0`): NVN2 mesh shader recording and replay.
- `nvn2.dlss` (`0.3.0`): NVN2 DLSS stand-in upscaler replay.
- `kit.code_word` (`0.3.0`, key `code_word`): startup `code_word` patch rows (needs `pnk-profile` conversion support before kits use it).
- `kit.ram_saver` (`0.3.0`, key `ram_saver`): automatic RAM saver default on devices with 16 GiB RAM or less (activates when the app and `core.lock` bump past `a3011d8`).
- `arch.arm32` (`0.3.0`): 32-bit ARM (AArch32) game execution.
- `hid.vibration-session` (`0.3.0`): host `hid` vibration-session HLE (`Begin/EndForcedVibrationSession`).
- `friends.play-history-key` (`0.3.0`): host friends play history key without co-op node (`peanuts-native#3777`).
- `rewriter.jump-masked-tbnz` (`0.3.0`): NSO rewriter masked `tbnz` jump-table recognizer (`peanuts-native#856`).
- `movies.eos-last-time` (`0.3.0`): movie decoder end-of-stream last frame timestamp fix (`peanuts-native#1311`).
- `kit.guest_vulkan` (`0.3.0`, keys `guest_vulkan`, `guest_spirv`): preserves `guest_vulkan` and `guest_spirv` profile keys in the `.pnk` index overlay (`peanuts-native#4010`).

## 3. 32-bit ARM (`arch.arm32`) and mixed-architecture titles (planned for 0.3.0+ / `core-v2`)

32-bit Switch games live in the same `kits/<title_id>/` catalog and signed feed as 64-bit games. There is no separate 32-bit folder, feed, or parallel UI. Three game shapes must stay clean:

### Pure 32-bit games

Examples: *New Super Mario Bros. U Deluxe*, *Pikmin 3 Deluxe*, *Luigi's Mansion 2 HD*.

- `profile/game.tsv` sets `arch 32` (default is `64`, omitted on existing 64-bit kits so nothing changes for them).
- `kit.toml` sets `[abi].needs = ["arch.arm32"]` and `min_app = "0.3.0"`.
- Apps without `"arch.arm32"` in `FEATURES` reject the kit cleanly before download or build.
- Once `arch` lands in `pnk-profile`, `arch` is added to the `keys` column of `arch.arm32` in `catalog/features.tsv` so `kitctl check` blocks any `arch 32` kit that omits the gate.

### Hybrid title IDs (32-bit and 64-bit updates under one title ID)

Example: *Mario Kart 8 Deluxe* (`0100152000022000`), where updates before `4.0.0` are 32-bit and `4.0.0+` are 64-bit.

- Do **not** place `arch.arm32` in the kit's global `[abi].needs`, because that would lock older apps out of playing the 64-bit builds (`4.0.0` / `4.0.1`).
- Instead, mark only the 32-bit `build` row with per-build `arch=32` (verified against the NPDM `is_64bit` flag during import).
- When a player selects a 32-bit update on an app without `"arch.arm32"`, the app explains plainly that this specific update is 32-bit and asks them to use a 64-bit update (such as `4.0.0+`) or an app version with 32-bit support.
- On an app with `"arch.arm32"`, both 32-bit and 64-bit builds work from the same kit.

### Multi-program collections

Example: *Super Mario 3D All-Stars*, where different programs inside one collection can use different architectures.

- Each program keeps its own `.pnk` kit keyed by its own program ID.
- Each kit declares its own `arch` and `[abi].needs` independently. No special collection kit format is needed.

## 4. App UI contract

All gated features and 32-bit games use one unified app experience:

- **Unified cards and pipelines:** same Home cards, build queue, save layout, and settings pages as 64-bit games (no parallel `Arm32*` UI or storage stack).
- **Plain-English refusals:** when a kit in Build kits or manual import requires a feature missing from `FEATURES`, map the feature name to clear player text (for example, `arch.arm32` as "32-bit game support", `nvn2.dlss` / `nvn2.mesh` as "Switch 2 graphics support", `kit.ram_saver` as "automatic RAM saver") alongside `min_app`.
- **Honest status labels:** Game Info and Readiness display a simple `32-bit` label (initially experimental until stability bars are met), and settings that do not apply to a given architecture stay hidden instead of doing nothing.
- **Unbuilt 32-bit dumps on older apps:** show a clear message naming the required app version instead of a generic unsupported state.

## 5. Checklist: adding a new feature gate

1. **`davdxpx/pnk-crates` (if a new `game.tsv` key is added):** parse, validate, and round-trip the key in `pnk-profile` with strict unit tests.
2. **Peanuts Native (`core-v2` / `dev`):** add the capability string to `FEATURES` in `crates/android-pack-jni/src/lib.rs`, keeping the exact `<area>.<feature>` name.
3. **Android UI copy:** add a plain-English label for the feature name so refusals in Build kits and manual import explain what is missing.
4. **`davdxpx/peanuts-kits`:**
   - Add the row to [catalog/features.tsv](../../catalog/features.tsv) with `name`, target `app`, `keys` (only keys that do not break existing `core.lock` kits), and `what`.
   - Keep `core.lock`'s `[abi].min_app` unchanged so existing kits remain valid on `0.2.3`.
   - Tag only the kits that actually require the new feature (`needs` + `min_app`).
   - Run `kitctl check`, `python3 scripts/catalog.py --check`, `python3 scripts/policy.py`, `python3 scripts/check_links.py`, and `python3 -m unittest tests/test_scripts.py`.
5. **Enablement order:** never add a feature name to a released app's `FEATURES` until the runtime behavior is verified on real hardware.
