"""Steward Story 164.11 (STEWRD-CAP-191): the spec-surface allowlist's skill lines after the move of Story 164.9.

Every skill is a real folder under ``.agents/skills/``; ``.claude/skills/`` and ``.devin/skills/`` hold one link per
skill, which skill-lock-check's layout check holds, so the links are allowlisted and never governed. A skill no Spec's
surface claims is allowlisted under ``.agents/skills/**``, as under ``.claude/**`` before the move, and only while one
exists: once every skill folder is claimed, the line matches nothing and spec-surface reports it ``stale-allowlist``
(wave 2 of the BMAD v7 move: the guild's and the stations' initiative tickets now claim every skill folder, so the
line was dropped, and this file's old rule, that the line is always present, contradicted the detector). No line
names a path below a harness link, where git tracks nothing.

The claim half reads the Specs' surfaces through ``pyforge.doctor``'s own reader, which needs PyYAML, so that one test
skips in ``pyforge-ci`` (stdlib-only) and runs in ``scripts-lib-test`` (``pyforge-guild``), where this file is listed in
``tests/scripts/scripts-lib-test.txt``.
"""

from __future__ import annotations

import re
import subprocess
from collections.abc import Iterable
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
ALLOWLIST = REPO_ROOT / "scripts" / "spec_surface_allowlist.txt"
BELOW_A_LINK = re.compile(r"^\.(?:claude|devin)/skills/[^/]+/")


def entries(text: str) -> list[str]:
    return [
        line.split("#", 1)[0].split()[0]
        for line in text.splitlines()
        if line.split("#", 1)[0].strip()
    ]


def below_a_link(patterns: list[str]) -> list[str]:
    return [pattern for pattern in patterns if BELOW_A_LINK.match(pattern)]


SKILLS_LINE = ".agents/skills/**"
SKILLS_ROOT = ".agents/skills/"


def unclaimed_skill_files(
    tracked: Iterable[str], claims: Iterable[re.Pattern[str]]
) -> list[str]:
    """The tracked files under ``.agents/skills/`` that no Spec's surface glob matches, as spec-surface decides it: a
    file is claimed when any Spec's glob matches it, before any allowlist line is read."""
    claims = list(claims)
    return sorted(
        f
        for f in tracked
        if f.startswith(SKILLS_ROOT) and not any(rx.match(f) for rx in claims)
    )


def skills_line_problems(patterns: list[str], unclaimed: list[str]) -> list[str]:
    """The skills line is required only while a skill file is unclaimed. With none, its absence is no problem, and its
    presence is spec-surface's ``stale-allowlist``."""
    if unclaimed and SKILLS_LINE not in patterns:
        return [
            f"{SKILLS_LINE} is not allowlisted, and {len(unclaimed)} skill file(s) no Spec claims need it: {unclaimed[:3]}"
        ]
    return []


def test_the_harness_link_lines_are_allowlisted() -> None:
    assert {".claude/**", ".devin/skills/**"} <= set(
        entries(ALLOWLIST.read_text(encoding="utf-8"))
    )


def test_the_skills_line_is_allowlisted_while_a_skill_file_is_unclaimed() -> None:
    chain = pytest.importorskip("pyforge.doctor.sources.chain")
    specs, unsound = chain._collect_surfaces(REPO_ROOT)
    assert not unsound, (
        f"a Spec's surface could not be read, so what is claimed is unknown: {unsound}"
    )
    tracked = subprocess.run(
        ["git", "ls-files", "-z", "--", SKILLS_ROOT],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split("\0")
    unclaimed = unclaimed_skill_files(
        (f for f in tracked if f), (rx for spec in specs.values() for rx in spec["res"])
    )
    assert (
        skills_line_problems(entries(ALLOWLIST.read_text(encoding="utf-8")), unclaimed)
        == []
    )


_CLAIMS = [
    re.compile(r"^\.agents/skills/claimed-skill/.*$"),
    re.compile(r"^\.agents/skills/[^/]+/SKILL\.md$"),
]


def test_an_unclaimed_skill_file_is_found_and_a_claimed_one_is_not() -> None:
    tracked = [
        ".agents/skills/claimed-skill/scripts/run.py",
        ".agents/skills/other/SKILL.md",
        ".agents/skills/zz-planted/references/notes.md",
        ".claude/skills/zz-planted",
        "docs/unclaimed.md",
    ]
    assert unclaimed_skill_files(tracked, _CLAIMS) == [
        ".agents/skills/zz-planted/references/notes.md"
    ]


def test_a_planted_unclaimed_skill_file_needs_the_line_and_only_then() -> None:
    other = [".claude/**", ".devin/skills/**"]
    planted = [".agents/skills/zz-planted/references/notes.md"]
    assert skills_line_problems(other, planted) != []
    assert skills_line_problems([*other, SKILLS_LINE], planted) == []
    assert skills_line_problems(other, []) == []


def test_no_allowlist_line_names_a_path_below_a_harness_link() -> None:
    assert below_a_link(entries(ALLOWLIST.read_text(encoding="utf-8"))) == []


@pytest.mark.parametrize(
    ("line", "below"),
    [
        (".claude/skills/conda-forge-expert/**   # a planted line", True),
        (".devin/skills/bmad-review/SKILL.md", True),
        (".devin/skills/**   # the links", False),
        (".agents/skills/conda-forge-expert/**", False),
    ],
)
def test_a_planted_line_below_a_harness_link_is_found(line: str, below: bool) -> None:
    assert bool(below_a_link(entries(line))) is below
