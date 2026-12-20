#!/usr/bin/env python3
"""``pre-commit`` hook: a commit carries no lint ruff can fix (steward Story 169.1, STEWRD-CAP-208).

Runs ``ruff check --fix``, ``ruff format`` and then ``ruff check`` on each staged ``.py`` or ``.pyi`` file that CI's
``lint-types`` lints, with the configuration ``lint-types`` reads it with. The owners are ``scripts/lint_types.py``'s,
loaded from beside this file, so they are declared once:

* a file under ``src/`` or ``tests/`` of a ``pyforge-*`` or ``django-*`` package in ``src/shared/packages/`` runs from
  inside that package, so ruff reads the package's own ``[tool.ruff]``;
* a file of ``_bmad/scripts/`` that ``docs/governance/bmad-estate-scripts.toml`` lists runs from the root with
  ``--config`` naming ``pyforge-marshal``'s ``pyproject.toml``;
* a file under ``src/platform/`` runs from inside it, with that tree's own ``[tool.ruff]``.

Any other file is left as staged, since ``lint-types`` does not lint it either. Every call passes ``--force-exclude``,
so a file its owner's configuration excludes stays excluded when it is named, as it is when ``lint-types`` names the
tree. A file the fixes changed is staged again (``git add``, which writes the index the commit uses), and the hook
passes; lint ruff cannot fix is printed as ``path:line:col: CODE message`` and refuses the commit.

ruff is the one in the ``pyforge-guild`` environment, where ``lint-types`` runs: ``<checkout>/.pixi/envs/pyforge-guild/
bin/ruff``, else the primary checkout's (the folder holding ``git rev-parse --git-common-dir``, so a worktree with no
environment of its own works), else ``ruff`` on ``PATH``. The hook never starts pixi: pre-commit stashes unstaged
changes while a hook runs (``.pre-commit-config.yaml`` says why). Standard library only.

``--no-stage`` (``pr-preflight --fix``) fixes the files and stages nothing: a file it changed is then a finding, since
a commit that already exists cannot be fixed in place.

    python scripts/precommit_ruff_fix.py [--no-stage] [--root <checkout>] [--ruff <path>] <file> ...

EXIT  0 clean (each file the hook fixed is staged again) · 1 lint ruff cannot fix, or with ``--no-stage`` a file it
      changed · 2 could-not-run (no ruff, a ruff error, an owner that cannot be read, ``git add`` failed)
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from types import ModuleType

SCRIPT_ROOT = Path(__file__).resolve().parent.parent
LINT_TYPES = Path(__file__).resolve().with_name("lint_types.py")
GUILD_ENV = "pyforge-guild"
PYTHON_SUFFIXES = (".py", ".pyi")
TAG = "[ruff-fix]"

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_CANNOT_RUN = 2


class CannotRun(Exception):
    """The files cannot be judged (exit 2)."""


@dataclass(frozen=True)
class Owner:
    """Where ``lint-types`` runs ruff for a file: ``label`` as it prints it, the folder ruff runs from, and the
    ``--config`` it passes (only for ``_bmad/scripts``); ``skip`` the verbs ``NOT_YET_CLEAN`` lists for it."""

    label: str
    cwd: Path
    config: Path | None = None
    skip: frozenset[str] = frozenset()


def load_lint_types() -> ModuleType:
    spec = importlib.util.spec_from_file_location("lint_types_for_ruff_fix", LINT_TYPES)
    if spec is None or spec.loader is None:
        raise CannotRun(f"cannot load {LINT_TYPES}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _rebased(lint_types: ModuleType, path: Path, root: Path) -> Path:
    """A path ``lint_types`` builds from its own root, under ``root`` instead (the checkout being committed)."""
    return root / path.relative_to(lint_types.ROOT)


def owner_of(root: Path, rel: str, lint_types: ModuleType) -> Owner | None:
    """The owner ``lint-types`` lints ``rel`` (a path relative to ``root``) under, or ``None`` when it lints it not."""
    parts = Path(rel).parts
    packages = _rebased(lint_types, lint_types.PACKAGES_DIR, root)
    prefix = packages.relative_to(root).parts
    if parts[: len(prefix)] == prefix:
        if len(parts) < len(prefix) + 3:
            return None
        name, tree = parts[len(prefix)], parts[len(prefix) + 1]
        package = packages / name
        if not name.startswith(("pyforge-", "django-")) or tree not in ("src", "tests"):
            return None
        if not (package / "pyproject.toml").is_file():
            return None
        return Owner(name, package, skip=frozenset(lint_types.NOT_YET_CLEAN.get(name, frozenset())))
    platform = _rebased(lint_types, lint_types.PLATFORM_DIR, root)
    prefix = platform.relative_to(root).parts
    if parts[: len(prefix)] == prefix and len(parts) > len(prefix):
        return Owner(lint_types.PLATFORM_LABEL, platform)
    if Path(rel).parent.as_posix() == lint_types.BMAD_SCRIPTS_LABEL:
        try:
            listed = lint_types.bmad_scripts(root)
        except (OSError, KeyError, ValueError) as exc:
            raise CannotRun(f"the estate's scripts in {lint_types.BMAD_SCRIPTS_LABEL}/: {exc}") from exc
        if root / rel not in listed:
            return None  # one of setup's own scripts, which lint-types leaves alone
        config = _rebased(lint_types, lint_types.BMAD_SCRIPTS_RUFF_CONFIG, root)
        return Owner(lint_types.BMAD_SCRIPTS_LABEL, root, config)
    return None


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=False)


def find_ruff(root: Path) -> str:
    """The ``pyforge-guild`` environment's ruff: the checkout's, the primary checkout's, then ``PATH``'s."""
    relative = Path(".pixi") / "envs" / GUILD_ENV / "bin" / "ruff"
    candidates = [root / relative]
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if common.returncode == 0 and common.stdout.strip():
        primary = Path(common.stdout.strip()).parent
        if primary.resolve() != root.resolve():
            candidates.append(primary / relative)
    for candidate in candidates:
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    on_path = shutil.which("ruff")
    if on_path:
        return on_path
    looked = ", ".join(str(c) for c in candidates)
    raise CannotRun(f"ruff is not in {looked} or on PATH: run `pixi install -e {GUILD_ENV}` from the primary checkout")


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _ruff(ruff: str, owner: Owner, args: list[str], names: list[str]) -> subprocess.CompletedProcess[str]:
    config = ["--config", str(owner.config)] if owner.config is not None else []
    argv = [ruff, args[0], "--force-exclude", *config, *args[1:], "--", *names]
    return subprocess.run(argv, cwd=owner.cwd, capture_output=True, text=True, check=False)


def _findings(root: Path, report: str) -> list[str]:
    try:
        rows = json.loads(report or "[]")
    except json.JSONDecodeError as exc:
        raise CannotRun(f"ruff's JSON report cannot be read ({exc})") from exc
    out: list[str] = []
    for row in rows:
        location = row.get("location") or {}
        filename = Path(row.get("filename", ""))
        try:
            shown = filename.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            shown = str(filename)
        code = row.get("code") or "invalid-syntax"
        out.append(f"{shown}:{location.get('row', 0)}:{location.get('column', 0)}: {code} {row.get('message', '')}")
    return out


def fix(root: Path, files: list[str], ruff: str, lint_types: ModuleType) -> tuple[list[str], list[str]]:
    """Fix each file ``lint-types`` lints; return the files it changed and the findings ruff cannot fix."""
    groups: dict[Owner, list[str]] = {}
    for rel in files:
        if not rel.endswith(PYTHON_SUFFIXES) or not (root / rel).is_file():
            continue
        owner = owner_of(root, rel, lint_types)
        if owner is None:
            continue
        if owner.label.startswith("django-") and not lint_types.has_ruff_table(owner.cwd):
            raise CannotRun(f"{owner.label} carries no [tool.ruff] table, which lint-types fails")
        groups.setdefault(owner, []).append(rel)
    before = {rel: _digest(root / rel) for members in groups.values() for rel in members}
    findings: list[str] = []
    for owner, members in groups.items():
        names = [os.path.relpath(root / rel, owner.cwd) for rel in members]
        if "ruff" not in owner.skip:
            done = _ruff(ruff, owner, ["check", "--fix", "--quiet"], names)
            if done.returncode not in (0, 1):
                raise CannotRun(f"ruff check --fix in {owner.label} exited {done.returncode}: {done.stderr.strip()}")
        formatted = None
        if "ruff-format" not in owner.skip:
            formatted = _ruff(ruff, owner, ["format", "--quiet"], names)
        found: list[str] = []
        if "ruff" not in owner.skip:
            checked = _ruff(ruff, owner, ["check", "--output-format", "json"], names)
            if checked.returncode not in (0, 1):
                raise CannotRun(f"ruff check in {owner.label} exited {checked.returncode}: {checked.stderr.strip()}")
            found = _findings(root, checked.stdout)
        if formatted is not None and formatted.returncode != 0 and not found:
            # A file ruff cannot parse is a finding the check names; any other format failure is ruff's.
            raise CannotRun(f"ruff format in {owner.label} exited {formatted.returncode}: {formatted.stderr.strip()}")
        findings.extend(found)
    changed = [rel for rel, digest in before.items() if _digest(root / rel) != digest]
    return changed, findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("files", nargs="*")
    parser.add_argument("--no-stage", action="store_true", help="fix without staging; a changed file is a finding")
    parser.add_argument("--root", type=Path, default=None, help="the checkout (default: this script's)")
    parser.add_argument("--ruff", default=None, help="the ruff to run (default: the pyforge-guild environment's)")
    args = parser.parse_args(argv)
    root = (args.root or SCRIPT_ROOT).resolve()
    files = [Path(os.path.relpath(Path(name).resolve(), root)).as_posix() if Path(name).is_absolute() else name
             for name in args.files]  # fmt: skip
    try:
        lint_types = load_lint_types()
        wanted = [rel for rel in files if rel.endswith(PYTHON_SUFFIXES) and owner_of(root, rel, lint_types)]
        if not wanted:
            return EXIT_OK
        ruff = args.ruff or find_ruff(root)
        changed, findings = fix(root, wanted, ruff, lint_types)
        if changed and not args.no_stage:
            staged = _git(root, "add", "--", *changed)
            if staged.returncode != 0:
                raise CannotRun(f"git add exited {staged.returncode}: {staged.stderr.strip()}")
    except CannotRun as exc:
        print(f"{TAG} could-not-run -- {exc}", flush=True)
        return EXIT_CANNOT_RUN
    for rel in changed:
        print(f"{TAG} fixed {rel}" + (" (not staged: commit it)" if args.no_stage else " (staged again)"), flush=True)
    for line in findings:
        print(line, flush=True)
    if findings:
        print(f"{TAG} {len(findings)} finding(s) ruff cannot fix: fix each by hand, then commit again", flush=True)
        return EXIT_FINDINGS
    if changed and args.no_stage:
        return EXIT_FINDINGS
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
