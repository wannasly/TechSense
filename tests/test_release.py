from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools.build import build, SKILL, VERSION


class ReleaseTests(unittest.TestCase):
    def test_manifests(self):
        for plugin, market in ((".codex-plugin", ".agents/plugins"),
                               (".claude-plugin", ".claude-plugin")):
            data = json.loads((ROOT / plugin / "plugin.json").read_text(encoding="utf-8"))
            catalog = json.loads((ROOT / market / "marketplace.json").read_text(encoding="utf-8"))
            self.assertEqual((data["name"], data["version"]), ("techsense", VERSION))
            self.assertEqual(catalog["plugins"][0]["name"], data["name"])
        self.assertIn("# TechSense " + VERSION, (SKILL / "SKILL.md").read_text(encoding="utf-8"))

    def test_docs(self):
        pages = list(ROOT.glob("README*.md"))
        self.assertEqual(len(pages), 5)
        for p in pages:
            text = p.read_text(encoding="utf-8")
            self.assertIn("npx skills add wannasly/TechSense --skill techsense", text)
            for name in ("techsense", "techsense-examples"):
                self.assertIn(f"/v{VERSION}/{name}-{VERSION}.zip", text)
        for p in pages + list(SKILL.rglob("*.md")) + list((ROOT / "docs").glob("*.md")):
            for ref in re.findall(r'(?:href="|src="|\]\()([^")]+)', p.read_text(encoding="utf-8")):
                if not ref.startswith(("https://", "#")):
                    self.assertTrue((p.parent / ref.split("#")[0]).exists(), (p, ref))

    def test_artifacts(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td)
            first = build(out)
            self.assertEqual(first, build(out))
            for line in first:
                digest, filename = line.split()
                self.assertEqual(hashlib.sha256((out / filename).read_bytes()).hexdigest(), digest)
                with zipfile.ZipFile(out / filename) as z:
                    self.assertIsNone(z.testzip())
                    z.extractall(out)
            for file in ("techsense/SKILL.md", "examples/fixture/prefs.py",
                         "techsense/LICENSE", "examples/LICENSE", "examples/race.py"):
                self.assertTrue((out / file).is_file())
            for args, count in (([], 4), (["--fixed"], 0)):
                result = subprocess.check_output([sys.executable, "settings.py", *args],
                                                 cwd=out / "examples", text=True)
                self.assertEqual(result.count("MISMATCH"), count)
