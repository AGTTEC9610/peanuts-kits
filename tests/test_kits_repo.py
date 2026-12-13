"""Automated tests for peanuts-kits validation and feed generation."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATE_SCRIPT = REPO_ROOT / "scripts" / "validate_kits.py"
BUILD_FEED_SCRIPT = REPO_ROOT / "scripts" / "build_feed.py"
SCHEMA_PATH = REPO_ROOT / "schemas" / "feed.v1.schema.json"
EXAMPLE_KIT = REPO_ROOT / "kits" / "0100000000ABC000"
_DEFAULT_CLI = (
    REPO_ROOT.parent
    / "mistel-ag-studio"
    / "app"
    / "target"
    / "release"
    / ("mistel-cli.exe" if os.name == "nt" else "mistel-cli")
)
MISTEL_CLI = Path(os.environ.get("MISTEL_CLI", str(_DEFAULT_CLI)))


def run_python(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


class TestKitsRepo(unittest.TestCase):
    def test_repo_files_have_no_cr_bytes(self) -> None:
        for path in REPO_ROOT.rglob("*"):
            if not path.is_file():
                continue
            rel_parts = path.relative_to(REPO_ROOT).parts
            if any(part in {".git", "dist", "__pycache__"} for part in rel_parts) or path.suffix == ".pyc":
                continue
            raw = path.read_bytes()
            self.assertNotIn(
                b"\r",
                raw,
                f"CR byte found in {path.relative_to(REPO_ROOT).as_posix()}",
            )

    def test_valid_example_kit_passes_validator(self) -> None:
        proc = run_python(VALIDATE_SCRIPT, "--json")
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
        report = json.loads(proc.stdout)
        self.assertTrue(report["ok"])
        self.assertEqual(len(report["kits"]), 1)
        self.assertEqual(report["kits"][0]["titleId"], "0100000000ABC000")
        self.assertTrue(report["kits"][0]["ok"])

    def test_build_feed_generates_deterministic_feed_and_per_kit_meta(self) -> None:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        required_top = set(schema["required"])
        required_kit = set(schema["$defs"]["kitEntry"]["required"])

        with tempfile.TemporaryDirectory(prefix="pnk-feed-test-") as tmp:
            tmp_path = Path(tmp)
            out1 = tmp_path / "run1" / "feed.v1.json"
            out2 = tmp_path / "run2" / "feed.v1.json"

            p1 = run_python(BUILD_FEED_SCRIPT, "--out", str(out1))
            self.assertEqual(p1.returncode, 0, p1.stderr or p1.stdout)
            p2 = run_python(BUILD_FEED_SCRIPT, "--out", str(out2))
            self.assertEqual(p2.returncode, 0, p2.stderr or p2.stdout)

            raw1 = out1.read_bytes()
            raw2 = out2.read_bytes()
            self.assertEqual(raw1, raw2, "feed.v1.json output must be deterministic")

            feed = json.loads(raw1.decode("utf-8"))
            self.assertTrue(required_top.issubset(feed.keys()))
            self.assertEqual(feed["format"], "peanuts-kits-feed/1")
            self.assertEqual(len(feed["kits"]), 1)

            kit_entry = feed["kits"][0]
            self.assertTrue(required_kit.issubset(kit_entry.keys()))
            self.assertEqual(kit_entry["titleId"], "0100000000ABC000")
            self.assertEqual(kit_entry["trustTier"], "official")
            self.assertEqual(kit_entry["engineBaseline"], 14)
            self.assertIn("profile", kit_entry["impactSummary"])
            self.assertEqual(kit_entry["impactSummary"]["profile"]["impact"], "code")
            self.assertEqual(kit_entry["telemetry"]["tempCAvg"], 44.8)

            per_kit = out1.parent / "kit-0100000000ABC000-1.0.2.json"
            self.assertTrue(per_kit.is_file())
            per_kit_data = json.loads(per_kit.read_text(encoding="utf-8"))
            self.assertEqual(per_kit_data["format"], "peanuts-kit-meta/1")
            self.assertEqual(per_kit_data["kit"]["titleId"], "0100000000ABC000")

    def test_build_feed_hashes_dist_pnk_archive_when_present(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pnk-dist-test-") as tmp:
            tmp_path = Path(tmp)
            dist_dir = tmp_path / "archives"
            dist_dir.mkdir()
            pnk_file = dist_dir / "0100000000ABC000-1.0.2.pnk"
            pnk_file.write_bytes(b"PK\x03\x04synthetic-pnk-archive")

            out_feed = tmp_path / "out" / "feed.v1.json"
            proc = run_python(
                BUILD_FEED_SCRIPT,
                "--dist",
                str(dist_dir),
                "--out",
                str(out_feed),
            )
            self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
            feed = json.loads(out_feed.read_text(encoding="utf-8"))
            kit = feed["kits"][0]
            self.assertTrue(kit["signed"])
            self.assertEqual(kit["archiveBytes"], len(b"PK\x03\x04synthetic-pnk-archive"))

    def _copy_example_kits(self, tmp: Path) -> Path:
        kits_dir = tmp / "kits"
        shutil.copytree(EXAMPLE_KIT, kits_dir / "0100000000ABC000")
        return kits_dir

    def test_forbidden_files_fail_loudly(self) -> None:
        for bad_name in ("prod.keys", "main", "game.nsp", "shader.spv"):
            with self.subTest(bad_name=bad_name):
                with tempfile.TemporaryDirectory(prefix="pnk-badfile-") as tmp:
                    kits_dir = self._copy_example_kits(Path(tmp))
                    (kits_dir / "0100000000ABC000" / bad_name).write_bytes(b"bad")
                    proc = run_python(
                        VALIDATE_SCRIPT, "--kits-dir", str(kits_dir), "--trust-dir", str(REPO_ROOT / "trust")
                    )
                    self.assertNotEqual(proc.returncode, 0)
                    combined = proc.stdout + proc.stderr
                    self.assertIn(bad_name, combined)

    def test_oversized_file_fails_loudly(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pnk-bigfile-") as tmp:
            kits_dir = self._copy_example_kits(Path(tmp))
            big_path = kits_dir / "0100000000ABC000" / "seeds" / "too_big.seed"
            big_path.write_bytes(b"A" * (10 * 1024 * 1024 + 1))
            proc = run_python(
                VALIDATE_SCRIPT, "--kits-dir", str(kits_dir), "--trust-dir", str(REPO_ROOT / "trust")
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("10 MiB", proc.stdout + proc.stderr)

    def test_missing_expect_in_patches_fails_loudly(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pnk-patches-") as tmp:
            kits_dir = self._copy_example_kits(Path(tmp))
            patches = kits_dir / "0100000000ABC000" / "profile" / "patches.toml"
            patches.write_text(
                'format = "patch-ops/1"\n\n[[op]]\nid = "bad"\nop = "nop"\nsite = 0x100\n',
                encoding="utf-8",
                newline="\n",
            )
            proc = run_python(
                VALIDATE_SCRIPT, "--kits-dir", str(kits_dir), "--trust-dir", str(REPO_ROOT / "trust")
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("expect", proc.stdout + proc.stderr)

    def test_undeclared_raw_cut_fails_loudly(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pnk-rawcut-") as tmp:
            kits_dir = self._copy_example_kits(Path(tmp))
            patches = kits_dir / "0100000000ABC000" / "profile" / "patches.toml"
            patches.write_text(
                'format = "patch-ops/1"\n\n[[raw_cut]]\nsite = 0x100\nexpect = "1F 20 03 D5"\nreason = "test"\n',
                encoding="utf-8",
                newline="\n",
            )
            proc = run_python(
                VALIDATE_SCRIPT, "--kits-dir", str(kits_dir), "--trust-dir", str(REPO_ROOT / "trust")
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("raw_code_cuts", proc.stdout + proc.stderr)

    def test_mismatched_title_id_fails_loudly(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pnk-tid-") as tmp:
            kits_dir = self._copy_example_kits(Path(tmp))
            kit_dir = kits_dir / "0100000000ABC000"
            kit_toml = kit_dir / "kit.toml"
            kit_toml.write_text(
                kit_toml.read_text(encoding="utf-8").replace(
                    'title_id = "0100000000ABC000"',
                    'title_id = "0100000000DEF000"',
                ),
                encoding="utf-8",
                newline="\n",
            )
            proc = run_python(
                VALIDATE_SCRIPT, "--kits-dir", str(kits_dir), "--trust-dir", str(REPO_ROOT / "trust")
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("does not match directory", proc.stdout + proc.stderr)

    def test_invalid_telemetry_fails_loudly(self) -> None:
        with tempfile.TemporaryDirectory(prefix="pnk-telem-") as tmp:
            kits_dir = self._copy_example_kits(Path(tmp))
            compat = kits_dir / "0100000000ABC000" / "compat.toml"
            compat.write_text(
                compat.read_text(encoding="utf-8").replace("temp_c_peak = 46.2", "temp_c_peak = 199.0"),
                encoding="utf-8",
                newline="\n",
            )
            proc = run_python(
                VALIDATE_SCRIPT, "--kits-dir", str(kits_dir), "--trust-dir", str(REPO_ROOT / "trust")
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("temp_c_peak", proc.stdout + proc.stderr)

    @unittest.skipUnless(MISTEL_CLI.is_file(), "mistel-cli binary not present")
    def test_mistel_cli_dry_run_cross_check(self) -> None:
        proc = run_python(
            VALIDATE_SCRIPT, "--mistel-cli", str(MISTEL_CLI), "--json"
        )
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
        report = json.loads(proc.stdout)
        self.assertTrue(report["ok"])
        self.assertTrue(report["kits"][0]["mistelChecked"])


if __name__ == "__main__":
    unittest.main()
