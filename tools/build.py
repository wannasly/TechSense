"""Build the two TechSense release archives with normalized line endings."""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "techsense"
VERSION = json.loads((ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))["version"]


def archive(target, prefix, files):
    with zipfile.ZipFile(target, "w") as out:
        for name, path in sorted(files.items()):
            if path.is_symlink() or not path.resolve().is_relative_to(ROOT):
                raise ValueError(f"Unexpected source: {name}")
            info = zipfile.ZipInfo(prefix + "/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, path.read_text(encoding="utf-8").encode("utf-8"),
                         compress_type=zipfile.ZIP_DEFLATED)
    return hashlib.sha256(target.read_bytes()).hexdigest() + "  " + target.name


def build(dest):
    dest.mkdir(parents=True, exist_ok=True)
    skill = {p.relative_to(SKILL).as_posix(): p for p in SKILL.rglob("*")
             if p.is_file() and p.suffix in {".md", ".py", ".yaml"}
             and not any(part.startswith(".") for part in p.relative_to(SKILL).parts)}
    skill["LICENSE"] = ROOT / "LICENSE"
    examples = {n: ROOT / "examples" / n for n in ("settings.py", "README.md")}
    examples["race.py"] = ROOT / "docs/race.py"
    examples["LICENSE"] = ROOT / "LICENSE"
    for name in ("fixture/prefs.py", "fixture/README.md", "grade_prefs.py"):
        examples[name] = SKILL / "evals" / name
    sums = [archive(dest / f"techsense-{VERSION}.zip", "techsense", skill),
            archive(dest / f"techsense-examples-{VERSION}.zip", "examples", examples)]
    (dest / "SHA256SUMS.txt").write_bytes(("\n".join(sums) + "\n").encode("ascii"))
    return sums


if __name__ == "__main__":
    print(*build(ROOT / "dist"), sep="\n")
