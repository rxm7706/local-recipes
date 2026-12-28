#!/usr/bin/env python3
"""Name each Story cover that its own initiative declares and its epic does not cover.

Doctor Story 92.1 (DOCTOR-CAP-119). ``tickets.py trace`` calls an id uncovered only
when no epic covers it, so a Story that covers the id hides a gap in its epic.
This check reads the planning store and judges only an id the Story's own
initiative declares. A cover of another initiative's id is not judged.

    python scripts/story_covers_check.py
    python scripts/story_covers_check.py --root <tree>

A finding is one line, ``<initiative> <epic>.<story>: <id>``. Exit 0: no finding.
Exit 1: at least one. Exit 2: it cannot judge.
"""

from __future__ import annotations

import argparse
import re
import sys
import tomllib
from pathlib import Path

_CORE = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "shared"
    / "packages"
    / "pyforge-core"
    / "src"
)
if str(_CORE) not in sys.path:
    sys.path.insert(0, str(_CORE))

from pyforge.core import planning_store

DETECTOR = {"scope": "repo"}

DECLARED = re.compile(r"^- ([A-Z][A-Z0-9]{0,5}-(?:CAP|REQ)-\d+)(?: \([^)]+\))?:")
COVERS = re.compile(r"^covers:\s*\[(.*)\]\s*$", re.MULTILINE)
STORY_ID = re.compile(r"^id:\s*(\S+)\s*$", re.MULTILINE)


class CannotJudge(Exception):
    """The tree cannot be read."""


def declared_ids(ticket: Path) -> set[str]:
    try:
        text = ticket.read_text(encoding="utf-8")
    except OSError as exc:
        raise CannotJudge(f"{ticket}: {exc}") from exc
    return {
        match.group(1) for line in text.splitlines() if (match := DECLARED.match(line))
    }


def frontmatter(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise CannotJudge(f"{path}: {exc}") from exc
    if not text.startswith("---"):
        raise CannotJudge(f"{path}: no frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise CannotJudge(f"{path}: no frontmatter")
    return parts[1]


def covers_of(path: Path) -> set[str]:
    match = COVERS.search(frontmatter(path))
    if match is None:
        return set()
    return {
        item.strip().strip("\"'") for item in match.group(1).split(",") if item.strip()
    }


def load_toml(path: Path) -> dict:
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise CannotJudge(f"{path}: {exc}") from exc


def story_covers(epic_dir: Path, entry: dict) -> set[str]:
    tickets = epic_dir / "tickets"
    want = str(entry.get("id"))
    if tickets.is_dir():
        for path in sorted(tickets.glob("story-*.md")):
            if path.name.endswith("-plan.md") or path.name.endswith("-result.md"):
                continue
            found = STORY_ID.search(frontmatter(path))
            if found and found.group(1).strip("\"'") == want:
                return covers_of(path)
    return {str(item) for item in (entry.get("covers") or [])}


def findings(root: Path) -> list[str]:
    store = planning_store.store_root(root) / "tickets"
    if not store.is_dir():
        raise CannotJudge("the planning store is missing")
    found: list[str] = []
    initiatives = [
        path
        for name in planning_store.initiatives()
        if (path := planning_store.initiative_dir(root, name)).is_dir()
    ]
    if not initiatives:
        raise CannotJudge("the planning store holds no initiative")
    for init in initiatives:
        ticket = init / f"{init.name}.md"
        breakdown = init / "tickets" / "tickets.toml"
        if not ticket.is_file() or not breakdown.is_file():
            raise CannotJudge(f"{init.name}: ticket or breakdown is missing")
        own = declared_ids(ticket)
        for epic in load_toml(breakdown).get("epic") or []:
            slug = epic.get("slug")
            if not isinstance(slug, str) or not slug:
                raise CannotJudge(f"{init.name}: an epic has no slug")
            epic_dir = init / "tickets" / slug
            epic_file = epic_dir / f"{slug}.md"
            if not epic_file.is_file():
                raise CannotJudge(f"{epic_file}: missing")
            epic_covers = covers_of(epic_file)
            entries_path = epic_dir / "tickets" / "tickets.toml"
            if not entries_path.is_file():
                continue
            for entry in load_toml(entries_path).get("entry") or []:
                ref = f"{epic.get('id')}.{entry.get('id')}"
                for cover in sorted(story_covers(epic_dir, entry)):
                    if cover in own and cover not in epic_covers:
                        found.append(f"{init.name} {ref}: {cover}")
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    args = parser.parse_args(argv)
    try:
        found = findings(args.root.resolve())
    except CannotJudge as exc:
        print(f"story-covers-check: cannot judge: {exc}", file=sys.stderr)
        return 2
    for line in found:
        print(line)
    print(f"story-covers-check: {f'{len(found)} finding(s)' if found else 'ok'}")
    return 1 if found else 0


if __name__ == "__main__":
    raise SystemExit(main())
