"""Story 18.2: herald's routing note for a release's operational record.

The note once sent the changelog and the posts to two skills of `bmad-utility-skills`. Upstream deleted that repository, so
the two left the estate (steward Story 249.1). What herald itself does is unchanged: it files the record through its own
`notice` and `success` grammar, and whoever runs the release writes the prose.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

# Story 52.1 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

PERSONA_SKILL_MD = ".agents/skills/bmad-agent-herald/SKILL.md"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _routing_section(text: str) -> str:
    pattern = r"(?ms)^## Utility skill routing \(AD-2\)\s*\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, text)
    if not match:
        raise AssertionError("persona SKILL.md has no 'Utility skill routing (AD-2)' section")
    return match.group(1)


def test_the_routing_section_names_the_filing_grammar():
    section = _routing_section((_repo_root() / PERSONA_SKILL_MD).read_text(encoding="utf-8"))
    for token in ("pyforge herald notice author", "--type <deprecation|fix|eol>", "pyforge herald success create"):
        assert token in section, token
    assert "this persona writes no file directly" in " ".join(section.split())


def test_the_routing_section_names_no_skill_that_is_not_on_disk():
    """A reader the section sends to a skill finds it: every code span that names a `bmad-os-*` skill is a folder."""
    root = _repo_root()
    section = _routing_section((root / PERSONA_SKILL_MD).read_text(encoding="utf-8"))
    named = re.findall(r"`(bmad-os-[a-z-]+)`", section)
    assert [name for name in named if not (root / ".agents/skills" / name / "SKILL.md").is_file()] == []
