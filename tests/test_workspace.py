"""Offline bootstrap tests."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.check_workspace import REQUIRED, missing_files


class WorkspaceTests(unittest.TestCase):
    def test_workspace_structure(self):
        self.assertEqual(missing_files(Path(__file__).resolve().parents[1]), [])

    def test_missing_files(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertEqual(set(missing_files(root)), set(REQUIRED))
            (root / "README.md").write_text("test", encoding="utf-8")
            self.assertNotIn("README.md", missing_files(root))
