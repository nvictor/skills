import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("inventory.py")


class TestInventory(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.root = self.home / "agents"
        self.item = self.root / "workflows" / "demo"
        self.item.mkdir(parents=True)
        for name in ("SKILL.md", "state.md", "memory.md"):
            (self.item / name).write_text("# Demo\n", encoding="utf-8")

    def run_scan(self, *args, code=0):
        result = subprocess.run([sys.executable, "-I", "-B", SCRIPT, self.root, *args],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, code, result.stderr + result.stdout)
        return json.loads(result.stdout)

    def test_snapshot(self):
        data = self.run_scan()
        self.assertEqual(data["workflows/demo"]["layout"], "unversioned")
        snap = self.home / "snapshot.json"
        snap.write_text(json.dumps(data))
        self.assertFalse(self.run_scan("--compare", snap)["changed"])
        (self.item / "state.md").write_text("New progress")
        self.assertEqual(self.run_scan("--compare", snap, code=1)["changed"], ["workflows/demo"])

    def test_hybrid(self):
        (self.item / "manifest.json").write_text("{}")
        self.assertIn("issue", self.run_scan(code=2)["workflows/demo"])

    def test_escape(self):
        (self.item / "SKILL.md").unlink()
        (self.item / "manifest.json").write_text(json.dumps(dict(
            id="demo", workflow_file="../outside", runner_file="memory.md", state_file="state.md")))
        self.assertIn("issue", self.run_scan(code=2)["workflows/demo"])

    def test_symlink(self):
        try:
            (self.item / "other").symlink_to(self.home, target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks unavailable")
        self.assertIn("issue", self.run_scan(code=2)["workflows/demo"])


if __name__ == "__main__":
    unittest.main()
