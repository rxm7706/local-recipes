"""Marshal Story 139.17 (MARSHL-CAP-201, MARSHL-CAP-278): the seed model follows the planning store.

A station is selected by ``BMAD_ACTIVE_PROJECT`` alone. The packaged manifest lists no suite member outside the active
set (rulings (aq) and (ar); the module template by the text under ruling (h)), and its never-write set names the
planning store. The packaged templates state the tiers and the one-store rule.

Marshal Story 142.3 (MARSHL-CAP-313): a template that says where a story's status sits names the result file a v7.3.0
build writes beside the plan, the skill that turns a Dream into its spec is one the floored release installs, and the
Dream-first section claims no watch over ``docs/dreams/`` that marshal has not.
"""

from __future__ import annotations

import re
from importlib import resources
from pathlib import Path

import pytest
from pyforge.core.roster import STATIONS

from pyforge.marshal.seed.fs import NeverWrite, never_write_match
from pyforge.marshal.seed.model.manifest import ArtifactClass, load_manifest

# Operator rulings 2026-12-07 (aq) 'All four leave (Recommended)' and (ar) 'Leave the suite (Recommended)'; the module
# template's removal was ruled on 2026-12-06 (the text under ruling (h)). `mybmad-dashboard` was never in the manifest.
_LEFT_THE_SUITE = frozenset(
    {
        "bmad-builder",
        "bmad-creative-intelligence-suite",
        "bmad-dashboard",
        "bmad-labs-skills",
        "bmad-utility-skills",
        "bmad-module-template",
    }
)

_TEMPLATES = resources.files("pyforge.marshal.seed.templates") / "files"
_INSTRUCTION_TEMPLATES = (
    "tiers.md.j2",
    "dream-first-workflow.md.j2",
    "portability-contract.md.j2",
    "bmad-multiproject.md.j2",
)


@pytest.fixture(scope="module")
def manifest():
    manifest_ref = resources.files("pyforge.marshal.seed.templates") / "manifest.yaml"
    with resources.as_file(manifest_ref) as manifest_path:
        return load_manifest(manifest_path)


def _template(name: str) -> str:
    return (_TEMPLATES / name).read_text(encoding="utf-8")


def test_the_manifest_lists_no_member_that_left_the_suite(manifest):
    referenced = {entry.id for entry in manifest.entries if entry.artifact_class is ArtifactClass.REFERENCED}
    assert not referenced & _LEFT_THE_SUITE
    for entry in manifest.entries:
        for member in _LEFT_THE_SUITE:
            assert member not in entry.rationale, f"{entry.id}'s rationale names {member!r}"


def test_the_manifest_floors_bmad_at_the_release_the_module_set_installs(manifest):
    """`docs/governance/bmad-module-set.toml` installs BMAD-METHOD's modules at v7.3.0 (operator ruling 2026-12-22);
    the installer package is conda-forge 7.3.0 (operator 2026-12-23). Both floors match `pixi.toml`, capped below 8."""
    pins = {entry.id: entry.pin for entry in manifest.entries if entry.artifact_class is ArtifactClass.REFERENCED}
    assert pins["bmad-method"] == ">=7.3.0,<8"
    assert pins["bmad-installed-skills"] == ">=7.3.0,<8"


def test_the_never_write_set_names_the_v7_store_and_keeps_tier_3(manifest):
    assert "**/implementation-artifacts/**" in manifest.never_write
    for pattern in ("_bmad-output/program-*/**", "_bmad-output/initiative-*/**", "_bmad-output/backlog/**"):
        assert pattern in manifest.never_write


@pytest.mark.parametrize(
    ("relative", "refused"),
    [
        ("_bmad-output/program-demo/tickets/tickets.toml", True),
        ("_bmad-output/program-demo/tickets/initiative-demo/initiative-demo.md", True),
        ("_bmad-output/initiative-demo/tickets/tickets.toml", True),
        ("_bmad-output/backlog/story-a-plan.md", True),
        ("_bmad-output/projects/demo/implementation-artifacts/run.json", True),
        ("_bmad-output/PROJECTS.md", False),
        ("_bmad-output/projects/demo/.bmad-config.toml", False),
    ],
)
def test_the_seed_never_writes_into_the_v7_store(manifest, tmp_path: Path, relative: str, refused: bool):
    never_write = NeverWrite(manifest.never_write)
    hit = never_write_match(tmp_path / relative, repo_root=tmp_path, never_write=never_write)
    assert (hit is not None) is refused, f"{relative}: {hit!r}"


def test_the_tiers_template_names_the_v7_store_and_keeps_tier_3():
    text = _template("tiers.md.j2")
    assert "_bmad-output/program-<program>/" in text
    assert "tickets.toml" in text
    assert "_bmad-output/projects/<slug>/implementation-artifacts/" in text


def test_the_multiproject_template_selects_a_project_by_the_environment_alone():
    text = _template("bmad-multiproject.md.j2")
    assert "BMAD_ACTIVE_PROJECT" in text
    assert "initiative-<slug>" in text
    assert "core.active_initiative" in text


def test_the_dream_first_template_names_the_initiative_as_the_spec():
    text = _template("dream-first-workflow.md.j2")
    assert "initiative-<slug>.md" in text
    assert "_bmad-output/program-<program>/" in text
    assert "built" in text


@pytest.mark.parametrize("name", ["tiers.md.j2", "dream-first-workflow.md.j2"])
def test_a_template_that_names_the_plan_names_the_result_file_beside_it(name: str):
    text = " ".join(_template(name).split())
    assert (
        "its plan (`story-<slug>-plan.md`) where it has one, else in its result file (`story-<slug>-result.md`)" in text
    )


def test_no_template_names_a_station_the_seeded_repository_has_not():
    others = "|".join(name for name in STATIONS if name != "marshal")
    files = [entry for entry in _TEMPLATES.iterdir() if entry.name.endswith(".j2")]
    assert files
    found = {entry.name: re.findall(rf"(?i)\b(?:{others})\b", entry.read_text(encoding="utf-8")) for entry in files}
    assert {name: names for name, names in found.items() if names} == {}


def test_the_dream_first_template_says_what_marshal_runs_and_who_writes_the_spec():
    text = " ".join(_template("dream-first-workflow.md.j2").split())
    assert "`bmad-agent-po`" in text
    assert "`marshal factory dispatch`" in text
    assert "watch `docs/dreams/`" not in text


def test_the_model_ignores_template_follows_the_store():
    text = _template("model-ignores.gitignore.j2")
    lines = text.splitlines()
    rules = [line.strip() for line in lines if line.strip() and not line.lstrip().startswith("#")]
    # The store is named as committed work.
    assert "`_bmad-output/program-*/`" in text
    # Tier 3 stays (operator ruling 2026-12-07 (ae)): the real folder and the same path as a link.
    assert "_bmad-output/projects/*/implementation-artifacts/" in rules
    assert "_bmad-output/projects/*/implementation-artifacts" in rules
    # The top-level link `marshal init` writes into a loop home.
    assert "_bmad-output/implementation-artifacts" in rules


def test_the_model_badge_template_names_the_store_a_seeded_repository_holds():
    text = _template("model-badge.md.j2")
    assert "_bmad-output/program-<program>/" in text
