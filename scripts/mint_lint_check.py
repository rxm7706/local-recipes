#!/usr/bin/env python3
"""Fail a tree whose Product Owner facts omit the specification linter before a requirement line.

Doctor Story 92.1 (DOCTOR-CAP-120). A mint runs Doctor's specification linter on
the initiative ticket before the memlog decision that writes a requirement line.
The Product Owner's persistent facts are where that order is required. This check
reads ``_bmad/custom/bmad-agent-po.toml`` and fails when no fact requires it.

    python scripts/mint_lint_check.py
    python scripts/mint_lint_check.py --root <tree>

Exit 0: the facts require the run. Exit 1: they do not. Exit 2: it cannot judge.
"""

from __future__ import annotations

import argparse
import sys
import tomllib
from pathlib import Path

DETECTOR = {"scope": "repo"}

FACTS = Path("_bmad/custom/bmad-agent-po.toml")
NEEDLES = (
    "specification linter",
    "before",
    "requirement line",
)


class CannotJudge(Exception):
    """The facts cannot be read."""


def facts(root: Path) -> list[str]:
    path = root / FACTS
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise CannotJudge(f"{FACTS}: {exc}") from exc
    except tomllib.TOMLDecodeError as exc:
        raise CannotJudge(f"{FACTS}: {exc}") from exc
    found = data.get("persistent_facts")
    if found is None and isinstance(data.get("agent"), dict):
        found = data["agent"].get("persistent_facts")
    if not isinstance(found, list) or not all(isinstance(item, str) for item in found):
        raise CannotJudge(f"{FACTS}: persistent_facts is missing")
    return found


def holds(text: str) -> bool:
    lowered = text.lower()
    return all(needle in lowered for needle in NEEDLES)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    args = parser.parse_args(argv)
    try:
        rows = facts(args.root.resolve())
    except CannotJudge as exc:
        print(f"mint-lint-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    if any(holds(row) for row in rows):
        print("mint-lint-check: ok")
        return 0
    print("mint-lint-check: 1 finding(s)")
    print(
        f"{FACTS}: no persistent fact requires the specification linter before a requirement line"
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
