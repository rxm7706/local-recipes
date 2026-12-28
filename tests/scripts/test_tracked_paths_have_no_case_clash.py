"""No two tracked paths are the same after case folding.

A pair that differs only in case is one folder on macOS and Windows and two on Linux, so a
fresh checkout of the same commit is not the same tree. Steward Story 211.1 names the three
pairs this repository still holds.
"""

from __future__ import annotations

import subprocess
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def _tracked_paths(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    return [p.decode() for p in out.split(b"\0") if p]


def case_clash_groups(paths: list[str]) -> list[list[str]]:
    by: dict[str, set[str]] = defaultdict(set)
    for path in paths:
        parts = path.split("/")
        acc: list[str] = []
        for part in parts:
            acc.append(part)
            by["/".join(piece.casefold() for piece in acc)].add("/".join(acc))
    return [sorted(group) for group in by.values() if len(group) > 1]


def test_a_planted_case_clash_is_named() -> None:
    groups = case_clash_groups(["recipes/Pillow/recipe.yaml", "recipes/pillow/recipe.yaml"])
    assert groups == [["recipes/Pillow", "recipes/pillow"], ["recipes/Pillow/recipe.yaml", "recipes/pillow/recipe.yaml"]]


def test_the_tracked_tree_has_no_case_clash() -> None:
    groups = case_clash_groups(_tracked_paths(REPO_ROOT))
    assert groups == [], "tracked paths that differ only in case:\n" + "\n".join(
        " | ".join(group) for group in groups
    )
