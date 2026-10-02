import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("collection_validation", ROOT / "scripts" / "validate_collection.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class CollectionValidationTests(unittest.TestCase):
    def fixture(self, root):
        skill = root / "skills" / "example"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: example\ndescription: Review an example.\nlicense: PolyForm-Noncommercial-1.0.0\n---\nExample instructions.\n", encoding="utf-8")
        (skill / "LICENSE.md").write_text("Synthetic license fixture.\n", encoding="utf-8")
        (skill / "NOTICE").write_text("Synthetic notice fixture.\n", encoding="utf-8")
        (root / "catalog.json").write_text(json.dumps({"license": "PolyForm-Noncommercial-1.0.0", "skills": [{"name": "example", "path": "skills/example"}]}), encoding="utf-8")
        for name in ("README.md", "LICENSE.md", "NOTICE", "SECURITY.md", "docs/INSTALL.md", "docs/PROVENANCE.md"):
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("Synthetic fixture.\n", encoding="utf-8")

    def test_valid_fixture_and_missing_reference(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.fixture(root)
            self.assertEqual(MODULE.validate(root)[0], [])
            (root / "README.md").write_text("[Missing](missing.md)", encoding="utf-8")
            self.assertTrue(any("missing local reference" in e for e in MODULE.validate(root)[0]))

    def test_private_path_is_rejected_without_echoing_value(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.fixture(root)
            private = "/" + "Users" + "/synthetic-user/private.txt"
            (root / "README.md").write_text(private, encoding="utf-8")
            errors = MODULE.validate(root)[0]
            self.assertTrue(any("personal-home-path" in e for e in errors))
            self.assertNotIn(private, json.dumps(errors))

    def test_symlink_and_traversal_reference_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.fixture(root)
            (root / "linked.md").symlink_to(root / "README.md")
            (root / "README.md").write_text("[Outside](../outside.md)", encoding="utf-8")
            errors = MODULE.validate(root)[0]
            self.assertTrue(any("symlinks" in e for e in errors))
            self.assertTrue(any("escapes collection" in e for e in errors))

    def test_catalog_cannot_select_an_arbitrary_path(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.fixture(root)
            catalog = {"skills": [{"name": "example", "path": "../../outside"}]}
            (root / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")
            self.assertTrue(any("path must match" in e for e in MODULE.validate(root)[0]))


if __name__ == "__main__":
    unittest.main()
