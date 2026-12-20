"""The one real skill tree Doctor's readers take their skills from (Story 83.14, DOCTOR-CAP-84).

Every skill is a real folder under ``.agents/skills/``; ``.claude/skills/`` and ``.devin/skills/`` hold only relative
links to it (steward Story 164.9, operator ruling 2026-12-07 (bd): 'One real tree for everything'). Git matches no path
below a link, and ``Path.rglob``, ``os.walk`` and a ``**`` glob do not enter one, so a reader names the real folder.
``tests/meta/test_no_reader_reaches_a_skill_through_a_harness_folder.py`` holds that no reader of Doctor's spells a harness
folder.
"""

from __future__ import annotations

from pathlib import Path

__all__ = ("SKILLS_ROOT", "SKILLS_ROOT_REL")

#: The real skill tree, relative to a checkout root.
SKILLS_ROOT = Path(".agents") / "skills"
#: The same, as the ``/``-separated text a finding or a ``sources:`` entry writes.
SKILLS_ROOT_REL = SKILLS_ROOT.as_posix()
