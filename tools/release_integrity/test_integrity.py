import tempfile
import unittest
from pathlib import Path
from integrity import create, verify


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "ontology").mkdir()
        self.file = self.root / "ontology" / "example.ttl"
        self.file.write_text("@prefix ex: <urn:example:> .\n", encoding="utf-8")
        self.data = create(self.root, "synthetic", "a" * 40)

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid(self):
        self.assertEqual(verify(self.root, self.data), [])

    def test_mutation(self):
        self.file.write_text("changed", encoding="utf-8")
        self.assertEqual(verify(self.root, self.data), ["modified: ontology/example.ttl"])

    def test_missing(self):
        (self.root / "other").write_text("other")
        self.file.unlink()
        self.assertIn("missing: ontology/example.ttl", verify(self.root, self.data))

    def test_extra(self):
        (self.root / "extra").write_text("extra")
        self.assertEqual(verify(self.root, self.data), ["unexpected: extra"])

    def test_path_traversal(self):
        self.data["files"][0]["path"] = "../outside"
        with self.assertRaises(ValueError):
            verify(self.root, self.data)

    def test_duplicate(self):
        self.data["files"].append(self.data["files"][0])
        with self.assertRaises(ValueError):
            verify(self.root, self.data)

    def test_symlink(self):
        (self.root / "link").symlink_to(self.file)
        with self.assertRaises(ValueError):
            create(self.root, "synthetic", "a" * 40)

    def test_invalid_commit(self):
        with self.assertRaises(ValueError):
            create(self.root, "synthetic", "123")

    def test_manifest_excluded(self):
        (self.root / "manifest.json").write_text("{}")
        self.assertEqual(verify(self.root, self.data), [])

    def test_draft_only(self):
        self.data["status"] = "approved"
        with self.assertRaises(ValueError):
            verify(self.root, self.data)


if __name__ == "__main__":
    unittest.main()
