"""The text a branch ADDS to each path, with moved files followed (green-fix g7, BMAD v7 move).

``pyforge.testing_kit.changed_paths_since`` lists the paths a branch changed, and a file the branch only moved is a
changed path under its new name: the v7 conversion moved thousands of planning files, and a guard that scans the
whole text of every changed path read a moved planning document that discusses a marker phrase as text the branch
added. A guard for "the diff adds X" reads the added lines instead. ``added_text_since`` runs ``git diff -M`` against
the merge base with the base ref (the rename limit raised so a bulk move is still followed) and returns, per new
path, the lines the diff adds: a brand-new file adds its whole text, a moved file only the lines the move changed.

``tests/_support`` is not a package on ``sys.path``; the guards load this module by path, once per process.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

ORIGIN_MAIN = "origin/main"
_RENAME_LIMIT = "100000"


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), "-c", "core.quotePath=false", "-c", f"diff.renameLimit={_RENAME_LIMIT}", *args],
        capture_output=True,
        check=True,
        text=True,
        encoding="utf-8",
    ).stdout


def added_text_since(root: Path, *, base: str = ORIGIN_MAIN) -> dict[str, str]:
    """``{new path: the lines the branch adds to it}`` since the merge base with ``base``, renames followed."""
    merge_base = _git(root, "merge-base", base, "HEAD").strip()
    patch = _git(root, "diff", "-M", "-U0", "--no-color", merge_base)
    added: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in patch.splitlines():
        if line.startswith("+++ "):
            target = line[4:].rstrip("\t")
            current = added.setdefault(target[2:], []) if target.startswith("b/") else None
        elif line.startswith("+") and current is not None:
            current.append(line[1:])
    return {path: "\n".join(lines) for path, lines in added.items()}
