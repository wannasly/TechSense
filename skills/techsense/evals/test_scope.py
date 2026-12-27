"""Run against ephemeral Git repositories with no external service."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "scope.py"


class Scope(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "repo"
        self.root.mkdir()
        self.git("init", "-q")
        self.git("config", "core.autocrlf", "false")
        self.put("a", "initial")
        self.git("add", "a")
        self.commit()

    def commit(self):
        self.git("-c", "user.name=Test", "-c", "user.email=t@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "test")

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True)

    def put(self, name, text="x"):
        path = self.root / name
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(text, encoding="utf-8")

    def scope(self, *args, code=0, mode="check"):
        result = subprocess.run([sys.executable, str(SCRIPT), mode, "../state", *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        if mode == "check" and code != 3:
            return json.loads(result.stdout)

    def save(self):
        self.scope(mode="save")

    def test_move(self):
        self.save()
        self.git("mv", "a", "b")
        self.assertEqual(self.scope("--file", "a", code=2)["outside"], ["b"])
        self.assertEqual(self.scope("--file", "b", code=2)["outside"], ["a"])

    def test_dot(self):
        self.save()
        self.put(".env")
        self.assertEqual(self.scope("--file", "env", code=2)["outside"], [".env"])
        self.scope("--file", "./.env")

    def test_dirty(self):
        self.put("a", "before")
        self.put("notes")
        self.save()
        self.assertEqual(self.scope()["changed"], [])
        self.put("a", "after")
        self.assertEqual(self.scope("--file", "a")["review_preexisting"], ["a"])

    def test_index_only(self):
        self.put("a", "one")
        self.git("add", "a")
        self.put("a", "work")
        self.save()
        self.put("a", "two")
        self.git("add", "a")
        self.put("a", "work")
        self.scope(code=2)

    def test_boundaries(self):
        self.save()
        self.put("src/файл 1")
        self.put("src-old/x")
        self.assertEqual(self.scope("--dir", "src", code=2)["outside"], ["src-old/x"])

    def test_removed_untracked(self):
        self.put("user")
        self.save()
        (self.root / "user").unlink()
        self.scope(code=2)

    def test_head(self):
        self.save()
        self.put("a")
        self.git("add", "a")
        self.commit()
        self.scope(code=3)

    def test_baseline_guard(self):
        self.save()
        self.scope(mode="save", code=3)
        self.scope("--dir", "../src", code=3)


if __name__ == "__main__":
    unittest.main()
