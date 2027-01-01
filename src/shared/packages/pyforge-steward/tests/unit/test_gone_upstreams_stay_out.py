"""Steward Story 249.1: nothing the estate installs or builds comes from a BMAD repository that is archived or gone.

Operator ruling of 2027-01-01: "we should stop using the repositories that have been archived or gone". The test reads the
live lock, module set, suite list and roster, so it is a live-tree test. It reads no network: a repository is on the list
below because somebody read its state on the date beside it.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml

from pyforge.steward.suite import BASELINE_2026_08_22, SUITE_PACKAGES

pytestmark = pytest.mark.live_tree

#: Read with `gh api repos/<name>` on 2027-01-01: the first two answer `"archived": true`, the other four 404.
_GONE = (
    "bmad-code-org/bmad-builder",
    "bmad-code-org/bmad-method-wds-expansion",
    "bmad-code-org/bmad-method-ui",
    "bmad-code-org/bmad-module-template",
    "bmad-code-org/bmad-utility-skills",
    "elvince/bmad-dashboard-extension",
)
#: The seven packages that came from the six: `bmad-method-ui` held two.
_PACKAGES = {
    "bmad-builder",
    "bmad-dashboard",
    "bmad-dashboard-extension",
    "bmad-method-wds-expansion",
    "bmad-module-template",
    "bmad-utility-skills",
    "mybmad-dashboard",
}
_SKILL_FOLDERS = (".agents/skills", ".claude/skills", ".devin/skills")


def _root() -> Path:
    for ancestor in Path(__file__).resolve().parents:
        if (ancestor / "skills-lock.json").is_file():
            return ancestor
    raise AssertionError("no ancestor of this test file holds skills-lock.json")


def _named(text: str) -> list[str]:
    """The gone repositories the text names, as whole names."""
    return [repo for repo in _GONE if re.search(rf"{re.escape(repo)}(?![\w-])", text)]


@pytest.mark.parametrize(
    "path", ["skills-lock.json", "docs/governance/bmad-module-set.toml", "recipes/bmad-suite/recipe.yaml"]
)
def test_no_source_the_estate_installs_from_is_gone(path: str) -> None:
    assert _named((_root() / path).read_text(encoding="utf-8")) == []


def test_the_suite_lists_no_package_whose_repository_is_gone() -> None:
    manifest = yaml.safe_load((_root() / "recipes/bmad-suite/suite-members.yaml").read_text(encoding="utf-8"))
    assert _PACKAGES.isdisjoint(member["name"] for member in manifest["members"])
    assert _named(json.dumps(manifest)) == []


def test_the_roster_probes_no_repository_that_is_gone() -> None:
    assert [pkg.name for pkg in SUITE_PACKAGES if pkg.github_repo in _GONE] == []
    assert _PACKAGES.isdisjoint(pkg.name for pkg in SUITE_PACKAGES)
    assert _PACKAGES.isdisjoint(BASELINE_2026_08_22)


def test_every_bmad_os_skill_on_disk_is_the_estates_own() -> None:
    """The ten skills of `bmad-utility-skills` shared one prefix; `bmad-os-docs-audit` is the estate's own."""
    root = _root()
    for folder in _SKILL_FOLDERS:
        found = sorted(entry.name for entry in (root / folder).iterdir() if entry.name.startswith("bmad-os-"))
        assert found == ["bmad-os-docs-audit"], folder


def test_no_persona_sends_a_reader_to_a_bmad_os_skill_that_is_not_on_disk() -> None:
    skills = _root() / ".agents/skills"
    personas = sorted(skills.glob("bmad-agent-*/SKILL.md"))
    assert personas
    dead = {
        (persona.parent.name, name)
        for persona in personas
        for name in re.findall(r"bmad-os-[a-z-]*[a-z]", persona.read_text(encoding="utf-8"))
        if not (skills / name / "SKILL.md").is_file()
    }
    assert dead == set()


def test_a_gone_repository_is_named_whole() -> None:
    """The reader of names is no prefix match: a live repository whose name begins with a gone one is not reported."""
    assert _named("https://github.com/bmad-code-org/bmad-builder.git") == ["bmad-code-org/bmad-builder"]
    assert _named("bmad-code-org/bmad-builder-next") == []
