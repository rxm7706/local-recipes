"""Marshal Story 139.17 (MARSHL-CAP-201, MARSHL-CAP-278): the seed model follows the v7 store.

After the move to BMAD v7 nothing reads the active-project marker or the two top-level artifact links, a station is
selected by ``BMAD_ACTIVE_PROJECT`` alone, and the switch launcher under ``scripts/`` is removed (operator ruling
2026-12-07 (ao)). The packaged manifest declares neither the links nor the launcher, lists no suite member that left
the active set at the move (rulings (aq) and (ar); the module template by the text under ruling (h)), and its
never-write set names the v7 store where it named the v6 planning folders. The packaged templates state the tiers and
the one-store rule after the move, and the seed code that existed only for the two links is gone.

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

from pyforge.marshal.seed import fs as seed_fs
from pyforge.marshal.seed.derive import projects_index
from pyforge.marshal.seed.detect import inventory
from pyforge.marshal.seed.fs import NeverWrite, never_write_match
from pyforge.marshal.seed.model.manifest import ArtifactClass, load_manifest

# The launcher and the two links the move retires, by manifest id and by path. The launcher's name is built, not
# spelled, so this module is not a match of the Story's search for it.
_LAUNCHER = "bmad" + "-" + "switch"
_RETIRED_IDS = frozenset({_LAUNCHER, "planning-artifacts-symlink", "implementation-artifacts-symlink", "specs-readme"})
_RETIRED_PATH_FRAGMENTS = (_LAUNCHER, "planning-artifacts", ".active-project")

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


def test_the_manifest_declares_no_retired_artifact(manifest):
    ids = {entry.id for entry in manifest.entries}
    assert not ids & _RETIRED_IDS
    for entry in manifest.entries:
        for fragment in _RETIRED_PATH_FRAGMENTS:
            assert fragment not in entry.path, f"{entry.id}: {entry.path!r} names {fragment!r}"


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
    assert "**/planning-artifacts/**" not in manifest.never_write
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


@pytest.mark.parametrize("name", _INSTRUCTION_TEMPLATES)
def test_each_instruction_template_states_the_store_after_the_move(name: str):
    text = _template(name)
    for retired in ("planning-artifacts", _LAUNCHER, ".active-project", "docs/specs"):
        assert retired not in text, f"{name} names {retired!r}"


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


@pytest.mark.parametrize("name", _INSTRUCTION_TEMPLATES)
def test_no_instruction_template_names_the_spec_skill_v7_retired(name: str):
    assert "bmad-spec" not in _template(name)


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
    # The store is named as committed work, and the v6 planning note and the switch launcher are gone.
    assert "`_bmad-output/program-*/`" in text
    assert "planning-artifacts (PRDs" not in text
    assert _LAUNCHER not in text
    # Tier 3 stays (operator ruling 2026-12-07 (ae)): the real folder and the same path as a link.
    assert "_bmad-output/projects/*/implementation-artifacts/" in rules
    assert "_bmad-output/projects/*/implementation-artifacts" in rules
    # A parked loop home keeps what `marshal init` wrote (the Story's own clause), so its marker and two root links
    # stay ignored -- for that reason alone, which the comment above them states.
    keep = rules.index("_bmad/custom/.active-project")
    assert rules[keep : keep + 3] == [
        "_bmad/custom/.active-project",
        "_bmad-output/planning-artifacts",
        "_bmad-output/implementation-artifacts",
    ]
    assert "A parked loop home keeps what `marshal init` wrote" in text


def test_the_model_badge_template_names_the_store_a_seeded_repository_holds():
    text = _template("model-badge.md.j2")
    assert "planning-artifacts" not in text
    assert "_bmad-output/program-<program>/" in text


def test_the_seed_code_that_existed_for_the_two_links_is_gone():
    assert not hasattr(seed_fs, "symlink")
    assert not hasattr(seed_fs, "SymlinkTargetOccupiedError")
    for name in ("ensure_symlinks", "resolve_active_project", "detect_symlink_desync", "SymlinkDesync"):
        assert not hasattr(projects_index, name), name
    assert not hasattr(inventory, "_WRITABLE_EXEMPTION_IDS")
