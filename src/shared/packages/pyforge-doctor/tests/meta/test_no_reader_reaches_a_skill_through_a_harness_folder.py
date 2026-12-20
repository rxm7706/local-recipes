"""Doctor Story 83.14 (DOCTOR-CAP-84, DOCTOR-CAP-17, DOCTOR-CAP-11, DOCTOR-CAP-62): no reader of Doctor's reads a skill through
a harness folder.

Since steward Story 164.9 the one real skill tree is ``.agents/skills/`` and ``.claude/skills/`` (like
``.devin/skills/``) holds only relative links to it (operator ruling 2026-12-07 (bd): 'One real tree for everything').
Git matches no path below a link, and ``rglob``, ``os.walk`` and a ``**`` glob do not enter one, so a reader that names
the harness folder sees nothing, or reports a path no tool can date. Doctor's readers take the real root from one
constant (``pyforge.doctor.skill_tree.SKILLS_ROOT``).

This guard reads what the retired-planning-path guard of Story 83.1 reads (its ``_live_files``: the package's ``src/`` and the
scripts its ``SCRIPTS`` names: the ones the Spec governs or Doctor's Stories built) and names, by file and line, a string constant or
a path join that spells a skill under a harness folder, using the repository guard's reading of one (steward Story 165.4,
``scripts/v6_planning_path_check.py``): ``".claude/skills"``, ``Path(".claude") / "skills"``, ``(".claude", "skills")``.
A docstring and a comment read nothing, so they are not judged; Story 83.14 brought them to the real path all the same.
It has no baseline and no exemption: ``scripts/bmad_drift_check.py``, whose skill root Story 83.14 names as steward Story
165.11's, holds no harness path on the tree this was built on, so it is read like the rest.

The module carries ``live_tree``: it reads the scripts outside the package.
"""

from __future__ import annotations

import importlib.util
import sys
from collections.abc import Mapping
from pathlib import Path
from types import ModuleType

import pytest

pytestmark = pytest.mark.live_tree

_PACKAGE_DIR = Path(__file__).resolve().parents[2]
REPO_ROOT = _PACKAGE_DIR.parents[3]
_KIND = "skill path under a harness folder"
#: The harness folder's name, held in a name so that this file spells no skill path of its own (the repository guard reads
#: a string constant whole; a part held in a name, or an f-string placeholder, it does not).
_H = "claude"


def _load(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None, path
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


_GUARD = _load("doctor_v6_planning_path_check", REPO_ROOT / "scripts" / "v6_planning_path_check.py")
_SCOPE = _load(
    "doctor_retired_planning_path_scope", Path(__file__).with_name("test_no_source_reads_a_retired_planning_path.py")
)


def harness_reads(rel: str, text: str) -> list[int]:
    """The lines of ``text`` (a Python file at ``rel``) that spell a skill under a harness folder."""
    return [finding.line for finding in _GUARD.python_findings(rel, text) if finding.what == _KIND]


def offenders(files: Mapping[str, Path]) -> dict[str, list[int]]:
    """Each file of ``files`` (relative path to file) that holds a harness skill path, with the lines."""
    found: dict[str, list[int]] = {}
    for rel, path in sorted(files.items()):
        lines = harness_reads(rel, path.read_text(encoding="utf-8"))
        if lines:
            found[rel] = lines
    return found


def judge(found: Mapping[str, list[int]]) -> list[str]:
    """One line per offender, ``path:line``."""
    return [
        f"{rel}:{line}: a skill is read through a harness folder; use pyforge.doctor.skill_tree.SKILLS_ROOT"
        for rel, hits in found.items()
        for line in hits
    ]


def test_no_reader_of_doctors_reaches_a_skill_through_a_harness_folder() -> None:
    files = _SCOPE._live_files()
    findings = judge(offenders(files))
    assert not findings, "\n".join(findings)


def test_the_scope_holds_the_package_and_its_scripts() -> None:
    files = _SCOPE._live_files()
    assert "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py" in files
    assert "scripts/docs_skills_catalog.py" in files


# -- planted text ----------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "line",
    [
        f'ROOT = ".{_H}/skills"',
        'skills = target / ".claude" / "skills" / name',
        'skills = Path(".claude") / "skills"',
        'parts = (".claude", "skills", name)',
        'skills = target / ".devin" / "skills"',
        f'x = f".{_H}/skills/{{name}}/SKILL.md"',
    ],
)
def test_a_planted_harness_skill_path_fails_naming_the_line(tmp_path: Path, line: str) -> None:
    planted = tmp_path / "source.py"
    planted.write_text(f"import pathlib\n\n{line}\n", encoding="utf-8")

    assert offenders({"src/planted.py": planted}) == {"src/planted.py": [3]}
    (message,) = judge(offenders({"src/planted.py": planted}))
    assert message.startswith("src/planted.py:3:")


@pytest.mark.parametrize(
    "text",
    [
        'ROOT = ".agents/skills"\n',
        'skills = target / ".agents" / "skills" / name\n',
        f'"""Reads .{_H}/skills/x through a link."""\nx = 1\n',
        f"x = 1  # .{_H}/skills/x\n",
        'tools = target / ".claude" / "tools" / "server.py"\n',
    ],
)
def test_the_real_root_a_docstring_a_comment_and_another_claude_folder_pass(tmp_path: Path, text: str) -> None:
    planted = tmp_path / "source.py"
    planted.write_text(text, encoding="utf-8")

    assert offenders({"src/planted.py": planted}) == {}
