"""Compare visible Git changes against a private baseline. Python 3.10+."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PureWindowsPath
import stat
import subprocess
import sys


def git(*args):
    return subprocess.run(["git", "--no-optional-locks", *args], stdout=subprocess.PIPE,
                          timeout=45, check=True).stdout


def identity():
    root = Path.cwd().resolve()
    if Path(os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\r\n"))).resolve() != root:
        raise ValueError("Run from repository root")
    return [str(root), git("rev-parse", "--verify", "HEAD").strip().decode()]


def fingerprint(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if stat.S_ISLNK(info.st_mode):
        return ["link", os.readlink(path)]
    if not stat.S_ISREG(info.st_mode):
        raise ValueError(f"Inspect special path or submodule manually: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return [info.st_mode, digest.hexdigest()]


def snapshot():
    repo = identity()
    records = git("status", "--porcelain=v1", "--no-renames", "-z", "-uall",
                  "--ignore-submodules=none").split(b"\0")
    dirty = {}
    for rec in filter(None, records):
        name = os.fsdecode(rec[3:])
        dirty[name] = [rec[:2].decode(), fingerprint(Path(name)), []]
    if dirty:
        for rec in filter(None, git("ls-files", "--stage", "-z").split(b"\0")):
            entry, name = rec.split(b"\t", 1)
            key = os.fsdecode(name)
            if key in dirty:
                dirty[key][2].append(entry.decode())
    return {"version": 1, "repo": repo, "dirty": dirty}


def normalize(value):
    if os.name == "nt":
        value = value.replace("\\", "/")
    value = value.removeprefix("./").removesuffix("/")
    if PureWindowsPath(value).drive or any(x in ("", ".", "..") for x in value.split("/")):
        raise ValueError(f"Expected repository-relative path: {value!r}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["save", "check"])
    parser.add_argument("state", type=Path)
    parser.add_argument("--file", action="append", default=[])
    parser.add_argument("--dir", action="append", default=[])
    args = parser.parse_args()
    if args.state.resolve().is_relative_to(Path.cwd().resolve()):
        parser.error("Keep state outside the repository")
    if args.mode == "save":
        data = snapshot()
        with open(args.state, "x", encoding="utf-8", opener=lambda p, f: os.open(p, f, 0o600)) as f:
            json.dump(data, f)
        print("Saved baseline. Existing dirty paths:", len(data["dirty"]))
        return 0
    before = json.loads(args.state.read_text(encoding="utf-8"))
    after = snapshot()
    if before["version"] != 1 or before["repo"] != after["repo"]:
        raise ValueError("Repository or HEAD changed. Review separately.")
    files = set(map(normalize, args.file))
    dirs = tuple(normalize(d) + "/" for d in args.dir)
    old, new = before["dirty"], after["dirty"]
    changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    outside = [k for k in changed if k not in files and not k.startswith(dirs)]
    print(json.dumps({"changed": changed, "outside": outside,
                      "review_preexisting": sorted(set(old).intersection(changed))}))
    return 2 if outside else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print("Scope unavailable:", error, file=sys.stderr)
        sys.exit(3)

