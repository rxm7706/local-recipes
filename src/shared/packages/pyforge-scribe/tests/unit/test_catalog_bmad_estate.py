"""Stories 24.1, 25.2 and 44.3 / SCRIBE-CAP-32 -- the derived BMAD-estate catalog.

Fixture-driven and offline: a miniature repo tree under ``tmp_path`` carries every source the generator reads --
the skills lock, the module records (``bmod.toml``) beside the skills in the one real tree, Skill Forge's record of
its install, the suite roster, steward's adoption register, the pins, the harness range and the release cadence --
so the tests prove the readers, the disagreement rendering, the structured digests and the CLI exit codes without
touching the live tree or the network.

Story 44.3 moved the installed picture off the v6 manifest and help table: the modules, their versions and their
skills come from the records, each skill's source, ref and content hash from the lock, a skill's phase from its own
record, and the skills from every git-listed ``SKILL.md`` under ``.agents/skills/``. A record with ``[bmod]`` and no
``skills`` key is a module whose one skill is the folder that holds it (upstream's ``member_names``); a record folder
that is not one of its module's skills is the module's record, never a skill.
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

import pytest
from typer.testing import CliRunner

from pyforge.scribe import catalog
from pyforge.scribe.cli import app

_GIT_MISSING = shutil.which("git") is None

runner = CliRunner()

_BMAD_METHOD = "bmad-code-org/BMAD-METHOD"
_TEA_REPO = "bmad-code-org/bmad-method-test-architecture-enterprise"
_LOOP_REPO = "bmad-code-org/bmad-loop"
_UTILITY_REPO = "bmad-code-org/bmad-utility-skills"
_LABS_REPO = "bmad-labs/skills"
_UTILITY_COMMIT = "904e694573afcb76d554277f5137e94d578e5136"
_LABS_COMMIT = "81fe19ede7ad5c40191267fe455248eed0a06f97"

# skill folder -> (lock source, lock ref)
_LOCKED: dict[str, tuple[str, str]] = {
    "bmad": (_BMAD_METHOD, "v7.2.1"),
    "bmad-review": (_BMAD_METHOD, "v7.2.1"),
    "bmod-core-tools": (_BMAD_METHOD, "v7.2.1"),
    "bmad-agent-dev": (_BMAD_METHOD, "v7.2.1"),
    "bmad-build": (_BMAD_METHOD, "v7.2.1"),
    "bmod-method": (_BMAD_METHOD, "v7.2.1"),
    "bmad-creative-agent-director": (_BMAD_METHOD, "v7.2.1"),
    "bmad-tea": (_TEA_REPO, "v4.10.3"),
    "bmod-tea": (_TEA_REPO, "v4.10.3"),
    "bmad-loop-setup": (_LOOP_REPO, "v0.13.2"),
    "bmad-os-changelog": (_UTILITY_REPO, _UTILITY_COMMIT),
    "mcp-builder": (_LABS_REPO, _LABS_COMMIT),
}


def _hash(name: str) -> str:
    return hashlib.sha256(name.encode("utf-8")).hexdigest()


def _lock_text(locked: dict[str, tuple[str, str]]) -> str:
    skills = {
        name: {
            "source": source,
            "ref": ref,
            "commit": ref if len(ref) == 40 else "5b9138e610fb5f9d16e302b4be3f5f031f440864",
            "sourceType": "github",
            "skillPath": f"skills/{name}/SKILL.md",
            "computedHash": _hash(name),
        }
        for name, (source, ref) in locked.items()
    }
    return json.dumps({"version": 2, "skills": skills}, indent=2) + "\n"


# skill folder -> its bmod.toml
_RECORDS: dict[str, str] = {
    "bmod-core-tools": (
        '[bmod]\ncode = "core-tools"\nversion = "7.2.1"\n'
        'update_source = "github:bmad-code-org/BMAD-METHOD/skills/core-tools"\n'
        'skills = ["bmad", "bmad-review"]\nrequired_skills = ["bmad"]\n'
    ),
    "bmad": (
        '[skill]\nbmod = "bmod-core-tools"\nsource = "github:bmad-code-org/BMAD-METHOD/skills/core-tools"\n\n'
        '[skill.help]\nphase = "anytime"\nwhen = "Ask the BMad Agent"\n'
    ),
    "bmad-review": (
        '[skill]\nbmod = "bmod-core-tools"\nsource = "github:bmad-code-org/BMAD-METHOD/skills/core-tools"\n\n'
        '[skill.help]\nphase = "anytime"\n'
    ),
    "bmod-method": (
        '[bmod]\ncode = "method"\nversion = "7.2.1"\n'
        'update_source = "github:bmad-code-org/BMAD-METHOD/skills/method"\n'
        'skills = ["bmad-agent-dev", "bmad-build"]\n'
    ),
    "bmad-agent-dev": (
        '[skill]\nbmod = "bmod-method"\nsource = "github:bmad-code-org/BMAD-METHOD/skills/method"\n\n'
        '[skill.help]\npersona = "Amelia, Developer"\nphase = "implement"\n'
    ),
    "bmad-build": (
        '[skill]\nbmod = "bmod-method"\nsource = "github:bmad-code-org/BMAD-METHOD/skills/method"\n\n'
        '[skill.help]\nphase = "implement"\nafter = ["bmad-agent-po", "bmad-agent-architect"]\n'
    ),
    "bmad-creative-agent-director": (
        '[bmod]\ncode = "creative"\nversion = "7.2.1"\n'
        'update_source = "github:bmad-code-org/BMAD-METHOD/skills/creative"\n'
        'required_skills = [{ skill = "bmad", version = "7.0.0" }]\n\n'
        '[skill]\nrecommended_skills = ["bmad-brainstorming"]\n\n[skill.help]\nphase = "anytime"\n'
    ),
    "bmod-tea": (
        '# Everything true of the whole tea module.\n\n[bmod]\ncode = "tea"\nversion = "4.10.3"\n'
        'update_source = "github:bmad-code-org/bmad-method-test-architecture-enterprise/skills"\n'
        'skills = ["bmad-tea"]\n'
    ),
    "bmad-tea": (
        '[skill]\nbmod = "bmod-tea"\nsource = "github:bmad-code-org/bmad-method-test-architecture-enterprise/skills"\n'
    ),
}

_SKF_RECORD = """# SKF Installation Manifest - Generated by installer
# Do not edit manually
version: 12.0.0
installed_at: '2026-12-06T14:08:43.941Z'
action: update
module: skf
skf_folder: _bmad/skf
ides:
  - other
files:
  skf:
    - _bmad/skf/VERSION
    - _bmad/skf/skf-forger/SKILL.md
    - _bmad/skf/skf-forger/scripts/forge-status.py
    - _bmad/skf/shared/data/ide-context-files.json
  sidecar:
    - _bmad/_memory/forger-sidecar/forge-tier.yaml
"""

_MEMBERS = """# Canonical bmad-suite population
members:
  # --- Active ---
  - name: bmad-method
    description: '"Build More Architect Dreams" - Agile Ai Driven Development.'
    urls:
      - https://github.com/bmad-code-org/BMAD-METHOD
      - https://docs.bmad-method.org/
  - name: bmad-method-test-architecture-enterprise
    description: TEA (Murat).
    urls:
      - https://github.com/bmad-code-org/bmad-method-test-architecture-enterprise
    notes: tag-sourced
  - name: bmad-loop
    description: Deterministic ralph-loop orchestrator.
    urls:
      - https://github.com/bmad-code-org/bmad-loop#readme
  - name: bmad-method-wds-expansion
    deprecated: true
    notes: upstream deprecated
"""

_REGISTER = """# Adoption register

## 1. Members

| # | Member (version) | Install class | Wired 2026-09-06 | Verdict | Wielder | Provisioning path | Hazards | Status / story |
|---|---|---|---|---|---|---|---|---|
| 1 | `bmad-method` 7.2.1 | installer-tree | present | wield (substrate) | all stations | steward Epic 14 | none | 30.1 |
| 2 | `bmad-loop` 0.11.1 @abc1234 | runner-home | provisionable | wield | marshal (wrap, never absorb) | `steward provision --runner bmad-loop` | npm-invisible | 30.4 |
| 6 | `bmad-method-test-architecture-enterprise` 1.24.0 | module | unwired | wield — full adoption | marshal, warden | `steward provision --module tea` | none | 46.3 |

## 2. Skill routing (CAP-3) — one wielding station per adopted skill

| Skill | Source member | Wielding station | Where the routing note lives | Story |
|---|---|---|---|---|
| `bmad-os-changelog` | utility-skills | herald | `bmad-agent-herald` | herald 18.2 |

## 3. Posture changes
"""

_CADENCE = """# Release cadence

## Trigger

## Steps (owner → verb → gate)

1. **Doctor — detect.** `bmad-method-version-drift-check`.

   **Verified pass (7.2.1, 2026-12-11):** owner **doctor** | exit **0**.

2. **Steward — catalog.** Author the release catalog.
"""

_HARNESS = '''"""marshal harness."""

HARNESS_VERSION_RANGE_TEXT = ">=0.11.0,<0.13"
'''

_PIXI = """[workspace]
name = "fixture"

[dependencies]
bmad-method = ">=7.2.1"

[feature.guild.dependencies]
bmad-method-test-architecture-enterprise = ">=1.26.0"
bmad-loop = { version = ">=0.12.0", channel = "conda-forge" }

[feature.guild.tasks.bmad-drift-check]
cmd = "python -m pyforge.doctor.sources bmad-drift"

[feature.guild.tasks]
bmad-oops = "echo not-a-pin"

[environments]
bmad-ui = { features = ["bmad-ui"], no-default-feature = true }
"""

_MODULE_SKILLS = ("bmad", "bmad-review", "bmad-agent-dev", "bmad-build", "bmad-creative-agent-director", "bmad-tea")
_RECORD_FOLDERS = ("bmod-core-tools", "bmod-method", "bmod-tea")


def _skill(root: Path, name: str, description: str, *, nested: bool = False) -> None:
    if nested:
        target = root / catalog.SKILLS_RELPATH / name / "active" / name
    else:
        target = root / catalog.SKILLS_RELPATH / name
    target.mkdir(parents=True)
    (target / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n# {name}\n", encoding="utf-8"
    )


def _record(root: Path, folder: str, text: str) -> Path:
    path = root / catalog.SKILLS_RELPATH / folder / catalog.RECORD_NAME
    path.write_text(text, encoding="utf-8")
    return path


def _write(root: Path, rel: Path, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture
def estate_root(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    for rel, text in (
        (catalog.LOCK_RELPATH, _lock_text(_LOCKED)),
        (catalog.SKF_RECORD_RELPATH, _SKF_RECORD),
        (catalog.SUITE_MEMBERS_RELPATH, _MEMBERS),
        (catalog.REGISTER_RELPATH, _REGISTER),
        (catalog.CADENCE_RELPATH, _CADENCE),
        (catalog.HARNESS_RELPATH, _HARNESS),
        (catalog.PIXI_RELPATH, _PIXI),
    ):
        _write(root, rel, text)
    for folder in _RECORD_FOLDERS:
        _skill(root, folder, "Required bmod metadata. Never invoke as a skill.")
    _skill(root, "bmad", "The BMad Agent.")
    _skill(root, "bmad-review", "Runs review lenses.")
    _skill(root, "bmad-agent-dev", "Amelia, the developer.")
    _skill(root, "bmad-build", '"Turns work into reviewed code."')
    _skill(root, "bmad-creative-agent-director", "Clio, the Creative Director.")
    _skill(root, "bmad-tea", "Murat, the test architect.")
    _skill(root, "bmad-loop-setup", "Set up a bmad-loop run.")
    _skill(root, "bmad-os-changelog", "Draft the changelog.")
    _skill(root, "mcp-builder", "Build an MCP server.")
    _skill(root, "skf-forger", "Forge a skill.")
    _skill(root, "conda-forge-expert", "|\n  Autonomous conda-forge packaging agent.\n  Second line.")
    _skill(root, "pyforge-steward", "Steward station skill.", nested=True)
    _skill(root, "bmad-sprint-ledger-query", "'Query the estate''s sprint ledgers.'")
    for folder, text in _RECORDS.items():
        _record(root, folder, text)
    (root / catalog.SKILLS_RELPATH / "shared").mkdir()
    recipe = root / catalog.RECIPES_RELPATH / "bmad-method" / "recipe.yaml"
    recipe.parent.mkdir(parents=True)
    recipe.write_text('context:\n  name: bmad-method\n  version: "7.2.1"\n', encoding="utf-8")
    return root


def _by_name(estate: catalog.Estate) -> dict[str, catalog.Skill]:
    return {skill.name: skill for skill in estate.skills}


def _skill_rows(text: str) -> list[str]:
    """The skill name of every row of every table in § 2 (Skills by owner)."""
    section = text.split("## 2. ", 1)[1].split("\n## 3. ", 1)[0]
    return re.findall(r"^\| `([^`]+)` \|", section, re.MULTILINE)


# --- Story 44.3: the modules, their versions and their skills come from the records and the lock ------------------


def test_derive_reads_the_modules_from_their_records_and_the_ref_from_the_lock(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    modules = {module.code: module for module in estate.modules}
    assert list(modules) == ["core-tools", "creative", "method", "tea"]
    assert modules["core-tools"].version == "7.2.1"
    assert modules["core-tools"].record == "bmod-core-tools"
    assert modules["core-tools"].listed == ("bmad", "bmad-review")
    assert modules["core-tools"].members == ("bmad", "bmad-review")
    assert modules["core-tools"].update_source == "github:bmad-code-org/BMAD-METHOD/skills/core-tools"
    assert modules["core-tools"].refs == ("v7.2.1",)
    assert modules["tea"].version == "4.10.3"
    assert modules["tea"].refs == ("v4.10.3",)
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "| `core-tools` | 7.2.1 | `bmod-core-tools` |" in text
    assert "| `tea` | 4.10.3 | `bmod-tea` |" in text
    assert "`v4.10.3`" in text and "`v7.2.1`" in text


def test_a_record_with_no_skills_key_is_a_module_whose_one_skill_is_its_own_folder(estate_root: Path) -> None:
    """Upstream 7.2.1 reads `skills` as optional; its `member_names` falls back to the record's own folder."""
    estate = catalog.derive(estate_root)
    creative = next(module for module in estate.modules if module.code == "creative")
    assert creative.listed is None
    assert creative.record == "bmad-creative-agent-director"
    assert creative.members == ("bmad-creative-agent-director",)
    assert creative.refs == ("v7.2.1",)
    director = _by_name(estate)["bmad-creative-agent-director"]
    assert (director.owner, director.membership) == ("creative", catalog.MEMBERSHIP_RECORD_FOLDER)
    assert _by_name(estate)["bmad-build"].membership == catalog.MEMBERSHIP_LISTED
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "| `bmad-creative-agent-director` | the record's own folder |" in text
    assert "| `bmad-build` | the `skills` list |" in text


def test_a_module_record_folder_is_read_as_a_record_and_never_listed_as_a_skill(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    names = set(_by_name(estate))
    assert not names & set(_RECORD_FOLDERS)
    assert set(_RECORD_FOLDERS) <= {module.record for module in estate.modules}
    rows = _skill_rows(catalog.render(estate, today=date(2026, 12, 12)))
    assert not [row for row in rows if row.startswith("bmod-")]
    assert len(rows) == len(set(rows)) == len(estate.skills)


def test_each_module_skill_carries_its_module_its_lock_entry_and_its_phase(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    build = _by_name(estate)["bmad-build"]
    assert (build.kind, build.owner) == (catalog.KIND_MODULE, "method")
    assert (build.source, build.ref, build.content_hash) == (_BMAD_METHOD, "v7.2.1", _hash("bmad-build"))
    assert build.description == "Turns work into reviewed code."
    assert build.path == f"{catalog.SKILLS_RELPATH.as_posix()}/bmad-build/SKILL.md"
    phases = {row.skill: row for row in estate.phase_rows}
    assert (phases["bmad-build"].module, phases["bmad-build"].phase) == ("method", "implement")
    assert phases["bmad-build"].after == ("bmad-agent-po", "bmad-agent-architect")
    assert phases["bmad-creative-agent-director"].module == "creative"
    assert phases["bmad-tea"].phase == ""
    assert set(phases) == set(_MODULE_SKILLS)
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "| `bmad-build` | `method` | implement | `bmad-agent-po`, `bmad-agent-architect` |" in text
    assert f"| `bmad-build` | the `skills` list | `v7.2.1` | `{_hash('bmad-build')[:12]}` |" in text


def test_a_locked_skill_with_no_module_record_is_a_plain_tracked_skill_under_its_source(estate_root: Path) -> None:
    """Ruling (h) keeps the utility and labs skills as plain tracked skills; ruling (z) locks bmad-loop's."""
    estate = catalog.derive(estate_root)
    skills = _by_name(estate)
    for name, (source, ref) in (
        ("bmad-loop-setup", (_LOOP_REPO, "v0.13.2")),
        ("bmad-os-changelog", (_UTILITY_REPO, _UTILITY_COMMIT)),
        ("mcp-builder", (_LABS_REPO, _LABS_COMMIT)),
    ):
        assert (skills[name].kind, skills[name].owner, skills[name].ref) == (catalog.KIND_LOCKED, source, ref), name
    sources = {locked.source: locked for locked in estate.locked_sources}
    assert set(sources) == {_LOOP_REPO, _UTILITY_REPO, _LABS_REPO}
    assert sources[_LOOP_REPO].skills == ("bmad-loop-setup",)
    assert sources[_LOOP_REPO].refs == ("v0.13.2",)
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert f"### Locked, with no module record: `{_LOOP_REPO}` (1)" in text
    assert f"| `{_UTILITY_REPO}` | `{_UTILITY_COMMIT}` | 1 |" in text


def test_a_skill_outside_the_lock_has_no_ref_and_is_never_reported_missing(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    skills = _by_name(estate)
    assert (skills["skf-forger"].kind, skills["skf-forger"].owner) == (catalog.KIND_SKILL_FORGE, "")
    for name in ("conda-forge-expert", "pyforge-steward", "bmad-sprint-ledger-query"):
        assert skills[name].kind == catalog.KIND_ESTATE, name
    for name in ("skf-forger", "conda-forge-expert", "pyforge-steward", "bmad-sprint-ledger-query"):
        assert (skills[name].source, skills[name].ref, skills[name].content_hash) == ("", "", ""), name
    assert skills["pyforge-steward"].path.endswith("pyforge-steward/active/pyforge-steward/SKILL.md")
    assert skills["conda-forge-expert"].description == "Autonomous conda-forge packaging agent. Second line."
    assert skills["bmad-sprint-ledger-query"].description == "Query the estate's sprint ledgers."
    assert estate.skill_dirs_without_skill_md == ["shared"]
    assert estate.locked_not_in_tree == []
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "### Skill Forge's, outside the lock (1)" in text
    assert "### The estate's own, tracked in no lock (3)" in text
    assert "| `skf-forger` | Forge a skill. |" in text
    assert "missing" not in text.lower()


def test_skill_forge_held_by_the_lock_is_a_module_and_the_page_speaks_of_no_install_record(estate_root: Path) -> None:
    """Steward Story 173.1: from version 13 on Skill Forge is a module of the lock, and no install record is left."""
    repo = "armelhbobdad/bmad-module-skill-forge"
    (estate_root / catalog.SKF_RECORD_RELPATH).unlink()
    _skill(estate_root, "bmod-skf", "Required bmod metadata. Never invoke this skill.")
    _record(estate_root, "bmod-skf", '[bmod]\ncode = "skf"\nversion = "14.2.0"\nskills = ["skf-forger"]\n')
    _record(estate_root, "skf-forger", '[skill]\nbmod = "bmod-skf"\n')
    locked = {**_LOCKED, "bmod-skf": (repo, "v14.2.0"), "skf-forger": (repo, "v14.2.0")}
    _write(estate_root, catalog.LOCK_RELPATH, _lock_text(locked))

    estate = catalog.derive(estate_root)
    text = catalog.render(estate, today=date(2026, 12, 24))

    forger = _by_name(estate)["skf-forger"]
    assert (forger.kind, forger.owner, forger.ref) == (catalog.KIND_MODULE, "skf", "v14.2.0")
    assert "### Module `skf` 14.2.0 (1)" in text
    for gone in (catalog.SKF_RECORD_RELPATH.as_posix(), "**Skill Forge (skf):**", "conda package", "outside the lock"):
        assert gone not in text, gone


def test_a_lock_entry_the_tree_does_not_hold_is_named_as_such_never_as_a_skill(estate_root: Path) -> None:
    locked = dict(_LOCKED)
    locked["bmad-os-gh-triage"] = (_UTILITY_REPO, _UTILITY_COMMIT)
    (estate_root / catalog.LOCK_RELPATH).write_text(_lock_text(locked), encoding="utf-8")
    estate = catalog.derive(estate_root)
    assert estate.locked_not_in_tree == ["bmad-os-gh-triage"]
    assert "bmad-os-gh-triage" not in _by_name(estate)
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "bmad-os-gh-triage" not in _skill_rows(text)
    assert "In the lock, not in the tree: `bmad-os-gh-triage`." in text


def test_a_skill_whose_record_names_a_module_the_tree_lacks_is_shown_under_that_name(estate_root: Path) -> None:
    _skill(estate_root, "bmad-orphan", "Names a module record the tree does not hold.")
    _record(estate_root, "bmad-orphan", '[skill]\nbmod = "bmod-absent"\n\n[skill.help]\nphase = "plan"\n')
    estate = catalog.derive(estate_root)
    orphan = _by_name(estate)["bmad-orphan"]
    assert (orphan.kind, orphan.owner, orphan.membership) == (
        catalog.KIND_MODULE,
        "bmod-absent",
        catalog.MEMBERSHIP_OWN_RECORD,
    )
    assert "bmod-absent" not in {module.code for module in estate.modules}
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "### Named by its own record to `bmod-absent`, a module record the tree does not hold (1)" in text
    assert "bmod-absent" not in _skill_rows(text)


def test_a_modules_skill_count_is_of_the_names_the_tree_holds(estate_root: Path) -> None:
    """Upstream filters a record's `skills` to the names present: a listed name with no folder is no skill."""
    _record(estate_root, "bmod-method", _RECORDS["bmod-method"].replace('"bmad-build"]', '"bmad-build", "bmad-ghost"]'))
    estate = catalog.derive(estate_root)
    method = next(module for module in estate.modules if module.code == "method")
    assert "bmad-ghost" in method.members and "bmad-ghost" not in _by_name(estate)
    row = next(line for line in catalog.render(estate, today=date(2026, 12, 12)).splitlines() if "| `method` |" in line)
    held = [skill.name for skill in estate.skills if skill.owner == "method"]
    assert held == ["bmad-agent-dev", "bmad-build"]
    assert row.split("|")[-2].strip() == str(len(held))


def test_a_skill_outside_every_module_is_kept_out_of_the_phase_table_though_its_record_holds_a_help_table(
    estate_root: Path,
) -> None:
    """The guard of `read_help`: a record's `[skill.help]` makes a phase row only for a module's own skill."""
    _record(estate_root, "bmad-os-changelog", '[skill.help]\nphase = "plan"\n')
    estate = catalog.derive(estate_root)
    assert _by_name(estate)["bmad-os-changelog"].kind != catalog.KIND_MODULE
    assert "bmad-os-changelog" not in {row.skill for row in estate.phase_rows}
    assert {row.skill for row in estate.phase_rows} >= {"bmad", "bmad-build"}


def test_a_second_record_of_one_module_code_is_set_aside_never_listed_as_a_skill(estate_root: Path) -> None:
    """Upstream keeps the first record of a code by folder name and reports the other."""
    _skill(estate_root, "bmod-method-copy", "Required bmod metadata. Never invoke as a skill.")
    _record(estate_root, "bmod-method-copy", _RECORDS["bmod-method"].replace('"7.2.1"', '"7.0.0"'))
    estate = catalog.derive(estate_root)
    method = next(module for module in estate.modules if module.code == "method")
    assert (method.record, method.version) == ("bmod-method", "7.2.1")
    assert estate.records_set_aside == ["bmod-method-copy"]
    assert "bmod-method-copy" not in _by_name(estate)
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "A second record of a module already read" in text and "`bmod-method-copy`." in text
    assert "bmod-method-copy" not in _skill_rows(text)


def test_links_in_a_harness_folder_beside_the_real_tree_list_each_skill_once(estate_root: Path) -> None:
    """The harness folders hold only relative links to the real tree (steward Story 164.9)."""
    harness = estate_root / ".claude" / "skills"
    harness.mkdir(parents=True)
    real = estate_root / catalog.SKILLS_RELPATH
    for entry in sorted(real.iterdir()):
        (harness / entry.name).symlink_to(Path("..", "..", *catalog.SKILLS_RELPATH.parts, entry.name))
    estate = catalog.derive(estate_root)
    counts = Counter(skill.name for skill in estate.skills)
    assert counts and set(counts.values()) == {1}
    real = catalog.SKILLS_RELPATH.as_posix() + "/"
    assert [skill.path for skill in estate.skills if not skill.path.startswith(real)] == []
    rows = _skill_rows(catalog.render(estate, today=date(2026, 12, 12)))
    assert Counter(rows) == counts


def test_the_render_names_no_retired_source_and_no_harness_folder(estate_root: Path) -> None:
    text = catalog.render(catalog.derive(estate_root), today=date(2026, 12, 12))
    # The v6 manifest is the file named exactly `manifest.yaml`; Skill Forge's own record stays a source (CAP-32).
    assert not re.search(r"(?<![\w-])manifest\.yaml", text)
    for retired in ("bmad-help.csv", "installShims", "/".join((".claude", "skills"))):
        assert retired not in text, retired
    tree_names = {entry.name for entry in (estate_root / catalog.SKILLS_RELPATH).iterdir()}
    lock_names = set(_LOCKED)
    assert set(_skill_rows(text)) <= (tree_names | lock_names)
    assert catalog.LOCK_RELPATH.as_posix() in text
    assert f"{catalog.SKILLS_RELPATH.as_posix()}/*/{catalog.RECORD_NAME}" in text


def test_section_sources_name_the_lock_and_the_records() -> None:
    lock = catalog.LOCK_RELPATH.as_posix()
    records = f"{catalog.SKILLS_RELPATH.as_posix()}/*/{catalog.RECORD_NAME}"
    assert lock in catalog.SECTION_SOURCES["installed"] and records in catalog.SECTION_SOURCES["installed"]
    assert lock in catalog.SECTION_SOURCES["skills"] and records in catalog.SECTION_SOURCES["skills"]
    assert records in catalog.SECTION_SOURCES["phases"]
    assert lock in catalog.SECTION_SOURCES["suite"]
    joined = " ".join(source for sources in catalog.SECTION_SOURCES.values() for source in sources)
    assert "bmad-help.csv" not in joined and not re.search(r"(?<![\w-])manifest\.yaml", joined)


# --- Story 44.3: a record or lock the catalog cannot read stops it (exit 2), never a false green -------------------


def test_a_module_record_without_a_version_is_could_not_run(estate_root: Path) -> None:
    path = _record(estate_root, "bmod-method", _RECORDS["bmod-method"].replace('version = "7.2.1"\n', ""))
    with pytest.raises(catalog.CatalogSourceError, match=r"bmod-method/bmod\.toml carries no \[bmod\] version"):
        catalog.derive(estate_root)
    code, output = _bmad_estate(estate_root, "--check")
    assert code == 2, output
    assert f"[bmad-estate] could-not-run: {path.relative_to(estate_root).as_posix()} carries no" in output


@pytest.mark.parametrize("skills", ['"bmad"', "[1, 2]", '{ one = "bmad" }'])
def test_a_present_but_unreadable_skills_key_is_could_not_run(estate_root: Path, skills: str) -> None:
    _record(estate_root, "bmod-core-tools", _RECORDS["bmod-core-tools"].replace('["bmad", "bmad-review"]', skills))
    with pytest.raises(catalog.CatalogSourceError, match=r"bmod-core-tools/bmod\.toml \[bmod\] skills is not a list"):
        catalog.derive(estate_root)


def test_a_record_that_is_not_toml_is_could_not_run(estate_root: Path) -> None:
    _record(estate_root, "bmad-build", "[skill\nbmod = ")
    with pytest.raises(catalog.CatalogSourceError, match=r"bmad-build/bmod\.toml is not valid TOML"):
        catalog.derive(estate_root)


@pytest.mark.parametrize(
    ("text", "reason"),
    [
        (None, "cannot read skills-lock.json"),
        ("{ not json", "skills-lock.json is not valid JSON"),
        ('{"version": 2, "skills": []}', "skills-lock.json carries no `skills` object"),
        ('{"version": 2, "skills": {"bmad": "v7.2.1"}}', "skills-lock.json entry `bmad` is not an object"),
        ('{"version": 2, "skills": {"bmad": {"ref": "v7.2.1"}}}', "skills-lock.json entry `bmad` names no source"),
    ],
)
def test_a_missing_or_unreadable_lock_exits_2(estate_root: Path, text: str | None, reason: str) -> None:
    catalog.write(estate_root)
    lock = estate_root / catalog.LOCK_RELPATH
    if text is None:
        lock.unlink()
    else:
        lock.write_text(text, encoding="utf-8")
    code, output = _bmad_estate(estate_root, "--check")
    assert code == 2, output
    assert f"[bmad-estate] could-not-run: {reason}" in output


def test_a_moved_module_version_or_a_moved_lock_ref_exits_1_until_re_rendered(estate_root: Path) -> None:
    assert _bmad_estate(estate_root, "--write")[0] == 0
    _record(estate_root, "bmod-method", _RECORDS["bmod-method"].replace('"7.2.1"', '"7.3.0"'))
    code, output = _bmad_estate(estate_root, "--check")
    assert code == 1, output
    assert "section `installed` drifted" in output
    assert f"{catalog.SKILLS_RELPATH.as_posix()}/*/{catalog.RECORD_NAME}" in output
    assert _bmad_estate(estate_root, "--write")[0] == 0
    assert _bmad_estate(estate_root, "--check")[0] == 0
    locked = dict(_LOCKED)
    locked["bmad-loop-setup"] = (_LOOP_REPO, "v0.14.0")
    (estate_root / catalog.LOCK_RELPATH).write_text(_lock_text(locked), encoding="utf-8")
    code, output = _bmad_estate(estate_root, "--check")
    assert code == 1, output
    assert {line.split("`")[1] for line in output.splitlines() if "drifted" in line} == {
        "installed",
        "skills",
        "suite",
    }
    assert catalog.LOCK_RELPATH.as_posix() in output


# --- Story 44.3: the catalog's own source holds no harness folder, no network call and no station internals ------


def _catalog_tree() -> ast.Module:
    path = Path(catalog.__file__)
    return ast.parse(path.read_text(encoding="utf-8"), filename=str(path))


def _harness_folder_constants(tree: ast.Module) -> list[str]:
    needle = "/".join((".claude", "skills"))
    hits = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and (needle in node.value or node.value.strip("/") == ".claude")
    ]
    return [f"catalog.py:{node.lineno}: {node.value[:60]!r}" for node in sorted(hits, key=lambda n: n.lineno)]


def test_catalog_holds_no_string_constant_that_names_the_claude_skills_folder() -> None:
    assert _harness_folder_constants(_catalog_tree()) == []


def test_the_harness_folder_guard_names_a_planted_constant() -> None:
    planted = ast.parse('SKILLS = Path(".claude") / "skills"\n\nDOC = "reads .claude/skills/*/SKILL.md"\n')
    assert _harness_folder_constants(planted) == [
        "catalog.py:1: '.claude'",
        "catalog.py:3: 'reads .claude/skills/*/SKILL.md'",
    ]


_NETWORK_MODULES = frozenset({"socket", "ssl", "http", "urllib", "ftplib", "smtplib", "xmlrpc", "requests", "httpx"})


def _imports(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            names.add(node.module)
    return names


def test_catalog_makes_no_network_call_and_imports_no_station_internals() -> None:
    imports = _imports(_catalog_tree())
    assert imports, "the scan read no import"
    for name in sorted(imports):
        top = name.split(".")[0]
        assert top not in _NETWORK_MODULES, name
        if top == "pyforge":
            assert name.startswith("pyforge.core."), name
        else:
            assert top in sys.stdlib_module_names or top == "__future__", name


# --- Stories 24.1 and 25.2: the suite roster, the digests, the write and the check -------------------------------


def test_derive_reads_the_suite_the_pins_the_harness_and_the_cadence(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    assert estate.skf_version == "12.0.0"
    assert estate.skf_installed_at == "2026-12-06T14:08:43.941Z"
    assert [(m.name, m.deprecated) for m in estate.members] == [
        ("bmad-method", False),
        ("bmad-method-test-architecture-enterprise", False),
        ("bmad-loop", False),
        ("bmad-method-wds-expansion", True),
    ]
    assert estate.members[0].description == '"Build More Architect Dreams" - Agile Ai Driven Development.'
    assert estate.members[0].urls == ("https://github.com/bmad-code-org/BMAD-METHOD", "https://docs.bmad-method.org/")
    assert estate.members[1].notes == "tag-sourced"
    assert estate.register["bmad-method"].wielder == "all stations"
    assert estate.register["bmad-loop"].version == "0.11.1 @abc1234"
    assert estate.routing[0].station == "herald"
    assert estate.pins["bmad-loop"] == {"feature.guild.dependencies": ">=0.12.0"}
    assert "bmad-drift-check" not in estate.pins and "bmad-ui" not in estate.pins and "bmad-oops" not in estate.pins
    assert estate.recipe_versions == {"bmad-method": "7.2.1"}
    assert estate.lock_versions == {
        "bmad-method": "7.2.1",
        "bmad-method-test-architecture-enterprise": "4.10.3",
        "bmad-loop": "0.13.2",
    }
    assert estate.harness_range == ">=0.11.0,<0.13"
    assert estate.cadence_steps == ["1. Doctor — detect.", "2. Steward — catalog."]


def test_disagreement_between_the_lock_the_pins_and_the_recipe_is_rendered_never_resolved(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    assert [d.member for d in estate.disagreements] == ["bmad-method-test-architecture-enterprise", "bmad-loop"]
    tea = estate.disagreements[0].versions
    assert tea == {
        catalog.REGISTER_RELPATH.as_posix(): "1.24.0",
        catalog.PIXI_RELPATH.as_posix(): "1.26.0",
        catalog.LOCK_RELPATH.as_posix(): "4.10.3",
    }
    # a commit-pinned register cell is quoted verbatim, never trimmed to its first token
    assert estate.disagreements[1].versions[catalog.REGISTER_RELPATH.as_posix()] == "0.11.1 @abc1234"
    text = catalog.render(estate, today=date(2026, 12, 12))
    assert "### Sources disagree" in text
    assert "`bmad-method-test-architecture-enterprise` | `_bmad-output/" in text
    assert "`skills-lock.json` → 4.10.3" in text and "→ 1.26.0" in text and "0.11.1 @abc1234" in text
    assert "never this generator's" in text


def test_a_lock_ref_that_moves_away_from_the_pins_and_the_recipe_is_a_disagreement(estate_root: Path) -> None:
    locked = {name: (src, "v7.3.0" if src == _BMAD_METHOD else ref) for name, (src, ref) in _LOCKED.items()}
    (estate_root / catalog.LOCK_RELPATH).write_text(_lock_text(locked), encoding="utf-8")
    estate = catalog.derive(estate_root)
    method = next(d for d in estate.disagreements if d.member == "bmad-method")
    assert method.versions == {
        catalog.REGISTER_RELPATH.as_posix(): "7.2.1",
        catalog.PIXI_RELPATH.as_posix(): "7.2.1",
        (catalog.RECIPES_RELPATH / "bmad-method" / "recipe.yaml").as_posix(): "7.2.1",
        catalog.LOCK_RELPATH.as_posix(): "7.3.0",
    }
    assert "| `bmad-method` | " in catalog.render(estate) and "`skills-lock.json` → 7.3.0" in catalog.render(estate)


def test_render_carries_header_sections_and_digests(estate_root: Path) -> None:
    estate = catalog.derive(estate_root)
    text = catalog.render(estate, today=date(2026, 9, 29))
    assert text.startswith("# local-recipes — the BMAD estate, derived")
    assert "Generated: 2026-09-29" in text
    assert catalog.REGENERATE_COMMAND in text
    assert catalog.DETECTOR_NAME in text
    for heading in (
        "## 1. Installed modules and locked sources",
        "## 2. Skills by owner",
        "## 3. BMAD phases and sequence",
        "## 4. The bmad-suite roster",
        "## 5. Pins",
        "## 6. Marshal ↔ bmad-loop harness",
        "## 7. The release cadence",
        "## 8. Pipeline truth",
    ):
        assert heading in text, heading
    assert "- **Skill Forge (skf):** `12.0.0`, installed 2026-12-06T14:08:43.941Z" in text
    assert "### Module `method` 7.2.1 (2)" in text
    assert "| `bmad-method` | 7.2.1 | installer-tree | wield (substrate) | all stations |" in text
    assert "Deprecated catalog rows" in text and "`bmad-method-wds-expansion`" in text
    assert "| `bmad-loop` | `feature.guild.dependencies` | `>=0.12.0` |" in text
    assert "Supported bmad-loop range: `>=0.11.0,<0.13`" in text
    assert "- 1. Doctor — detect." in text
    assert "with no `SKILL.md` (not skills): `shared`" in text
    recorded = catalog.recorded_digests(text)
    assert recorded == catalog.digests(estate)
    assert set(recorded) == set(catalog.SECTION_SOURCES)


def test_write_then_check_is_clean_and_prose_is_exempt(estate_root: Path) -> None:
    target = catalog.write(estate_root)
    assert target == estate_root / catalog.CATALOG_RELPATH
    assert catalog.check(estate_root) == []
    # A prose-only change (the generation date, a reworded sentence) is not drift.
    edited = target.read_text(encoding="utf-8").replace("Generated: ", "Rendered on: ")
    target.write_text(edited, encoding="utf-8")
    assert catalog.check(estate_root) == []


def test_check_names_the_drifted_section_and_its_source(estate_root: Path) -> None:
    catalog.write(estate_root)
    _record(estate_root, "bmod-tea", _RECORDS["bmod-tea"].replace('"4.10.3"', '"4.11.0"'))
    findings = catalog.check(estate_root)
    assert len(findings) == 1
    assert "section `installed` drifted" in findings[0]
    assert f"{catalog.SKILLS_RELPATH.as_posix()}/*/{catalog.RECORD_NAME}" in findings[0]
    _skill(estate_root, "bmad-walkthrough", "Walk the user through a change.")
    findings = catalog.check(estate_root)
    assert {f.split("`")[1] for f in findings} == {"installed", "skills"}
    catalog.write(estate_root)
    cfe = estate_root / catalog.SKILLS_RELPATH / "conda-forge-expert" / "SKILL.md"
    cfe.write_text(cfe.read_text(encoding="utf-8").replace("Second line.", "Second line, edited."), encoding="utf-8")
    assert [f.split("`")[1] for f in catalog.check(estate_root)] == ["skills"]


@pytest.mark.parametrize(
    ("section", "mutate"),
    [
        (
            "phases",
            lambda root: _replace(
                root / catalog.SKILLS_RELPATH / "bmad-review" / catalog.RECORD_NAME,
                'phase = "anytime"',
                'phase = "validate"',
            ),
        ),
        (
            "suite",
            lambda root: _replace(
                root / catalog.RECIPES_RELPATH / "bmad-method" / "recipe.yaml",
                'version: "7.2.1"',
                'version: "9.9.9"',
            ),
        ),
        (
            "pins",
            lambda root: _replace(
                root / catalog.PIXI_RELPATH,
                'bmad-method = ">=7.2.1"\n',
                'bmad-method = ">=7.2.1"\nbmad-extra = ">=1.0.0"\n',
            ),
        ),
        ("cadence", lambda root: _replace(root / catalog.CADENCE_RELPATH, "Doctor — detect.", "Doctor — watch.")),
    ],
)
def test_check_names_exactly_the_section_whose_source_moved(section: str, mutate, estate_root: Path) -> None:
    """DW-scribe-egm-2026-11-05-2: phases, suite, pins and cadence each have a drift case."""
    catalog.write(estate_root)
    mutate(estate_root)
    findings = catalog.check(estate_root)
    assert [finding.split("`")[1] for finding in findings] == [section]


def _replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, (path, old)
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def test_check_reports_a_missing_catalog_as_drift(estate_root: Path) -> None:
    findings = catalog.check(estate_root)
    assert len(findings) == 1 and "catalog missing" in findings[0]


def test_missing_source_raises_never_false_green(estate_root: Path) -> None:
    (estate_root / catalog.SUITE_MEMBERS_RELPATH).unlink()
    with pytest.raises(catalog.CatalogSourceError, match="suite-members.yaml"):
        catalog.derive(estate_root)


_TRUTH_ROW = "| `bmad-method` | 7.2.1 | 7.2.1 | 7.2.1 | present | 7.2.1 | v7.2.1 | — |"


def _truth_file(tmp_path: Path) -> Path:
    """A `steward suite pipeline-truth --json` output with one package."""
    truth = tmp_path / "truth.json"
    truth.write_text(
        json.dumps(
            {
                "packages": [
                    {
                        "name": "bmad-method",
                        "install_class": "installer-tree",
                        "recipe": {"value": "7.2.1", "ok": True, "detail": ""},
                        "channel": {"value": "7.2.1", "ok": True, "detail": ""},
                        "installed": {"value": "7.2.1", "ok": True, "detail": ""},
                        "wired": {"value": "present", "ok": True, "detail": ""},
                        "upstream_npm": {"value": "7.2.1", "ok": True, "detail": ""},
                        "upstream_github": {"value": "v7.2.1", "ok": True, "detail": ""},
                        "drifts": [],
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    return truth


def test_pipeline_truth_input_adds_stage_columns(estate_root: Path, tmp_path: Path) -> None:
    truth = _truth_file(tmp_path)
    estate = catalog.derive(estate_root, pipeline_truth=truth)
    assert estate.pipeline_truth["bmad-method"]["wired"] == "present"
    text = catalog.render(estate)
    assert _TRUTH_ROW in text
    with pytest.raises(catalog.CatalogSourceError, match="pipeline-truth"):
        catalog.derive(estate_root, pipeline_truth=tmp_path / "absent.json")


# Story 25.2 (SCRIBE-CAP-32): the catalog writes and checks byte-stably.


def _bmad_estate(root: Path, *args: str) -> tuple[int, str]:
    result = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(root), *args])
    return result.exit_code, result.output


def test_25_2_ac1_written_with_pipeline_truth_checks_clean_without_it(estate_root: Path, tmp_path: Path) -> None:
    truth = _truth_file(tmp_path)
    code, output = _bmad_estate(estate_root, "--write", "--pipeline-truth", str(truth))
    assert code == 0, output
    assert _TRUTH_ROW in (estate_root / catalog.CATALOG_RELPATH).read_text(encoding="utf-8")
    code, output = _bmad_estate(estate_root, "--check")
    assert code == 0, output
    assert "ok -- the catalog matches its sources" in output


def test_25_2_ac2_written_bare_checks_clean_with_pipeline_truth(estate_root: Path, tmp_path: Path) -> None:
    code, output = _bmad_estate(estate_root, "--write")
    assert code == 0, output
    code, output = _bmad_estate(estate_root, "--check", "--pipeline-truth", str(_truth_file(tmp_path)))
    assert code == 0, output
    assert "ok -- the catalog matches its sources" in output


def test_25_2_ac3_pipeline_truth_renders_but_records_no_digest(estate_root: Path, tmp_path: Path) -> None:
    estate = catalog.derive(estate_root, pipeline_truth=_truth_file(tmp_path))
    text = catalog.render(estate, today=date(2026, 11, 1))
    assert "## 8. Pipeline truth (optional input)" in text
    assert _TRUTH_ROW in text
    assert "bmad-estate-digest: pipeline-truth=" not in text
    recorded = catalog.recorded_digests(text)
    assert "pipeline-truth" not in recorded
    assert set(recorded) == set(catalog.SECTION_SOURCES)
    assert recorded == catalog.digests(estate) == catalog.digests(catalog.derive(estate_root))


def _untouched_stamp(path: Path) -> tuple[int, int]:
    stat = path.stat()
    return stat.st_ino, stat.st_mtime_ns


def test_25_2_ac4_a_no_op_write_on_a_new_day_leaves_the_file_untouched(estate_root: Path) -> None:
    target = catalog.write(estate_root, today=date(2026, 10, 31))
    first = target.read_bytes()
    assert b"> Generated: 2026-10-31. " in first
    stamp = _untouched_stamp(target)
    assert catalog.write(estate_root, today=date(2026, 11, 1)) == target
    assert target.read_bytes() == first
    assert _untouched_stamp(target) == stamp


def test_25_2_ac5_a_moved_source_or_a_prose_change_re_stamps_the_date(estate_root: Path) -> None:
    target = catalog.write(estate_root, today=date(2026, 10, 31))
    _record(estate_root, "bmod-method", _RECORDS["bmod-method"].replace('"7.2.1"', '"7.3.0"'))
    catalog.write(estate_root, today=date(2026, 11, 1))
    text = target.read_text(encoding="utf-8")
    assert "> Generated: 2026-11-01. " in text and "| `method` | 7.3.0 |" in text
    assert catalog.check(estate_root) == []
    # A template-prose change: the committed prose no longer matches what the template renders.
    target.write_text(text.replace("Every fact below is", "Each fact below is"), encoding="utf-8")
    catalog.write(estate_root, today=date(2026, 11, 2))
    text = target.read_text(encoding="utf-8")
    assert "> Generated: 2026-11-02. " in text and "Every fact below is" in text


@pytest.mark.parametrize("stamp", ["> Generated: 2026-13-45. ", "> Generated: someday. ", ""])
def test_25_2_an_unparsable_committed_date_renders_with_today(estate_root: Path, stamp: str) -> None:
    target = catalog.write(estate_root, today=date(2026, 10, 31))
    text = target.read_text(encoding="utf-8").replace("> Generated: 2026-10-31. ", stamp)
    target.write_text(text, encoding="utf-8")
    catalog.write(estate_root, today=date(2026, 11, 1))
    assert "> Generated: 2026-11-01. " in target.read_text(encoding="utf-8")


def test_25_2_ac6_a_section_removed_from_the_file_reds_the_check(estate_root: Path) -> None:
    target = catalog.write(estate_root)
    kept = [
        line
        for line in target.read_text(encoding="utf-8").splitlines(keepends=True)
        if not line.startswith("<!-- bmad-estate-digest: harness=")
    ]
    target.write_text("".join(kept), encoding="utf-8")
    code, output = _bmad_estate(estate_root, "--check")
    assert code == 1, output
    assert "section `harness` drifted" in output
    assert catalog.HARNESS_RELPATH.as_posix() in output


def test_cli_write_check_and_exit_codes(estate_root: Path) -> None:
    printed = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(estate_root)])
    assert printed.exit_code == 0, printed.output
    assert "## 4. The bmad-suite roster" in printed.output

    written = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(estate_root), "--write"])
    assert written.exit_code == 0, written.output
    assert (estate_root / catalog.CATALOG_RELPATH).is_file()

    clean = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(estate_root), "--check"])
    assert clean.exit_code == 0, clean.output
    assert "ok -- the catalog matches its sources" in clean.output

    (estate_root / catalog.HARNESS_RELPATH).write_text(_HARNESS.replace("<0.13", "<0.14"), encoding="utf-8")
    drifted = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(estate_root), "--check"])
    assert drifted.exit_code == 1, drifted.output
    assert "section `harness` drifted" in drifted.output

    both = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(estate_root), "--write", "--check"])
    assert both.exit_code == 2

    (estate_root / catalog.LOCK_RELPATH).unlink()
    broken = runner.invoke(app, ["catalog", "bmad-estate", "--root", str(estate_root), "--check"])
    assert broken.exit_code == 2, broken.output
    assert "could-not-run" in broken.output


def test_cli_output_option_targets_another_file(estate_root: Path, tmp_path: Path) -> None:
    target = tmp_path / "elsewhere.md"
    written = runner.invoke(
        app, ["catalog", "bmad-estate", "--root", str(estate_root), "--write", "--output", str(target)]
    )
    assert written.exit_code == 0, written.output
    assert target.is_file()
    checked = runner.invoke(
        app, ["catalog", "bmad-estate", "--root", str(estate_root), "--check", "--output", str(target)]
    )
    assert checked.exit_code == 0, checked.output


# Story 25.1 (git-listed skills), moved to the one real tree by Story 44.3.


def _git(repo_root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=str(repo_root), check=True, capture_output=True, text=True)


def _skill_worktree(tmp_path: Path) -> Path:
    """A throwaway work tree: tracked skill, untracked skill, gitignored skill, leftover, linked harness folder."""
    root = tmp_path / "worktree"
    _skill(root, "tracked-skill", "Tracked.")
    _skill(root, "tracked-nested", "Tracked, versioned.", nested=True)
    (root / ".gitignore").write_text("**/.agents/skills/ignored-skill/\n__pycache__/\n", encoding="utf-8")
    harness = root / ".claude" / "skills"
    harness.mkdir(parents=True)
    for name in ("tracked-skill", "tracked-nested"):
        (harness / name).symlink_to(Path("..", "..", *catalog.SKILLS_RELPATH.parts, name))
    _git(root, "init", "-q")
    _git(root, "config", "user.email", "test@example.com")
    _git(root, "config", "user.name", "Test")
    _git(root, "config", "commit.gpgsign", "false")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "tracked skill")
    _skill(root, "untracked-skill", "Untracked.")
    _skill(root, "ignored-skill", "Ignored.")
    leftover = root / catalog.SKILLS_RELPATH / "leftover" / "__pycache__"
    leftover.mkdir(parents=True)
    (leftover / "x.pyc").write_bytes(b"pyc")
    return root


@pytest.mark.skipif(_GIT_MISSING, reason="git binary not found on PATH")
def test_read_skills_matches_the_git_tree_not_the_dirty_disk(tmp_path: Path) -> None:
    root = _skill_worktree(tmp_path)
    folders, missing = catalog.read_skills(root)
    assert set(folders) == {"tracked-skill", "tracked-nested", "untracked-skill"}
    assert folders["tracked-nested"].relative_to(root).as_posix() == (
        f"{catalog.SKILLS_RELPATH.as_posix()}/tracked-nested/active/tracked-nested/SKILL.md"
    )
    assert "ignored-skill" not in missing
    assert "leftover" not in missing
    # The linked harness folder adds no second listing: git lists nothing below a link.
    assert all(path.relative_to(root).parts[:2] == catalog.SKILLS_RELPATH.parts for path in folders.values())


@pytest.mark.skipif(_GIT_MISSING, reason="git binary not found on PATH")
@pytest.mark.parametrize("mode", ["nonzero", "oserror", "timeout", "missing"])
def test_read_skills_falls_back_to_disk_walk_when_git_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, mode: str
) -> None:
    root = _skill_worktree(tmp_path)

    def _fail_run(*_args: object, **_kwargs: object) -> subprocess.CompletedProcess[bytes]:
        if mode == "oserror":
            raise OSError("git boom")
        if mode == "timeout":
            raise subprocess.TimeoutExpired(cmd="git", timeout=30)
        return subprocess.CompletedProcess(args=["git"], returncode=128, stdout=b"", stderr=b"fail")

    if mode == "missing":
        monkeypatch.setattr(catalog.shutil, "which", lambda _name: None)
    else:
        monkeypatch.setattr(catalog.subprocess, "run", _fail_run)

    folders, missing = catalog.read_skills(root)
    assert set(folders) == {"tracked-skill", "tracked-nested", "untracked-skill", "ignored-skill"}
    assert "leftover" in missing


def test_the_register_and_the_cadence_are_steward_s_companions_in_the_steward_initiative() -> None:
    """Steward Story 165.11 (STEWRD-CAP-197): the adoption register and the release cadence are companions of steward's
    Spec, which the fold left in the steward initiative; the catalog reaches them through the store's resolver, never by
    the v6 path, so `bmad-estate-check` can run on the converted tree."""
    from pyforge.core import planning_store

    companions = planning_store.initiative_dir(Path(), "steward") / "pyforge-steward"
    assert catalog.REGISTER_RELPATH == companions / "adoption-register.md"
    assert catalog.CADENCE_RELPATH == companions / "release-cadence.md"


@pytest.mark.parametrize("spelling", [["--format", "json"], ["--json"]])
def test_cli_in_json_prints_one_object_for_each_mode(estate_root: Path, spelling: list[str]) -> None:
    """steward Story 22.7: each mode's JSON is the data its text prints; the text is unchanged."""
    base = ["catalog", "bmad-estate", "--root", str(estate_root)]

    printed = runner.invoke(app, base)
    rendered = json.loads(runner.invoke(app, [*base, *spelling]).stdout)
    assert rendered == {"mode": "render", "catalog": printed.stdout.removesuffix("\n")}

    written = json.loads(runner.invoke(app, [*base, "--write", *spelling]).stdout)
    assert written == {"mode": "write", "wrote": str(estate_root / catalog.CATALOG_RELPATH)}

    clean = runner.invoke(app, [*base, "--check", *spelling])
    assert clean.exit_code == 0 and json.loads(clean.stdout) == {"mode": "check", "current": True, "findings": []}

    (estate_root / catalog.HARNESS_RELPATH).write_text(_HARNESS.replace("<0.13", "<0.14"), encoding="utf-8")
    drifted_text = runner.invoke(app, [*base, "--check"])
    drifted = runner.invoke(app, [*base, "--check", *spelling])
    payload = json.loads(drifted.stdout)
    assert drifted.exit_code == 1 and payload["mode"] == "check" and payload["current"] is False
    assert drifted_text.stdout == "".join(f"[bmad-estate] {finding}\n" for finding in payload["findings"])
