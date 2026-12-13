# Contributing to peanuts-kits

Thank you for contributing a build kit to `peanuts-kits`. Every kit reviewed and merged here graduates into the official Tier-1 Peanuts Native release feed.

## Rules for Every Pull Request

1. **One Title ID per PR:** Put all files for a game under `kits/<TITLE_ID>/`, where `<TITLE_ID>` is the 16-character uppercase hexadecimal Switch Title ID matching `title_id` in `kit.toml` (for synthetic examples, use `0100000000ABC000`).
2. **Zero Game Data (Hard Gate):** Never commit game binaries, RomFS dumps, decryption keys (`prod.keys`, `title.keys`), `.nup`/`.nsp`/`.xci`/`.nca`/`.nso`/`.nro` files, `.spv` binaries, `dmsh_vk.lib`, `vk_prewarm.bin`, or any file over 10 MiB.
3. **LF Line Endings & UTF-8:** All TOML, TSV, JSON, Python, and Markdown files must use Unix LF (`\n`) line endings.
4. **No Private Keys or Forged Signatures:** Signing (`kit.sig`) is performed strictly offline by maintainers after PR approval. Never commit private keys or unsigned placeholder `.sig` files.
5. **No Raw Code Cuts Without Justification:** Prefer typed `patch-ops/1` operations with exact `expect` bytes. If `[[raw_cut]]` is unavoidable, set `capabilities.raw_code_cuts = true` in `kit.toml` and explain why in `reason` and your PR description.

## Required & Recommended Files

| Path | Required | Format | Purpose |
|---|---|---|---|
| `kit.toml` | Yes | `pnk/1` | Identity, `[abi]` (`core_api`, `min_app`, `engine_baseline`), `[builds]`, `[capabilities]`, `[modules]` |
| `compat.toml` | Yes | `pnk-compat/1` | Overall status, feature matrix, `[[device_reports]]` telemetry, `[[known_issues]]` |
| `profile/runtime.toml` | Recommended | `pnk-runtime/1` | Engine family/preset, memory facts, `[policies.*]`, `[driver_overrides.*]` |
| `profile/patches.toml` | Optional | `patch-ops/1` | Typed patch operations (`[[op]]`) with mandatory hex `expect` bytes |
| `display/screen.toml` | Optional | `pnk-display/1` | Aspect ratio and safe-area native screen-fill metadata |
| `seeds/index.toml` | Optional | `pnk-seeds/1` | Prewarm seed index mapping GPU/driver families to `.seed` files |
| `README.md` | Recommended | Markdown | Tested builds, hardware notes, and known caveats |

## Tier-1 / Canary Device Telemetry Requirements

Kits claiming `confidence = "device-verified"` in `compat.toml` must include at least one `[[device_reports]]` entry measured on real hardware (using an isolated save copy on the test build) with all of the following fields:

- `device`, `game_version`, `status`, `fps_avg`
- `temp_c_avg` and `temp_c_peak` (Celsius)
- `power_w_avg` (Watts)
- `cpu_frame_ms` and `gpu_frame_ms` (Milliseconds)
- `ram_peak_mb` and `ram_drift_mb_per_min` (Megabytes)

## Running Checks Before Opening a PR

```sh
python scripts/validate_kits.py
python -m unittest discover -s tests -v
python scripts/build_feed.py --out dist/feed.v1.json
```

If you have `mistel-cli` installed locally, cross-check your kit with Mistel's Rust validator as well:

```sh
python scripts/validate_kits.py --mistel-cli /path/to/mistel-cli
```
