"""Scribe's package names no skill path under a harness folder (scribe Story 44.11, SCRIBE-CAP-2).

Every skill is a real folder under ``.agents/skills/``, the one real tree (operator ruling 2026-12-07 (bd), steward
Story 164.9); the two folders a harness scans for project skills hold only relative links to it, and git tracks a link
and nothing below it. A path below one of them matches nothing git lists. This check holds scribe's package: it
fails, naming the file and the line, when a file under the package's ``src/`` or ``tests/`` writes such a path out
(``<harness folder>/skills``) or joins it from two string pieces (``"<harness folder>", "skills"``), outside ``PINS``.
A pin is a file that must name the folder to do its work, with its reason; a pin whose file no longer names one is
stale and fails too, so the pins only shrink.

This module spells each name in two pieces, so it holds none itself. It reads only scribe's own package.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from pathlib import Path

import pytest

#: The two harness folders, each spelled in two pieces, and the folder name below them.
HARNESS_FOLDERS = ("." + "claude", "." + "devin")
SKILLS = "skil" + "ls"
SCANNED = ("src", "tests")
SKIPPED_DIRS = frozenset({"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"})

_FOLDERS = "|".join(re.escape(folder) for folder in HARNESS_FOLDERS)
#: ``<folder>/skills`` written out, or ``"<folder>"`` and ``"skills"`` as two neighbouring pieces of a join or list.
_NAMED = re.compile(rf"(?:{_FOLDERS})/{SKILLS}\b|[\"'](?:{_FOLDERS})[\"']\s*[/,]\s*[\"']{SKILLS}[\"']")

#: The files under the package that must name a harness folder, each with its reason. Pins only shrink.
PINS: Mapping[str, str] = {
    "tests/meta/test_instruction_surface_parity.py": (
        "holds SKILL_DIRS, the table of the folder each harness scans (Story 44.7), and the planted lines its guards "
        "are shown to name"
    ),
    "tests/unit/test_catalog_bmad_estate.py": (
        "plants a harness folder of links beside the real tree and holds the guard that catalog.py names none "
        "(Story 44.3)"
    ),
    "tests/meta/test_harness_projection.py": (
        "plants a harness folder's skill link to show the generator leaves links alone (Story 44.7)"
    ),
    "tests/meta/test_team_memory_retired_names.py": (
        "holds the retired harness path the team-memory check names and the planted lines it is shown to flag "
        "(Story 44.8)"
    ),
    "tests/meta/data/team_memory_retired_names.toml": (
        "names the retired harness path and the kept records that still hold it until Story 44.9 re-points them"
    ),
}


def package_root() -> Path:
    return Path(__file__).resolve().parents[2]


def files_under(root: Path) -> list[str]:
    """Every file under ``root``'s ``src/`` and ``tests/``, relative to ``root``, caches left out."""
    found: list[str] = []
    for top in SCANNED:
        base = root / top
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            rel = path.relative_to(root)
            if path.is_file() and not SKIPPED_DIRS.intersection(rel.parts[:-1]):
                found.append(rel.as_posix())
    return found


def named_lines(text: str) -> list[int]:
    """The 1-based lines of ``text`` that name a skill path under a harness folder."""
    return [n for n, line in enumerate(text.splitlines(), start=1) if _NAMED.search(line)]


def hits(root: Path, rels: Iterable[str]) -> dict[str, list[int]]:
    """Each file that names one, with the lines that do."""
    found: dict[str, list[int]] = {}
    for rel in rels:
        lines = named_lines((root / rel).read_bytes().decode("utf-8", errors="replace"))
        if lines:
            found[rel] = lines
    return found


def findings(found: Mapping[str, list[int]], pins: Mapping[str, str] = PINS) -> list[str]:
    """``<file>:<line>`` for each line outside the pins that names a harness skill path, then each stale pin."""
    out = [
        f"{rel}:{line} names a skill path under a harness folder: name the real tree, .agents/skills/"
        for rel, lines in sorted(found.items())
        if rel not in pins
        for line in lines
    ]
    out += [
        f"{rel}: stale pin, the file names no harness skill path; remove it from PINS"
        for rel in sorted(pins)
        if rel not in found
    ]
    return out


def test_scribe_package_names_no_harness_skill_path() -> None:
    root = package_root()
    assert findings(hits(root, files_under(root))) == []


def test_the_check_reads_this_package() -> None:
    rels = files_under(package_root())
    assert "tests/meta/test_no_harness_skill_path.py" in rels
    assert "src/pyforge/scribe/cli.py" in rels
    assert set(PINS) <= set(rels)


@pytest.mark.parametrize("folder", HARNESS_FOLDERS)
@pytest.mark.parametrize(
    "template",
    [
        "see `{folder}/{skills}/pyforge-scribe/SKILL.md`",
        'ROOT / "{folder}" / "{skills}" / "x"',
        '("{folder}", "{skills}")',
        "p = '{folder}' , '{skills}'",
    ],
)
def test_a_planted_harness_skill_path_is_named(folder: str, template: str) -> None:
    line = template.format(folder=folder, skills=SKILLS)
    assert named_lines(f"clean\n{line}\nclean") == [2]
    assert findings({"src/pyforge/scribe/x.py": [2]}, {}) == [
        "src/pyforge/scribe/x.py:2 names a skill path under a harness folder: name the real tree, .agents/skills/"
    ]


def test_the_real_tree_and_a_lone_folder_are_not_named() -> None:
    folder = HARNESS_FOLDERS[0]
    clean = f"a read of the real tree .agents/skills/ itself\nthe memory under {folder}/memory and the data under {folder}/data\n"
    assert named_lines(clean) == []


def test_a_stale_pin_is_named() -> None:
    assert findings({}, {"tests/meta/gone.py": "once"}) == [
        "tests/meta/gone.py: stale pin, the file names no harness skill path; remove it from PINS"
    ]
