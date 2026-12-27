#!/usr/bin/env python3
"""Read-only compact repository snapshot for TechSense."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
from typing import Any


def run(cmd: list[str], cwd: Path) -> tuple[int, str]:
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=8)
        return p.returncode, (p.stdout or p.stderr).rstrip("\r\n")
    except (OSError, subprocess.TimeoutExpired) as e:
        return 127, str(e)


def git_info(root: Path) -> dict[str, Any]:
    rc, inside = run(["git", "rev-parse", "--is-inside-work-tree"], root)
    if rc != 0 or inside.strip() != "true":
        return {"present": False}
    _, branch = run(["git", "branch", "--show-current"], root)
    rc, status = run(["git", "--no-optional-locks", "status", "--porcelain"], root)
    if rc:
        raise SystemExit("Cannot inspect Git state: " + status)
    dirty = [line[3:] if len(line) > 3 else line for line in status.splitlines() if line]
    return {"present": True, "branch": branch or "(detached)", "dirty_files": dirty}


def package_scripts(path: Path) -> dict[str, str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return {str(k): str(v) for k, v in (data.get("scripts") or {}).items()}
    except Exception:
        return {}


def detect(root: Path) -> dict[str, Any]:
    manifests = []
    stack = []
    commands: dict[str, str] = {}
    checks = [
        ("package.json", "Node/JavaScript"),
        ("Cargo.toml", "Rust"),
        ("src-tauri/Cargo.toml", "Tauri/Rust"),
        ("pyproject.toml", "Python"),
        ("requirements.txt", "Python"),
        ("go.mod", "Go"),
        ("pom.xml", "Java/Maven"),
        ("build.gradle", "Java/Gradle"),
    ]
    for rel, label in checks:
        if (root / rel).exists():
            manifests.append(rel)
            if label not in stack:
                stack.append(label)
    pkg = root / "package.json"
    if pkg.exists():
        manager = next((name for lock, name in [("pnpm-lock.yaml", "pnpm"), ("yarn.lock", "yarn"), ("bun.lock", "bun"), ("bun.lockb", "bun")] if (root / lock).exists()), "npm")
        for name in package_scripts(pkg):
            if name in {"test", "build", "lint", "typecheck", "check", "dev", "start"}:
                commands[f"{manager} run {name}"] = "package script"
    if (root / "Cargo.toml").exists() or (root / "src-tauri/Cargo.toml").exists():
        suffix = "" if (root / "Cargo.toml").exists() else " --manifest-path src-tauri/Cargo.toml"
        commands.setdefault("cargo test" + suffix, "Rust tests")
        commands.setdefault("cargo check" + suffix, "Rust type/build check")
    if (root / "go.mod").exists():
        commands["go test ./..."] = "Go packages"
    if (root / "pytest.ini").exists() or (root / "conftest.py").exists() or (root / "tests/conftest.py").exists():
        commands["python -m pytest"] = "Python tests"
    return {"stack": stack, "manifests": manifests, "commands": commands}


def instructions(root: Path) -> list[str]:
    names = ["AGENTS.md", "GEMINI.md", "CLAUDE.md", "README.md"]
    return [name for name in names if (root / name).exists()]


def top_level(root: Path, limit: int) -> list[str]:
    try:
        items = sorted(root.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
    except OSError:
        return []
    out = []
    for p in items:
        if p.name in {".git", "node_modules", "target", ".venv", "venv", "dist", "build"}:
            continue
        out.append(p.name + ("/" if p.is_dir() else ""))
        if len(out) >= limit:
            break
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Print a compact, read-only repository snapshot for agent grounding.")
    ap.add_argument("root", nargs="?", default=".", help="Repository/project root (default: current directory)")
    ap.add_argument("--json", action="store_true", help="Emit JSON instead of compact text")
    ap.add_argument("--top", type=int, default=30, help="Maximum top-level entries to show (default: 30)")
    args = ap.parse_args()

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        ap.error(f"not a directory: {root}")

    snap = {
        "root": str(root),
        "git": git_info(root),
        **detect(root),
        "instructions": instructions(root),
        "top_level": top_level(root, max(1, args.top)),
    }

    if args.json:
        print(json.dumps(snap, ensure_ascii=False, indent=2))
        return 0

    print("PROJECT SNAPSHOT")
    print(f"Root: {snap['root']}")
    git = snap["git"]
    if git.get("present"):
        print(f"Git: {git.get('branch')} | dirty files: {len(git.get('dirty_files', []))}")
        for f in git.get("dirty_files", [])[:20]:
            print(f"  dirty: {f}")
    else:
        print("Git: not detected")
    print("Stack: " + (", ".join(snap["stack"]) or "not detected"))
    print("Manifests: " + (", ".join(snap["manifests"]) or "none detected"))
    print("Instructions: " + (", ".join(snap["instructions"]) or "none detected"))
    if snap["commands"]:
        print("Commands:")
        for k, v in snap["commands"].items():
            print(f"  {k}: {v}")
    print("Top level:")
    for item in snap["top_level"]:
        print(f"  {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

