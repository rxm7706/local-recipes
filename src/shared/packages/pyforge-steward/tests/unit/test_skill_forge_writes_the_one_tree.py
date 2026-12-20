"""Skill Forge writes its skills into the one real tree (steward Story 164.13).

Since Story 164.9 every skill is a real folder under ``.agents/skills/``, and ``.claude/skills/`` and
``.devin/skills/`` hold only relative links to it. Four tracked files hold Skill Forge's
``skills_output_folder``: v7 setup's ``_bmad/config.toml`` (it keeps an existing ``[modules.skf]`` key,
since it does not install Skill Forge), the pin layer ``_bmad/custom/config.toml`` (the resolver's value
wins over the base file), Skill Forge's own ``_bmad/skf/config.yaml`` (what its skills read when they
write, and what its ``update`` keeps), and the manifest ``_bmad/_config/skf-manifest.yaml`` that its
installer writes from that config. Each names ``.agents/skills``, and all four name the same folder: a
value naming a harness folder would put a real folder where only links belong.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
CANONICAL = ".agents/skills"
HARNESS_FOLDERS = (".claude/skills", ".devin/skills")
KEY = "skills_output_folder"
TOML_FILES = ("_bmad/config.toml", "_bmad/custom/config.toml")
YAML_FILES = ("_bmad/skf/config.yaml", "_bmad/_config/skf-manifest.yaml")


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
    for rel in YAML_FILES:
        values[rel] = (yaml.safe_load((root / rel).read_text(encoding="utf-8")) or {}).get(KEY)
    return values


def test_the_four_files_name_the_one_real_tree() -> None:
    values = _estate_values(REPO_ROOT)

    assert sorted(values) == sorted(TOML_FILES + YAML_FILES)
    assert output_folder_findings(values) == []


def test_a_value_naming_a_harness_folder_is_a_finding() -> None:
    values = {
        "_bmad/config.toml": "{project-root}/.agents/skills",
        "_bmad/custom/config.toml": "{project-root}/.agents/skills",
        "_bmad/skf/config.yaml": ".claude/skills",
        "_bmad/_config/skf-manifest.yaml": ".agents/skills",
    }

    assert output_folder_findings(values) == [
        "_bmad/skf/config.yaml: skills_output_folder '.claude/skills' names a harness folder; "
        "Skill Forge writes the one real tree, .agents/skills",
        "the files that hold skills_output_folder name different folders: .agents/skills, .claude/skills",
    ]


def test_values_that_differ_are_a_finding() -> None:
    values = {
        "_bmad/config.toml": "{project-root}/.agents/skills",
        "_bmad/custom/config.toml": "{project-root}/skills",
        "_bmad/skf/config.yaml": ".agents/skills/",
        "_bmad/_config/skf-manifest.yaml": None,
    }

    assert output_folder_findings(values) == [
        "_bmad/custom/config.toml: skills_output_folder '{project-root}/skills' is not .agents/skills",
        "_bmad/_config/skf-manifest.yaml: holds no skills_output_folder",
        "the files that hold skills_output_folder name different folders: .agents/skills, skills",
    ]
