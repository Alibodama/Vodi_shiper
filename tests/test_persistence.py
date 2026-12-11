import json
import tempfile
import unittest
from pathlib import Path

import persist_db


class PersistenceSafetyTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())

    def test_safe_target_accepts_relative_child_path(self):
        target = persist_db._safe_target(self.root, "nested/state.json")
        self.assertEqual(target, self.root / "nested" / "state.json")

    def test_safe_target_rejects_parent_and_absolute_paths(self):
        self.assertIsNone(persist_db._safe_target(self.root, "../outside.json"))
        self.assertIsNone(persist_db._safe_target(self.root, "/etc/passwd"))

    def test_json_files_are_saved_only_when_valid(self):
        self.assertTrue(persist_db._valid_for_push(Path("state.json"), b'{"ok": true}'))
        self.assertFalse(persist_db._valid_for_push(Path("state.json"), b'{"ok":'))
        self.assertTrue(persist_db._valid_for_push(Path("state.txt"), b"plain text"))


class ApplicationSmokeTests(unittest.TestCase):
    def test_fastapi_application_metadata(self):
        import main

        self.assertEqual(main.app.title, "VodiWalker")
        self.assertEqual(main.app.version, "27.3.0")


if __name__ == "__main__":
    unittest.main()
