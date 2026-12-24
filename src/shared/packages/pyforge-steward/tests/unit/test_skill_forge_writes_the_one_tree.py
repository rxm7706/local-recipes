"""Skill Forge writes its skills into the one real tree (steward Story 164.13).

Since Story 164.9 every skill is a real folder under ``.agents/skills/``, and ``.claude/skills/`` and
``.devin/skills/`` hold only relative links to it. Three tracked files hold Skill Forge's
``skills_output_folder`` (Story 173.1; Skill Forge 12 kept two more of its own): v7 setup's
``_bmad/config.toml``, the pin layer ``_bmad/custom/config.toml``, whose value wins, and setup's tracked
answers, ``docs/governance/bmad-setup-answers.toml``, which setup refuses when they differ from
``_bmad/config.toml``. Each names ``.agents/skills``, and all three name the same folder: a value naming a
harness folder would put a real folder where only links belong.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
CANONICAL = ".agents/skills"
HARNESS_FOLDERS = (".claude/skills", ".devin/skills")
KEY = "skills_output_folder"
TOML_FILES = ("_bmad/config.toml", "_bmad/custom/config.toml", "docs/governance/bmad-setup-answers.toml")


def _folder(value: str) -> str:
    """A value as a repo-relative folder: the ``{project-root}/`` prefix and a trailing slash dropped."""
    return value.removeprefix("{project-root}/").rstrip("/")


def output_folder_findings(values: dict[str, str | None]) -> list[str]:
    """One line for each file whose value is missing, names a harness folder or is not the real tree, and one
    when the files name different folders."""
    findings = []
    for path, value in values.items():
        if value is None:
            findings.append(f"{path}: holds no {KEY}")
        elif any(_folder(value) == h or _folder(value).startswith(f"{h}/") for h in HARNESS_FOLDERS):
            findings.append(
                f"{path}: {KEY} {value!r} names a harness folder; Skill Forge writes the one real tree, {CANONICAL}"
            )
        elif _folder(value) != CANONICAL:
            findings.append(f"{path}: {KEY} {value!r} is not {CANONICAL}")
    folders = sorted({_folder(value) for value in values.values() if value is not None})
    if len(folders) > 1:
        findings.append(f"the files that hold {KEY} name different folders: {', '.join(folders)}")
    return findings


def _estate_values(root: Path) -> dict[str, str | None]:
    values: dict[str, str | None] = {}
    for rel in TOML_FILES:
        with (root / rel).open("rb") as handle:
            values[rel] = tomllib.load(handle).get("modules", {}).get("skf", {}).get(KEY)
    return values


def test_the_three_files_name_the_one_real_tree() -> None:
    values = _estate_values(REPO_ROOT)

    assert sorted(values) == sorted(TOML_FILES)
    assert output_folder_findings(values) == []


def test_a_value_naming_a_harness_folder_is_a_finding() -> None:
    values: dict[str, str | None] = {
        "_bmad/config.toml": "{project-root}/.agents/skills",
        "_bmad/custom/config.toml": ".claude/skills",
        "docs/governance/bmad-setup-answers.toml": "{project-root}/.agents/skills",
    }

    assert output_folder_findings(values) == [
        "_bmad/custom/config.toml: skills_output_folder '.claude/skills' names a harness folder; "
        "Skill Forge writes the one real tree, .agents/skills",
        "the files that hold skills_output_folder name different folders: .agents/skills, .claude/skills",
    ]


def test_values_that_differ_are_a_finding() -> None:
    values = {
        "_bmad/config.toml": "{project-root}/.agents/skills/",
        "_bmad/custom/config.toml": "{project-root}/skills",
        "docs/governance/bmad-setup-answers.toml": None,
    }

    assert output_folder_findings(values) == [
        "_bmad/custom/config.toml: skills_output_folder '{project-root}/skills' is not .agents/skills",
        "docs/governance/bmad-setup-answers.toml: holds no skills_output_folder",
        "the files that hold skills_output_folder name different folders: .agents/skills, skills",
    ]
