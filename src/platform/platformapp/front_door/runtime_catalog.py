"""Request-time reads of tracked repo artifacts (runtime-reproducible homes)."""

from __future__ import annotations

import re
from pathlib import Path

_FRONT_DOOR = Path(__file__).resolve().parent


def _repo_root() -> Path:
    """Monorepo root when present; Django project root in the platform image.

    ``parents[3]`` is the checkout (``src/platform/platformapp/front_door``).
    The Containerfile copies the app to ``/app/platformapp/front_door``, which
    has no fourth parent — ``IndexError`` crashed the worker on CRC (12.7).
    """
    parents = Path(__file__).resolve().parents
    # Monorepo markers first, over the whole walk: in a checkout the Django
    # project root (``src/platform``) is reached two levels before the repo
    # root, and returning it there made every catalog read an empty
    # ``src/platform/docs/dreams``. The image-shape fallback is a second pass.
    for candidate in parents:
        monorepo = (candidate / "pixi.toml").is_file()
        if monorepo or (candidate / "docs" / "dreams").is_dir():
            return candidate
    for candidate in parents:
        if (candidate / "manage.py").is_file() and (candidate / "platformapp").is_dir():
            return candidate
    return _FRONT_DOOR.parents[1]


REPO_ROOT = _repo_root()

# The BMAD v7 planning store's layout, held here as data (steward Story 165.11,
# STEWRD-CAP-197). ``src/platform/`` imports no ``pyforge.*`` (the import-linter
# contract in ``pyproject.toml``), so it cannot ask ``pyforge.core.planning_store``
# where the store is; ``tests/scripts/test_runtime_catalog_store_layout.py`` builds
# a store with the testing kit, whose every path comes from that resolver, and
# holds that this module reads it, so a change of the layout reds that test.
STORE_TICKETS = ("_bmad-output", "program-pyforge", "tickets")
INITIATIVE_PREFIX = "initiative-pyforge-"
INITIATIVE_GLOB = f"{INITIATIVE_PREFIX}*"
#: Where the fold (steward Story 164.4) keeps each Spec's text byte for byte.
ARCHIVED_SPECS = ("archive-v6", "specs")
DEFERRED_LEDGER = "deferred-work-ledger.md"
#: A Story's ticket and its plan, in an epic's folder of an initiative.
STORY_TICKETS = "tickets/epic-*/tickets/story-*.md"


def initiatives_dir(root: Path) -> Path:
    """The folder that holds every initiative of the program store at ``root``."""
    return root.joinpath(*STORE_TICKETS)


def initiative_dir(root: Path, name: str) -> Path:
    """One initiative's folder: a station's short name, or ``guild``."""
    return initiatives_dir(root) / f"{INITIATIVE_PREFIX}{name}"


def catalog_entries(surface_id: str, root: Path | None = None) -> list[str]:
    base = root or REPO_ROOT
    mapping = {
        "dreams": _stems(base / "docs" / "dreams", "*.md"),
        "specs": _spec_folders(base),
        "story_specs": _story_specs(base),
        "guild": _stems(base / "docs" / "dreams", "*.md"),
        "backlog": _ledger_titles(base),
        "open_work": _ledger_titles(base),
        "archived": _archived_dreams(base),
        "program_story_status": _projects(base),
        "in_build_realized_membership": _projects(base),
    }
    return mapping.get(surface_id, [])


def _stems(directory: Path, pattern: str) -> list[str]:
    if not directory.is_dir():
        return []
    return sorted(path.stem for path in directory.glob(pattern) if path.is_file())


def _spec_folders(root: Path) -> list[str]:
    """The Specs folded into the initiatives, the guild's four governance Specs
    among them, by folder name: each one the fold archived with its ``SPEC.md``."""
    archive = "/".join(ARCHIVED_SPECS)
    folders = initiatives_dir(root).glob(f"{INITIATIVE_GLOB}/{archive}/spec-*")
    return sorted({path.name for path in folders if (path / "SPEC.md").is_file()})


def _archived_dreams(root: Path) -> list[str]:
    """Archived Dreams: the archive home plus any live file still marked archived."""
    dreams = root / "docs" / "dreams"
    marked = (
        path.stem
        for path in dreams.glob("*.md")
        if path.is_file() and _frontmatter_status(path) == "archived"
    )
    archived = _stems(root / "archive" / "docs" / "dreams", "*.md")
    return sorted({*archived, *marked})


def _frontmatter_status(path: Path) -> str | None:
    """``status`` of a file's leading ``---`` block; ``None`` if it has none.

    The block must open on the first line and close on a ``---`` line of its own,
    so a glued ``---title:`` opener or an unclosed block reads as no frontmatter.
    """
    try:
        with path.open(encoding="utf-8-sig", errors="replace") as handle:
            if handle.readline().rstrip() != "---":
                return None
            status = None
            for line in handle:
                if line.rstrip() == "---":
                    return status
                if status is None and line.startswith("status:"):
                    value = re.sub(r"(^|\s)#.*$", "", line[len("status:") :])
                    status = value.strip().strip("'\"")
    except OSError:
        return None
    return None


def _story_specs(root: Path) -> list[str]:
    """Steward's Story tickets and plans, by file stem, the first forty."""
    return _stems(initiative_dir(root, "steward"), STORY_TICKETS)[:40]


def _ledger_titles(root: Path) -> list[str]:
    """Each initiative that holds a deferred-work ledger, by folder name."""
    ledgers = initiatives_dir(root).glob(f"{INITIATIVE_GLOB}/{DEFERRED_LEDGER}")
    return sorted(ledger.parent.name for ledger in ledgers if ledger.is_file())


def _projects(root: Path) -> list[str]:
    projects = root / "_bmad-output" / "projects"
    if not projects.is_dir():
        return []
    return sorted(
        path.name
        for path in projects.iterdir()
        if path.is_dir() and not path.name.startswith(".")
    )
