#!/usr/bin/env python3
"""The estate's BMAD setup step (steward Story 164.2, STEWRD-CAP-192).

    pixi run -e pyforge-guild bmad-setup          # python scripts/bmad_setup.py [--project-root .]

v7's ``bmad`` skill sets up ``_bmad/`` with ``scripts/setup.py``. Two things make a bare run unfit for this estate:
setup asks its config questions unless an answers file is given, and it rebuilds ``_bmad/scripts/`` from the skill
whenever that folder holds anything beyond setup's own scripts, so it removes the estate's scripts there. This step:

1. finds the ``bmad`` skill by name in ``.agents/skills/``, ``.claude/skills/`` or ``.devin/skills/`` (a link is
   followed, so the skill may sit in any of them);
2. keeps the bytes and mode of each script ``docs/governance/bmad-estate-scripts.toml`` lists, from the working
   tree, else from ``HEAD``;
3. runs the skill's ``scripts/setup.py`` with this interpreter (setup needs nothing beyond the standard library, so
   nothing is fetched), with ``--module-answers docs/governance/bmad-setup-answers.toml``;
4. writes each kept script back, whatever setup's exit code.

Setup's own JSON report passes through on stdout; this step's lines start ``[bmad-setup]``.

EXIT  0 setup exited 0 and every listed script is back · 1 setup exited non-zero (the scripts are still written
back) · 2 could-not-run (no ``bmad`` skill, no answers file, an unreadable list, or a listed script in neither the
working tree nor ``HEAD``), before setup runs
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOTS = (".agents/skills", ".claude/skills", ".devin/skills")
ANSWERS = "docs/governance/bmad-setup-answers.toml"
ESTATE_SCRIPTS = "docs/governance/bmad-estate-scripts.toml"


class CouldNotRun(Exception):
    """A reason the step stops before setup runs."""


def bmad_skill_dir(root: Path) -> Path:
    """The ``bmad`` skill's folder, found by name in the skill roots; ``is_file`` follows a link."""
    for skill_root in SKILL_ROOTS:
        candidate = root / skill_root / "bmad"
        if (candidate / "SKILL.md").is_file():
            return candidate
    raise CouldNotRun(f"no `bmad` skill under {', '.join(SKILL_ROOTS)}")


def listed_scripts(root: Path) -> list[str]:
    """The repo-relative paths the estate's list names, each a ``*.py`` file directly in ``_bmad/scripts/``."""
    try:
        rows = tomllib.loads((root / ESTATE_SCRIPTS).read_text(encoding="utf-8")).get("script", [])
        paths = [str(row["path"]) for row in rows]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise CouldNotRun(f"{ESTATE_SCRIPTS} cannot be read: {exc}") from exc
    for rel in paths:
        if Path(rel).parent.as_posix() != "_bmad/scripts" or not rel.endswith(".py"):
            raise CouldNotRun(f"{ESTATE_SCRIPTS} names {rel}, not a *.py file directly in _bmad/scripts/")
    return paths


def _head_copy(root: Path, rel: str) -> tuple[bytes, int] | None:
    """``HEAD``'s bytes and mode for ``rel``, or ``None`` when ``HEAD`` has no such file (or there is no ``HEAD``)."""
    tree = subprocess.run(["git", "ls-tree", "HEAD", "--", rel], cwd=root, capture_output=True, text=True, check=False)
    if tree.returncode != 0 or not tree.stdout.strip():
        return None
    mode = 0o755 if tree.stdout.split()[0] == "100755" else 0o644
    blob = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=root, capture_output=True, check=False)
    return (blob.stdout, mode) if blob.returncode == 0 else None


def keep(root: Path, paths: list[str]) -> dict[str, tuple[bytes, int, str]]:
    """Each listed script's bytes, mode and where they were read from."""
    kept: dict[str, tuple[bytes, int, str]] = {}
    for rel in paths:
        path = root / rel
        if path.is_file():
            kept[rel] = (path.read_bytes(), path.stat().st_mode & 0o777, "the working tree")
            continue
        head = _head_copy(root, rel)
        if head is None:
            raise CouldNotRun(f"{rel} is in neither the working tree nor HEAD")
        kept[rel] = (head[0], head[1], "HEAD")
    return kept


def restore(root: Path, kept: dict[str, tuple[bytes, int, str]]) -> None:
    for rel, (data, mode, source) in kept.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        path.chmod(mode)
        print(f"[bmad-setup] restored {rel} (from {source})", flush=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project-root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    root = args.project_root.resolve()
    try:
        skill = bmad_skill_dir(root)
        answers = root / ANSWERS
        if not answers.is_file():
            raise CouldNotRun(f"{ANSWERS} is missing")
        kept = keep(root, listed_scripts(root))
    except CouldNotRun as exc:
        print(f"[bmad-setup] could-not-run -- {exc}", flush=True)
        return 2
    command = [sys.executable, str(skill / "scripts" / "setup.py"), "--project-root", str(root),
               "--skill", str(skill), "--module-answers", str(answers)]
    print(f"[bmad-setup] running setup from {skill.relative_to(root).as_posix()} with {ANSWERS}", flush=True)
    try:
        code = subprocess.run(command, cwd=root, check=False).returncode
    finally:
        restore(root, kept)
    if code != 0:
        print(f"[bmad-setup] setup exited {code}", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
