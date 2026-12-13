#!/usr/bin/env python3
"""Deterministic feed.v1.json and per-kit metadata generator for peanuts-kits."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tomllib
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from validate_kits import (  # noqa: E402
    compute_module_manifest,
    load_toml_file,
    sha256_bytes,
    validate_repo,
)


def compute_kit_tree_sha256(kit_dir: Path) -> str:
    """Compute a deterministic SHA-256 over all files inside a kit directory."""
    lines: list[str] = []
    for path in sorted(p for p in kit_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(kit_dir).as_posix()
        digest = sha256_bytes(path.read_bytes())
        lines.append(f"{digest}  {rel}\n")
    return sha256_bytes("".join(lines).encode("utf-8"))


def find_dist_archive(
    dist_dir: Path | None, title_id: str, version: str
) -> tuple[Path | None, str, int | None]:
    if dist_dir is None or not dist_dir.is_dir():
        return None, "", None
    candidates = [
        dist_dir / f"{title_id}-{version}.pnk",
        dist_dir / f"{title_id}.pnk",
        dist_dir / f"kit-{title_id}-{version}.pnk",
    ]
    for candidate in candidates:
        if candidate.is_file():
            raw = candidate.read_bytes()
            return candidate, sha256_bytes(raw), len(raw)
    return None, "", None


def load_trust_summary(trust_dir: Path | None) -> dict[str, Any]:
    official_key_ids: list[str] = []
    trusted_count = 0
    revoked_count = 0

    if trust_dir is not None and trust_dir.is_dir():
        trusted_path = trust_dir / "trusted.toml"
        if trusted_path.is_file():
            data, err = load_toml_file(trusted_path)
            if not err and data is not None:
                keys = data.get("keys", [])
                if isinstance(keys, list):
                    trusted_count = len(keys)
                    for key in keys:
                        if isinstance(key, dict) and key.get("role") == "official":
                            kid = key.get("id")
                            if isinstance(kid, str):
                                official_key_ids.append(kid)

        revoked_path = trust_dir / "revoked.toml"
        if revoked_path.is_file():
            data, err = load_toml_file(revoked_path)
            if not err and data is not None:
                revoked = data.get("revoked", [])
                if isinstance(revoked, list):
                    revoked_count = len(revoked)

    return {
        "trustedKeysCount": trusted_count,
        "revokedKeysCount": revoked_count,
        "officialKeyIds": sorted(official_key_ids),
    }


def build_kit_entry(
    kit_dir: Path,
    base_url: str,
    dist_dir: Path | None = None,
) -> dict[str, Any]:
    kit_data = tomllib.loads((kit_dir / "kit.toml").read_text(encoding="utf-8"))
    compat_data = tomllib.loads((kit_dir / "compat.toml").read_text(encoding="utf-8"))

    identity = kit_data.get("identity") if isinstance(kit_data.get("identity"), dict) else {}
    title_id = str(identity.get("title_id", kit_data["title_id"]))
    kit_id = str(identity.get("id", kit_data["id"]))
    version = str(kit_data["version"])
    abi = kit_data["abi"]

    archive_path, archive_sha, archive_bytes = find_dist_archive(dist_dir, title_id, version)
    if archive_path is not None:
        artifact_name = archive_path.name
        bundle_sha256 = archive_sha
        signed = True
    else:
        artifact_name = f"{title_id}-{version}.pnk"
        bundle_sha256 = compute_kit_tree_sha256(kit_dir)
        signed = False

    builds_list = []
    for bver in sorted(kit_data.get("builds", {}).keys()):
        binfo = kit_data["builds"][bver]
        builds_list.append(
            {
                "version": bver,
                "main": binfo["main"],
                "sdk": binfo.get("sdk"),
                "status": binfo["status"],
                "shaders": binfo.get("shaders"),
                "seeds": binfo.get("seeds"),
            }
        )

    computed_modules = compute_module_manifest(kit_dir)
    impact_summary: dict[str, Any] = {}
    for mod_name in sorted(computed_modules.keys()):
        mod = computed_modules[mod_name]
        item: dict[str, Any] = {
            "sha256": mod["sha256"],
            "impact": mod["impact"],
            "fileCount": mod["fileCount"],
        }
        if "code_sha256" in mod:
            item["codeSha256"] = mod["code_sha256"]
        impact_summary[mod_name] = item

    overall = compat_data.get("overall", {})
    reports = compat_data.get("device_reports", [])
    primary = reports[0] if isinstance(reports, list) and reports else {}

    telemetry = {
        "status": overall.get("status", "unknown"),
        "confidence": overall.get("confidence", "experimental"),
        "recommendedVersion": overall.get("recommended_version"),
        "testedVersions": list(overall.get("tested_versions", [])),
        "reportCount": len(reports) if isinstance(reports, list) else 0,
        "device": primary.get("device"),
        "driver": primary.get("driver"),
        "fpsAvg": primary.get("fps_avg"),
        "tempCAvg": primary.get("temp_c_avg"),
        "tempCPeak": primary.get("temp_c_peak"),
        "powerWAvg": primary.get("power_w_avg"),
        "cpuFrameMs": primary.get("cpu_frame_ms"),
        "gpuFrameMs": primary.get("gpu_frame_ms"),
        "ramPeakMb": primary.get("ram_peak_mb"),
        "ramDriftMbPerMin": primary.get("ram_drift_mb_per_min"),
    }

    clean_base = base_url.rstrip("/")
    meta_filename = f"kit-{title_id}-{version}.json"
    return {
        "id": kit_id,
        "titleId": title_id,
        "name": kit_data["name"],
        "latestVersion": version,
        "released": kit_data.get("released"),
        "trustTier": "official",
        "signed": signed,
        "downloadUrl": f"{clean_base}/{artifact_name}",
        "metadataUrl": f"{clean_base}/{meta_filename}",
        "sha256": bundle_sha256,
        "archiveBytes": archive_bytes,
        "engineBaseline": abi["engine_baseline"],
        "coreApi": abi["core_api"],
        "minApp": abi["min_app"],
        "summary": kit_data.get("summary"),
        "authors": list(kit_data.get("authors", [])),
        "license": kit_data.get("license"),
        "capabilities": dict(kit_data.get("capabilities", {})),
        "builds": builds_list,
        "impactSummary": impact_summary,
        "telemetry": telemetry,
    }


def build_feed(
    kits_dir: Path,
    out_path: Path,
    trust_dir: Path | None = None,
    dist_dir: Path | None = None,
    base_url: str = "https://github.com/peanuts-native/peanuts-kits/releases/latest/download",
    repo: str = "peanuts-native/peanuts-kits",
    timestamp: str | None = None,
) -> dict[str, Any]:
    validation = validate_repo(kits_dir=kits_dir, trust_dir=trust_dir)
    if not validation["ok"]:
        raise ValueError(
            "Repository validation failed:\n" + json.dumps(validation, indent=2)
        )

    entries = [
        build_kit_entry(kit_dir, base_url=base_url, dist_dir=dist_dir)
        for kit_dir in sorted(p for p in kits_dir.iterdir() if p.is_dir())
    ]

    if timestamp is None:
        dates = [e["released"] for e in entries if isinstance(e.get("released"), str) and e["released"]]
        latest_date = max(dates) if dates else "2026-12-13"
        generated_at = f"{latest_date}T00:00:00Z"
    else:
        generated_at = timestamp

    feed = {
        "format": "peanuts-kits-feed/1",
        "generatedAt": generated_at,
        "repo": repo,
        "trustPolicy": load_trust_summary(trust_dir),
        "kits": entries,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(feed, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    for entry in entries:
        per_kit_name = f"kit-{entry['titleId']}-{entry['latestVersion']}.json"
        per_kit_path = out_path.parent / per_kit_name
        per_kit_payload = {
            "format": "peanuts-kit-meta/1",
            "generatedAt": generated_at,
            "kit": entry,
        }
        per_kit_path.write_text(
            json.dumps(per_kit_payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    return feed


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Build deterministic feed.v1.json and per-kit metadata."
    )
    parser.add_argument(
        "--kits-dir",
        type=Path,
        default=repo_root / "kits",
        help="Path to kits/ directory (default: <repo>/kits)",
    )
    parser.add_argument(
        "--trust-dir",
        type=Path,
        default=repo_root / "trust",
        help="Path to trust/ directory (default: <repo>/trust)",
    )
    parser.add_argument(
        "--dist",
        type=Path,
        default=None,
        help="Optional directory of built .pnk archives to hash",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=repo_root / "dist" / "feed.v1.json",
        help="Output path for feed.v1.json (default: dist/feed.v1.json)",
    )
    parser.add_argument(
        "--base-url",
        default="https://github.com/peanuts-native/peanuts-kits/releases/latest/download",
        help="Base download URL prefix for .pnk and per-kit metadata files",
    )
    parser.add_argument(
        "--timestamp",
        default=None,
        help="Optional explicit ISO-8601 generatedAt timestamp",
    )
    args = parser.parse_args(argv)

    feed = build_feed(
        kits_dir=args.kits_dir,
        out_path=args.out,
        trust_dir=args.trust_dir,
        dist_dir=args.dist,
        base_url=args.base_url,
        timestamp=args.timestamp,
    )
    print(f"Wrote {args.out} ({len(feed['kits'])} kit(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
