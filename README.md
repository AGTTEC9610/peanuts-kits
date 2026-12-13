# peanuts-kits

Canonical build-kit catalog for **Peanuts Native** (`.pnk` v1).

`peanuts-kits` separates game-specific profiles, typed patch operations, multi-version shader maps, GPU pipeline prewarm seeds, native screen-fill rules, and device compatibility telemetry from the Peanuts Native app release cycle.

> **Zero Game Data Policy:** This repository never contains commercial game binaries, RomFS assets, decryption keys (`prod.keys` / `title.keys`), `.nup` containers, or compiled shader blobs. Kits carry only declarative configuration, hashes, offsets/patterns, prewarm keys, and test telemetry.

## Repository Layout

```text
peanuts-kits/
├── kits/
│   └── <TITLE_ID>/              # One canonical kit project per 16-hex uppercase Title ID
│       ├── kit.toml             # Manifest (format = "pnk/1"), [abi], [builds], [capabilities], [modules]
│       ├── compat.toml          # Device compatibility & thermal/power/RAM telemetry (pnk-compat/1)
│       ├── README.md            # Human-readable notes & tested hardware summary
│       ├── profile/
│       │   ├── runtime.toml     # Core v2 typed runtime policies (pnk-runtime/1)
│       │   └── patches.toml     # Typed expect-verified patch operations (patch-ops/1)
│       ├── display/
│       │   └── screen.toml      # Native screen-fill rules (pnk-display/1)
│       ├── seeds/
│       │   └── index.toml       # Per-GPU/driver pipeline prewarm seed manifest (pnk-seeds/1)
│       └── shaders/             # Layered base + per-build shader index TSVs (hashes/names only)
├── trust/
│   ├── trusted.toml             # Public Ed25519 key registry (no private keys)
│   └── revoked.toml             # Revoked key registry
├── schemas/
│   └── feed.v1.schema.json      # JSON Schema for dist/feed.v1.json
├── scripts/
│   ├── validate_kits.py         # CI gate validator (zero game data, schemas, telemetry, optional mistel-cli)
│   └── build_feed.py            # Deterministic feed.v1.json + per-kit JSON metadata generator
└── tests/
    └── test_kits_repo.py        # Automated unittest suite
```

## 3-Tier Trust & Official Graduation

Peanuts Native enforces **one canonical official kit per game** using a 3-tier trust model:

| Tier | Source | Capabilities | Device Experience |
|---|---|---|---|
| **Tier 1: Official** | Merged into `peanuts-kits` and signed offline with the official Ed25519 release key | All declared capabilities (`auto_allowed`) | Distributed via `feed.v1.json` with silent granular `meta` and `play` updates |
| **Tier 2: Trusted Creator** | Signed by a Mistel creator Ed25519 key listed in the player's `trusted.toml` | `runtime_tuning`, `typed_patches`, `content_recipes`, `native_screen_fill`, `anchors` (`auto_allowed`); `raw_code_cuts` and declarative `custom_readers` require notice | Shows verified creator handle and `compat.toml` report before install |
| **Tier 3: Local / Unsigned** | Directly imported `.pnk` on a "Not Supported Yet" game card | Data, shaders, seeds, `content_recipes`, `native_screen_fill` (`auto_allowed`); `runtime_tuning`, `typed_patches`, `anchors` (`notice_required`); `raw_code_cuts` (`opt_in_off_by_default`) | Live-reloads into the app without restarting; can be pinned for local authoring |

**One-Tap Official Graduation:** When a local/community kit is reviewed, merged into `peanuts-kits`, and signed as Tier 1, Peanuts Native detects the official entry in `feed.v1.json` and offers a one-tap **Switch to Official Build Kit** upgrade that replaces the local copy while keeping player saves, touch layouts, and mods intact.

## CI Gates

Every pull request runs `scripts/validate_kits.py`, the `unittest` suite, and `scripts/build_feed.py`:

1. **Zero Game Data:** Rejects forbidden filenames (`prod.keys`, `title.keys`, `main`, `rtld`, `sdk`, `dmsh_vk.lib`, `vk_prewarm.bin`), forbidden extensions (`.nsp`, `.xci`, `.nup`, `.nca`, `.nro`, `.nso`, `.spv`, `.romfs`), and files larger than 10 MiB.
2. **Schema Conformance:** Validates `kit.toml` (`pnk/1`), `[abi].engine_baseline`, `compat.toml` (`pnk-compat/1`), `profile/runtime.toml` (`pnk-runtime/1`), `profile/patches.toml` (`patch-ops/1`, requiring hex `expect` bytes on every typed op and raw cut), `display/screen.toml` (`pnk-display/1`), `seeds/index.toml` (`pnk-seeds/1`), and canonical `[modules]` SHA-256 digests.
3. **Thermal, Power, and RAM Telemetry:** Reports marked `confidence = "device-verified"` (Tier-1 / Canary ready) must include bounded measurements for `temp_c_avg`, `temp_c_peak`, `power_w_avg`, `cpu_frame_ms`, `gpu_frame_ms`, `ram_peak_mb`, and `ram_drift_mb_per_min`.
4. **Mistel Cross-Check (optional `--mistel-cli`):** Runs `mistel-cli export peanuts <kit_dir> --dry-run --json` so Mistel's Rust validator verifies the exact same layout and capability gates.

## Authoring with Mistel

Mistel exports directly into `kits/<TITLE_ID>/` (or builds a local `.pnk` for device testing via `mistel-cli`):

```sh
mistel-cli export peanuts kits/0100000000ABC000 -o dist/0100000000ABC000.pnk --dry-run --json
```

## Local Validation & Feed Build

```sh
python scripts/validate_kits.py
python -m unittest discover -s tests -v
python scripts/build_feed.py --out dist/feed.v1.json
```

## License

Copyright (C) 2026 davdxpx. Licensed under `GPL-3.0-only` (see [LICENSE](LICENSE) and [NOTICE](NOTICE)).
