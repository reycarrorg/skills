import contextlib
import importlib.util
import io
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "recovery_audit", ROOT / "scripts" / "recovery_audit.py"
)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class RecoveryAuditTests(unittest.TestCase):
    def test_failed_traversal_never_certifies_an_incomplete_tree(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            root = base / "source"
            root.mkdir()
            (root / "normal.txt").write_text("ok", encoding="utf-8")
            output = base / "manifest.jsonl"
            AUDIT.write_manifest(root, output, AUDIT.DEFAULT_EXCLUDES)
            previous = output.read_bytes()
            hidden = root / "unreadable"
            hidden.mkdir()
            scandir = AUDIT.os.scandir

            def deny(path):
                if Path(path) == hidden:
                    raise PermissionError("do not disclose this path")
                return scandir(path)

            with mock.patch.object(AUDIT.os, "scandir", side_effect=deny):
                for command in (
                    ["scan-sensitive", str(root)],
                    ["hash-tree", str(root), "--output", str(output)],
                    ["verify-manifest", str(root), "--manifest", str(output)],
                ):
                    with self.subTest(command=command[0]):
                        result = io.StringIO()
                        with contextlib.redirect_stdout(result):
                            status = AUDIT.main(command)
                        self.assertEqual(status, 1)
                        self.assertFalse(json.loads(result.getvalue())["ok"])
                        self.assertNotIn("disclose", result.getvalue())
                        self.assertEqual(previous, output.read_bytes())
                self.assertEqual(AUDIT.sensitive_findings(root, ("unreadable",)), [])

    def test_manifest_never_replaces_a_symlink_target(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            other = base / "unrelated.txt"
            other.write_bytes(b"preserve")
            for target in (other, base / "missing"):
                link = base / ("link-" + target.name)
                try:
                    link.symlink_to(target)
                except (NotImplementedError, OSError):
                    self.skipTest("Creating symlinks unavailable")
                with self.assertRaisesRegex(AUDIT.AuditError, "symlink"):
                    AUDIT.write_manifest(source, link, AUDIT.DEFAULT_EXCLUDES)
                self.assertTrue(link.is_symlink())
            self.assertEqual(other.read_bytes(), b"preserve")
            self.assertFalse((base / "missing").exists())

    def test_manifest_round_trip_and_change_detection(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            (source / "nested").mkdir()
            (source / "alpha.txt").write_text("alpha\n", encoding="utf-8")
            (source / "nested" / "beta.bin").write_bytes(b"beta")
            manifest = base / "manifest.jsonl"

            result = AUDIT.write_manifest(
                source, manifest, AUDIT.DEFAULT_EXCLUDES
            )
            self.assertEqual(result["files_and_symlinks"], 2)
            verified = AUDIT.verify_manifest(source, manifest)
            self.assertTrue(verified["ok"])

            (source / "alpha.txt").write_text("changed\n", encoding="utf-8")
            changed = AUDIT.verify_manifest(source, manifest)
            self.assertFalse(changed["ok"])
            self.assertEqual(changed["mismatches"][0]["path"], "alpha.txt")

    def test_manifest_sizes_must_be_nonnegative_integers(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            (source / "one.bin").write_bytes(b"x")
            manifest = base / "manifest.jsonl"
            AUDIT.write_manifest(source, manifest, AUDIT.DEFAULT_EXCLUDES)
            with manifest.open(encoding="utf-8") as handle:
                header, row = handle
            record = json.loads(row)
            for size in (1.9, 1.0, "1", True, False, -1, None):
                with self.subTest(size=size):
                    record["size"] = size
                    manifest.write_text(
                        header + json.dumps(record) + "\n", encoding="utf-8"
                    )
                    report = AUDIT.verify_manifest(source, manifest)
                    self.assertFalse(report["ok"])
                    self.assertEqual(
                        report["mismatches"],
                        [{"path": "one.bin", "reason": "invalid-size"}],
                    )

    def test_unicode_line_separator_in_filename_round_trips(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            (source / "part\u2028two.txt").touch()
            manifest = base / "manifest.jsonl"
            AUDIT.write_manifest(source, manifest, AUDIT.DEFAULT_EXCLUDES)
            data = manifest.read_bytes().replace(b"\r\n", b"\n")
            for newline in (b"\n", b"\r\n"):
                with self.subTest(newline=newline):
                    manifest.write_bytes(data.replace(b"\n", newline))
                    self.assertTrue(AUDIT.verify_manifest(source, manifest)["ok"])

    def test_invalid_utf8_manifest_returns_private_json_error(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            manifest = base / "private-name.jsonl"
            manifest.write_bytes(b"private-data\xff")
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                status = AUDIT.main(
                    ["verify-manifest", str(source), "--manifest", str(manifest)]
                )
            self.assertEqual(status, 1)
            self.assertEqual(err.getvalue(), "")
            self.assertEqual(
                json.loads(out.getvalue()),
                {"ok": False, "error": "manifest is not valid UTF-8"},
            )

    def test_manifest_must_be_outside_source(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            source.mkdir()
            (source / "file.txt").write_text("safe", encoding="utf-8")
            with self.assertRaises(AUDIT.AuditError):
                AUDIT.write_manifest(
                    source, source / "manifest.jsonl", AUDIT.DEFAULT_EXCLUDES
                )

    def test_sensitive_path_blocks_manifest(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            (source / "auth.json").write_text("{}", encoding="utf-8")
            findings = AUDIT.sensitive_findings(
                source, AUDIT.DEFAULT_EXCLUDES
            )
            self.assertEqual(findings[0]["rule"], "sensitive-filename")
            with self.assertRaises(AUDIT.AuditError):
                AUDIT.write_manifest(
                    source, base / "manifest.jsonl", AUDIT.DEFAULT_EXCLUDES
                )

    def test_sensitive_content_is_reported_without_value(self):
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "source"
            source.mkdir()
            secret = "synthetic-secret-value"
            (source / "settings.json").write_text(
                json.dumps({"api_key": secret}), encoding="utf-8"
            )
            findings = AUDIT.sensitive_findings(
                source, AUDIT.DEFAULT_EXCLUDES
            )
            serialized = json.dumps(findings)
            self.assertEqual(findings[0]["rule"], "credential-assignment")
            self.assertNotIn(secret, serialized)

    def test_unsafe_manifest_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary)
            source = base / "source"
            source.mkdir()
            manifest = base / "manifest.jsonl"
            header = {
                "excludes": [],
                "record_type": "header",
                "schema_version": 1,
            }
            record = {
                "path": "../escape",
                "record_type": "file",
                "sha256": "0" * 64,
                "size": 0,
            }
            manifest.write_text(
                json.dumps(header) + "\n" + json.dumps(record) + "\n",
                encoding="utf-8",
            )
            with self.assertRaises(AUDIT.AuditError):
                AUDIT.verify_manifest(source, manifest)

    def test_sqlite_uncheckpointed_wal_cannot_pass_as_a_complete_copy(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "pending.sqlite"
            connection = sqlite3.connect(str(database))
            try:
                mode = connection.execute("PRAGMA journal_mode=WAL").fetchone()[0]
                self.assertEqual(mode, "wal")
                connection.execute("PRAGMA wal_autocheckpoint=0")
                connection.execute("CREATE TABLE pending (id INTEGER PRIMARY KEY)")
                connection.commit()
                wal = Path(str(database) + "-wal")
                before = (database.read_bytes(), wal.read_bytes())
                self.assertTrue(before[1])

                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    status = AUDIT.main(["check-sqlite", str(database)])
                report = json.loads(output.getvalue())
                self.assertEqual(status, 1)
                self.assertFalse(report["ok"])
                result = report["databases"][0]
                self.assertFalse(result["ok"])
                self.assertTrue(result["wal_present"])
                self.assertIn("WAL", result["warning"])
                self.assertEqual(result["created_sidecars"], [])
                self.assertEqual(before, (database.read_bytes(), wal.read_bytes()))
            finally:
                connection.close()

            clean = AUDIT.sqlite_report(database)
            self.assertTrue(clean["ok"])
            self.assertEqual(clean["table_count"], 1)

    def test_sqlite_wal_disappearing_during_check_still_blocks_success(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "test.sqlite"
            sqlite3.connect(str(database)).close()
            wal = Path(str(database) + "-wal")
            wal.touch()
            connect = sqlite3.connect

            def change_during_open(*args, **kwargs):
                wal.unlink()
                return connect(*args, **kwargs)

            with mock.patch.object(AUDIT.sqlite3, "connect", side_effect=change_during_open):
                result = AUDIT.sqlite_report(database)
            self.assertFalse(result["ok"])
            self.assertTrue(result["wal_present"])
            self.assertIsNotNone(result["warning"])

    def test_sqlite_check_does_not_create_sidecars(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "state.sqlite"
            connection = sqlite3.connect(str(database))
            connection.execute("CREATE TABLE example (id INTEGER PRIMARY KEY)")
            connection.execute("INSERT INTO example DEFAULT VALUES")
            connection.commit()
            connection.close()

            report = AUDIT.sqlite_report(database)
            self.assertTrue(report["ok"])
            self.assertEqual(report["quick_check"], ["ok"])
            self.assertEqual(report["foreign_key_violations"], 0)
            self.assertEqual(report["created_sidecars"], [])


if __name__ == "__main__":
    unittest.main()
