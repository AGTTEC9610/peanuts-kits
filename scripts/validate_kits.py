#!/usr/bin/env python3
"""CI gate validator for peanuts-kits build-kit directories and trust metadata."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from typing import Any

TITLE_ID_RE = re.compile(r"^[0-9A-F]{16}$")
KIT_ID_RE = re.compile(r"^[a-z0-9_-]+/([0-9a-f]{16})$")
HEX_CHARS_RE = re.compile(r"^[0-9A-Fa-f]+$")
BUILD_HEX_RE = re.compile(r"^[0-9A-Fa-f]{16,64}$")
SHA256_HEX_RE = re.compile(r"^[0-9a-f]{64}$")

MAX_FILE_BYTES = 10 * 1024 * 1024  # 10 MiB

FORBIDDEN_FILENAMES = {
    "prod.keys",
    "title.keys",
    "main",
    "main.npdm",
    "rtld",
    "sdk",
    "dmsh_vk.lib",
    "vk_prewarm.bin",
    *(f"subsdk{i}" for i in range(10)),
}

FORBIDDEN_EXTENSIONS = {
    ".nsp",
    ".xci",
    ".nup",
    ".nca",
    ".nro",
    ".nso",
    ".spv",
    ".romfs",
}

VALID_PATCH_OPS = {
    "nop",
    "ret_const",
    "mov_imm",
    "fmov_const",
    "branch_skip",
    "fps_interval",
    "fps_step",
    "aspect_float",
    "drs_bound",
    "obs_anchor",
    "engine_rule",
}

VALID_COMPAT_STATUS = {
    "perfect",
    "playable",
    "ingame",
    "menus",
    "boots",
    "broken",
}

VALID_CONFIDENCE = {
    "device-verified",
    "community-tested",
    "experimental",
}

VALID_BUILD_STATUS = {
    "verified",
    "supported",
    "experimental",
    "untested",
}

TIER1_TELEMETRY_FIELDS = (
    "temp_c_avg",
    "temp_c_peak",
    "power_w_avg",
    "cpu_frame_ms",
    "gpu_frame_ms",
    "ram_peak_mb",
    "ram_drift_mb_per_min",
)

MODULE_IMPACT_DEFAULTS = {
    "compat": "meta",
    "profile": "play",
    "seeds": "play",
    "presets": "play",
    "ux": "play",
    "display": "content",
    "content": "content",
    "shaders": "shaders",
    "mods": "content",
    "readers": "code",
}

MODULE_DIRS = (
    "profile",
    "shaders",
    "seeds",
    "display",
    "presets",
    "ux",
    "content",
    "mods",
    "readers",
)

REPO_DOC_FILES = {"README.md"}


def is_real_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_real_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_files_digest(kit_dir: Path, rel_paths: list[str]) -> str:
    """Compute canonical sha256sum-style digest matching pnk-format / mistel-cli."""
    lines: list[str] = []
    for rel in sorted(rel_paths):
        file_hash = sha256_bytes((kit_dir / rel).read_bytes())
        lines.append(f"{file_hash}  {rel}\n")
    return sha256_bytes("".join(lines).encode("utf-8"))


def compute_module_manifest(kit_dir: Path) -> dict[str, dict[str, Any]]:
    """Compute canonical module digests and impact classes for a kit directory."""
    modules: dict[str, dict[str, Any]] = {}

    compat_path = kit_dir / "compat.toml"
    if compat_path.is_file():
        modules["compat"] = {
            "sha256": canonical_files_digest(kit_dir, ["compat.toml"]),
            "impact": "meta",
            "fileCount": 1,
        }

    for mod_name in MODULE_DIRS:
        mod_dir = kit_dir / mod_name
        if not mod_dir.is_dir():
            continue
        rel_files = sorted(
            p.relative_to(kit_dir).as_posix()
            for p in mod_dir.rglob("*")
            if p.is_file()
        )
        if not rel_files:
            continue

        impact = MODULE_IMPACT_DEFAULTS[mod_name]
        entry: dict[str, Any] = {
            "sha256": canonical_files_digest(kit_dir, rel_files),
            "impact": impact,
            "fileCount": len(rel_files),
        }

        if mod_name == "profile":
            patches_rel = "profile/patches.toml"
            if (kit_dir / patches_rel).is_file():
                entry["impact"] = "code"
                entry["code_sha256"] = canonical_files_digest(kit_dir, [patches_rel])

        modules[mod_name] = entry

    return modules


def load_toml_file(path: Path) -> tuple[dict[str, Any] | None, str | None]:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        return None, f"failed to read {path}: {exc}"

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return None, f"{path.name} is not valid UTF-8: {exc}"

    try:
        parsed = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        return None, f"invalid TOML in {path.name}: {exc}"

    return parsed, None


def first_non_comment_line(text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        return stripped
    return ""


def validate_hex_expect(value: Any) -> str | None:
    if not isinstance(value, str):
        return "expect must be a hex string"
    compact = re.sub(r"\s+", "", value)
    if not compact:
        return "expect must not be empty"
    if len(compact) % 2 != 0 or not HEX_CHARS_RE.match(compact):
        return f"expect {value!r} must contain an even number of hex digits"
    return None


def scan_zero_game_data(kit_dir: Path) -> list[str]:
    errors: list[str] = []
    for path in sorted(kit_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(kit_dir).as_posix()
        name_lower = path.name.lower()
        suffix_lower = path.suffix.lower()

        if name_lower in FORBIDDEN_FILENAMES:
            errors.append(f"forbidden game-data filename: {rel}")
        if suffix_lower in FORBIDDEN_EXTENSIONS:
            errors.append(f"forbidden game-data extension ({suffix_lower}): {rel}")

        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            errors.append(
                f"file exceeds 10 MiB limit ({size} bytes > {MAX_FILE_BYTES}): {rel}"
            )
    return errors


def check_bounds(
    errors: list[str],
    context: str,
    report: dict[str, Any],
    field: str,
    low: float,
    high: float,
    strict_low: bool = False,
) -> None:
    if field not in report:
        return
    val = report[field]
    if not is_real_number(val):
        errors.append(f"{context}.{field} must be numeric")
        return
    num = float(val)
    too_low = num <= low if strict_low else num < low
    if too_low or num > high:
        op = ">" if strict_low else ">="
        errors.append(
            f"{context}.{field}={num} out of bounds ({op} {low} and <= {high})"
        )


def run_mistel_dry_run(kit_dir: Path, mistel_cli: Path) -> tuple[bool, str]:
    with tempfile.TemporaryDirectory(prefix="pnk-mistel-") as tmp_root:
        tmp_path = Path(tmp_root)
        staged = tmp_path / kit_dir.name
        shutil.copytree(kit_dir, staged)
        for doc_name in REPO_DOC_FILES:
            doc_file = staged / doc_name
            if doc_file.is_file():
                doc_file.unlink()

        out_pnk = tmp_path / f"{kit_dir.name}.pnk"
        cmd = [
            str(mistel_cli),
            "export",
            "peanuts",
            str(staged),
            "-o",
            str(out_pnk),
            "--dry-run",
            "--json",
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            detail = proc.stderr.strip() or proc.stdout.strip() or f"exit {proc.returncode}"
            return False, f"mistel-cli export peanuts failed: {detail}"

        try:
            payload = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            return False, f"mistel-cli returned invalid JSON: {exc}"

        if not payload.get("ok") or not payload.get("verification", {}).get("ok"):
            ver_errors = payload.get("verification", {}).get("errors", [])
            return False, f"mistel-cli verification failed: {ver_errors}"

        return True, "ok"


def validate_kit(kit_dir: Path, mistel_cli: Path | None = None) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not TITLE_ID_RE.match(kit_dir.name):
        errors.append(
            f"kit directory name {kit_dir.name!r} must be 16 uppercase hex characters"
        )

    errors.extend(scan_zero_game_data(kit_dir))

    kit_toml_path = kit_dir / "kit.toml"
    compat_toml_path = kit_dir / "compat.toml"
    if not kit_toml_path.is_file():
        errors.append("missing required file: kit.toml")
    if not compat_toml_path.is_file():
        errors.append("missing required file: compat.toml")

    kit_data: dict[str, Any] = {}
    if kit_toml_path.is_file():
        raw_kit_text = kit_toml_path.read_text(encoding="utf-8", errors="replace")
        first_line = first_non_comment_line(raw_kit_text)
        if not first_line.startswith("format"):
            errors.append('kit.toml must start with format = "pnk/1"')
        parsed_kit, err = load_toml_file(kit_toml_path)
        if err:
            errors.append(err)
        elif parsed_kit is not None:
            kit_data = parsed_kit
            if kit_data.get("format") != "pnk/1":
                errors.append(
                    f"kit.toml format must be 'pnk/1', got {kit_data.get('format')!r}"
                )

            identity = kit_data.get("identity")
            if isinstance(identity, dict):
                title_id = identity.get("title_id", kit_data.get("title_id"))
                kit_id = identity.get("id", kit_data.get("id"))
            else:
                title_id = kit_data.get("title_id")
                kit_id = kit_data.get("id")

            if not isinstance(title_id, str) or not TITLE_ID_RE.match(title_id):
                errors.append(
                    f"kit.toml title_id {title_id!r} must be 16 uppercase hex characters"
                )
            elif title_id != kit_dir.name:
                errors.append(
                    f"kit.toml title_id {title_id!r} does not match directory {kit_dir.name!r}"
                )

            if not isinstance(kit_id, str) or not KIT_ID_RE.match(kit_id):
                errors.append(
                    f"kit.toml id {kit_id!r} must match '<namespace>/<16-lower-hex>'"
                )
            elif isinstance(title_id, str) and kit_id.split("/", 1)[1] != title_id.lower():
                errors.append(
                    f"kit.toml id {kit_id!r} suffix does not match title_id {title_id!r}"
                )

            for req_str in ("name", "version"):
                val = kit_data.get(req_str)
                if not isinstance(val, str) or not val.strip():
                    errors.append(f"kit.toml {req_str!r} must be a non-empty string")

            abi = kit_data.get("abi")
            if not isinstance(abi, dict):
                errors.append("kit.toml missing required [abi] table")
            else:
                if not is_real_int(abi.get("engine_baseline")) or abi["engine_baseline"] < 1:
                    errors.append("kit.toml [abi].engine_baseline must be an integer >= 1")
                if not is_real_int(abi.get("core_api")) or abi["core_api"] < 1:
                    errors.append("kit.toml [abi].core_api must be an integer >= 1")
                min_app = abi.get("min_app")
                if not isinstance(min_app, str) or not min_app.strip():
                    errors.append("kit.toml [abi].min_app must be a non-empty string")

            builds = kit_data.get("builds")
            if not isinstance(builds, dict) or not builds:
                errors.append("kit.toml must define at least one [builds.<ver>] entry")
            else:
                for bver, bval in builds.items():
                    if not isinstance(bval, dict):
                        errors.append(f"kit.toml [builds.{bver!r}] must be a table")
                        continue
                    main_id = bval.get("main")
                    if not isinstance(main_id, str) or not BUILD_HEX_RE.match(main_id):
                        errors.append(
                            f"kit.toml [builds.{bver!r}].main must be a 16-64 char hex build ID"
                        )
                    bstatus = bval.get("status")
                    if bstatus not in VALID_BUILD_STATUS:
                        errors.append(
                            f"kit.toml [builds.{bver!r}].status {bstatus!r} must be one of {sorted(VALID_BUILD_STATUS)}"
                        )

            caps = kit_data.get("capabilities")
            if caps is not None:
                if not isinstance(caps, dict):
                    errors.append("kit.toml [capabilities] must be a table")
                else:
                    for ck, cv in caps.items():
                        if not isinstance(cv, bool):
                            errors.append(f"kit.toml [capabilities].{ck} must be boolean")

            computed_modules = compute_module_manifest(kit_dir)
            declared_modules = kit_data.get("modules")
            if declared_modules is not None:
                if not isinstance(declared_modules, dict):
                    errors.append("kit.toml [modules] must be a table")
                else:
                    for mod_name, mod_meta in declared_modules.items():
                        if not isinstance(mod_meta, dict):
                            errors.append(f"kit.toml [modules].{mod_name} must be a table")
                            continue
                        decl_sha = mod_meta.get("sha256")
                        if not isinstance(decl_sha, str) or not SHA256_HEX_RE.match(decl_sha):
                            errors.append(
                                f"kit.toml [modules].{mod_name}.sha256 must be 64-char lowercase hex"
                            )
                            continue
                        if mod_name not in computed_modules:
                            errors.append(
                                f"kit.toml [modules].{mod_name} declared, but module files are missing"
                            )
                        elif computed_modules[mod_name]["sha256"] != decl_sha:
                            errors.append(
                                f"kit.toml [modules].{mod_name}.sha256 mismatch: declared {decl_sha}, computed {computed_modules[mod_name]['sha256']}"
                            )
                        decl_code = mod_meta.get("code_sha256")
                        if decl_code is not None:
                            comp_code = computed_modules.get(mod_name, {}).get("code_sha256")
                            if comp_code and decl_code != comp_code:
                                errors.append(
                                    f"kit.toml [modules].{mod_name}.code_sha256 mismatch: declared {decl_code}, computed {comp_code}"
                                )

    # Validate compat.toml
    if compat_toml_path.is_file():
        compat_data, err = load_toml_file(compat_toml_path)
        if err:
            errors.append(err)
        elif compat_data is not None:
            if compat_data.get("format") != "pnk-compat/1":
                errors.append(
                    f"compat.toml format must be 'pnk-compat/1', got {compat_data.get('format')!r}"
                )
            overall = compat_data.get("overall")
            confidence = None
            if not isinstance(overall, dict):
                errors.append("compat.toml missing required [overall] table")
            else:
                if overall.get("status") not in VALID_COMPAT_STATUS:
                    errors.append(
                        f"compat.toml [overall].status {overall.get('status')!r} must be one of {sorted(VALID_COMPAT_STATUS)}"
                    )
                confidence = overall.get("confidence")
                if confidence not in VALID_CONFIDENCE:
                    errors.append(
                        f"compat.toml [overall].confidence {confidence!r} must be one of {sorted(VALID_CONFIDENCE)}"
                    )

            reports = compat_data.get("device_reports", [])
            if not isinstance(reports, list):
                errors.append("compat.toml device_reports must be an array of tables")
                reports = []

            has_complete_telemetry = False
            for idx, rep in enumerate(reports):
                ctx = f"compat.toml device_reports[{idx}]"
                if not isinstance(rep, dict):
                    errors.append(f"{ctx} must be a table")
                    continue
                check_bounds(errors, ctx, rep, "fps_avg", 0.0, 240.0, strict_low=True)
                check_bounds(errors, ctx, rep, "temp_c_avg", 10.0, 95.0)
                check_bounds(errors, ctx, rep, "temp_c_peak", 10.0, 105.0)
                if (
                    is_real_number(rep.get("temp_c_avg"))
                    and is_real_number(rep.get("temp_c_peak"))
                    and float(rep["temp_c_peak"]) < float(rep["temp_c_avg"])
                ):
                    errors.append(f"{ctx}.temp_c_peak must be >= temp_c_avg")
                check_bounds(errors, ctx, rep, "power_w_avg", 0.1, 30.0)
                check_bounds(errors, ctx, rep, "cpu_frame_ms", 0.0, 200.0, strict_low=True)
                check_bounds(errors, ctx, rep, "gpu_frame_ms", 0.0, 200.0, strict_low=True)
                check_bounds(errors, ctx, rep, "ram_peak_mb", 32.0, 32768.0)
                check_bounds(errors, ctx, rep, "ram_drift_mb_per_min", -100.0, 500.0)

                if all(is_real_number(rep.get(field)) for field in TIER1_TELEMETRY_FIELDS):
                    has_complete_telemetry = True

            if confidence == "device-verified" and not has_complete_telemetry:
                errors.append(
                    "compat.toml confidence='device-verified' requires at least one [[device_reports]] entry with complete telemetry: "
                    + ", ".join(TIER1_TELEMETRY_FIELDS)
                )

    # Validate profile/runtime.toml
    runtime_path = kit_dir / "profile" / "runtime.toml"
    if runtime_path.is_file():
        rt_data, err = load_toml_file(runtime_path)
        if err:
            errors.append(err)
        elif rt_data is not None:
            if rt_data.get("format") != "pnk-runtime/1":
                errors.append(
                    f"profile/runtime.toml format must be 'pnk-runtime/1', got {rt_data.get('format')!r}"
                )
            engine = rt_data.get("engine")
            if not isinstance(engine, dict):
                errors.append("profile/runtime.toml missing required [engine] table")
            else:
                for key in ("family", "preset"):
                    val = engine.get(key)
                    if not isinstance(val, str) or not val.strip():
                        errors.append(
                            f"profile/runtime.toml [engine].{key} must be a non-empty string"
                        )
            legacy_env = rt_data.get("legacy_env")
            if isinstance(legacy_env, dict) and legacy_env:
                ledger = rt_data.get("legacy_env_ledger")
                if not isinstance(ledger, dict) or set(legacy_env) - set(ledger):
                    errors.append(
                        "profile/runtime.toml [legacy_env] entries require matching retirement entries in [legacy_env_ledger]"
                    )
    else:
        warnings.append("profile/runtime.toml is absent (recommended)")

    # Validate profile/patches.toml
    patches_path = kit_dir / "profile" / "patches.toml"
    if patches_path.is_file():
        p_data, err = load_toml_file(patches_path)
        if err:
            errors.append(err)
        elif p_data is not None:
            if p_data.get("format") != "patch-ops/1":
                errors.append(
                    f"profile/patches.toml format must be 'patch-ops/1', got {p_data.get('format')!r}"
                )
            caps = kit_data.get("capabilities", {}) if isinstance(kit_data.get("capabilities"), dict) else {}
            ops = p_data.get("op", [])
            if not isinstance(ops, list):
                errors.append("profile/patches.toml [[op]] must be an array of tables")
                ops = []
            if ops and caps.get("typed_patches") is False:
                errors.append(
                    "profile/patches.toml contains [[op]] while kit.toml capabilities.typed_patches = false"
                )
            for idx, entry in enumerate(ops):
                ctx = f"profile/patches.toml op[{idx}]"
                if not isinstance(entry, dict):
                    errors.append(f"{ctx} must be a table")
                    continue
                op_kind = entry.get("op")
                if op_kind not in VALID_PATCH_OPS:
                    errors.append(
                        f"{ctx}.op {op_kind!r} not in allowed patch-ops/1 vocabulary"
                    )
                hex_err = validate_hex_expect(entry.get("expect"))
                if hex_err:
                    errors.append(f"{ctx}: {hex_err}")

            raw_cuts = p_data.get("raw_cut", [])
            if not isinstance(raw_cuts, list):
                errors.append("profile/patches.toml [[raw_cut]] must be an array of tables")
                raw_cuts = []
            if raw_cuts and caps.get("raw_code_cuts") is not True:
                errors.append(
                    "profile/patches.toml contains [[raw_cut]] without capabilities.raw_code_cuts = true in kit.toml"
                )
            for idx, entry in enumerate(raw_cuts):
                ctx = f"profile/patches.toml raw_cut[{idx}]"
                if not isinstance(entry, dict):
                    errors.append(f"{ctx} must be a table")
                    continue
                hex_err = validate_hex_expect(entry.get("expect"))
                if hex_err:
                    errors.append(f"{ctx}: {hex_err}")
                reason = entry.get("reason")
                if not isinstance(reason, str) or not reason.strip():
                    errors.append(f"{ctx}: reason is required for raw_cut")

    # Validate display/screen.toml
    screen_path = kit_dir / "display" / "screen.toml"
    if screen_path.is_file():
        s_data, err = load_toml_file(screen_path)
        if err:
            errors.append(err)
        elif s_data is not None and s_data.get("format") != "pnk-display/1":
            errors.append(
                f"display/screen.toml format must be 'pnk-display/1', got {s_data.get('format')!r}"
            )

    # Validate seeds/index.toml
    seeds_path = kit_dir / "seeds" / "index.toml"
    if seeds_path.is_file():
        sd_data, err = load_toml_file(seeds_path)
        if err:
            errors.append(err)
        elif sd_data is not None and sd_data.get("format") != "pnk-seeds/1":
            errors.append(
                f"seeds/index.toml format must be 'pnk-seeds/1', got {sd_data.get('format')!r}"
            )

    # Optional mistel-cli cross-check (only when local validation succeeded)
    mistel_ok: bool | None = None
    if mistel_cli is not None and not errors:
        ok, msg = run_mistel_dry_run(kit_dir, mistel_cli)
        mistel_ok = ok
        if not ok:
            errors.append(msg)

    return {
        "titleId": kit_dir.name,
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "mistelChecked": mistel_ok,
    }


def validate_trust_dir(trust_dir: Path) -> list[str]:
    errors: list[str] = []
    trusted_path = trust_dir / "trusted.toml"
    revoked_path = trust_dir / "revoked.toml"

    if trusted_path.is_file():
        data, err = load_toml_file(trusted_path)
        if err:
            errors.append(err)
        elif data is not None:
            if data.get("format") != "pnk-trust/1":
                errors.append(f"trust/trusted.toml format must be 'pnk-trust/1'")
            for idx, key in enumerate(data.get("keys", [])):
                if not isinstance(key, dict):
                    errors.append(f"trust/trusted.toml keys[{idx}] must be a table")
                    continue
                if "private_key" in key or "secret_key" in key:
                    errors.append(f"trust/trusted.toml keys[{idx}] must never contain private keys")
                pub = key.get("public_key_hex", "")
                if not isinstance(pub, str) or not SHA256_HEX_RE.match(pub.lower()):
                    errors.append(
                        f"trust/trusted.toml keys[{idx}].public_key_hex must be 64 hex chars"
                    )

    if revoked_path.is_file():
        data, err = load_toml_file(revoked_path)
        if err:
            errors.append(err)
        elif data is not None and data.get("format") != "pnk-revoked/1":
            errors.append("trust/revoked.toml format must be 'pnk-revoked/1'")

    return errors


def validate_repo(
    kits_dir: Path,
    trust_dir: Path | None = None,
    mistel_cli: Path | None = None,
) -> dict[str, Any]:
    results: list[dict[str, Any]] = []
    global_errors: list[str] = []

    if trust_dir is not None and trust_dir.exists():
        global_errors.extend(validate_trust_dir(trust_dir))

    if not kits_dir.is_dir():
        global_errors.append(f"kits directory not found: {kits_dir}")
    else:
        kit_dirs = sorted(p for p in kits_dir.iterdir() if p.is_dir())
        if not kit_dirs:
            global_errors.append(f"no kit directories found under {kits_dir}")
        for kit_dir in kit_dirs:
            results.append(validate_kit(kit_dir, mistel_cli=mistel_cli))

    ok = not global_errors and all(r["ok"] for r in results)
    return {
        "ok": ok,
        "globalErrors": global_errors,
        "kits": results,
    }


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Validate peanuts-kits repository.")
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
        "--mistel-cli",
        type=Path,
        default=None,
        help="Optional path to mistel-cli binary for export --dry-run cross-checking",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON validation report",
    )
    args = parser.parse_args(argv)

    if args.mistel_cli is not None and not args.mistel_cli.is_file():
        print(f"ERROR: --mistel-cli not found: {args.mistel_cli}", file=sys.stderr)
        return 2

    report = validate_repo(
        kits_dir=args.kits_dir,
        trust_dir=args.trust_dir,
        mistel_cli=args.mistel_cli,
    )

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        for err in report["globalErrors"]:
            print(f"ERROR: {err}", file=sys.stderr)
        for item in report["kits"]:
            status = "PASS" if item["ok"] else "FAIL"
            mistel_note = (
                " [mistel-cli ok]" if item["mistelChecked"] is True else ""
            )
            print(f"[{status}] {item['titleId']}{mistel_note}")
            for warn in item["warnings"]:
                print(f"  WARN: {warn}")
            for err in item["errors"]:
                print(f"  ERROR: {err}", file=sys.stderr)

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
