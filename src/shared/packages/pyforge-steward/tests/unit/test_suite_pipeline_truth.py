"""Story 15.1 — CAP-21 suite pipeline-truth (whole-pipeline report)."""

from __future__ import annotations

import ast
import json
import re
from pathlib import Path

import pytest
import yaml

from pyforge.steward import suite as suite_module
from pyforge.steward.cli import EXIT_OK, main
from pyforge.steward.suite import (
    ACTIVE_SUITE_PACKAGES,
    BASELINE_2026_08_22,
    BASELINE_ID_2026_08_22,
    SUITE_PACKAGES,
    PackageTruth,
    ProbeHooks,
    StageProbe,
    SuiteDuty,
    SuitePackageDef,
    build_pipeline_truth_report,
    fetch_github_latest,
    hooks_from_baseline,
    name_drifts,
    read_recipe_version,
)

# Steward Story 164.6: the move to BMAD v7 leaves six members active (operator rulings 2026-12-07 (aq) and (ar), and the
# second 2026-12-06 Dream entry's ruling (b)); the seven that left keep their rows, as the manifest keeps its rows.
_ACTIVE_SIX = (
    "bmad-method",
    "bmad-loop",
    "bmad-method-test-architecture-enterprise",
    "bmad-module-skill-forge",
    "bmad-eval-quality",
    "bmad-manticore",
)
_LEFT_AT_THE_MOVE = {
    "bmad-builder",
    "bmad-creative-intelligence-suite",
    "bmad-utility-skills",
    "bmad-labs-skills",
    "bmad-module-template",
    "bmad-dashboard",
    "mybmad-dashboard",
}


def test_suite_roster_keeps_thirteen_rows_and_six_are_active():
    assert len(SUITE_PACKAGES) == 13
    assert len(BASELINE_2026_08_22) == 13
    assert {p.name for p in SUITE_PACKAGES} == set(BASELINE_2026_08_22)
    assert tuple(p.name for p in ACTIVE_SUITE_PACKAGES) == _ACTIVE_SIX
    assert {p.name for p in SUITE_PACKAGES if p.deprecated} == _LEFT_AT_THE_MOVE


def _offline_hooks() -> ProbeHooks:
    return ProbeHooks(
        npm=lambda _n: None,
        github=lambda _r, _p=None: None,
        channel=lambda _p: None,
        recipe=lambda _r, _p: None,
        installed=lambda _r, _p: None,
        wired=lambda _r, _pkg: StageProbe(value="unwired", ok=True),
    )


def test_cli_pipeline_truth_json_lists_exactly_the_six_active_members(monkeypatch, capsys):
    """`steward suite pipeline-truth --json` reports the active members only, in the manifest's order (no network)."""
    monkeypatch.setattr(suite_module, "ProbeHooks", _offline_hooks)
    rc = main(["suite", "pipeline-truth", "--json"])
    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert [p["name"] for p in payload["packages"]] == list(_ACTIVE_SIX)
    assert payload["package_count"] == 6


@pytest.mark.live_tree
def test_suite_roster_follows_the_manifest():
    """The roster's rows and their `deprecated` flags equal the manifest's (`recipes/bmad-suite/suite-members.yaml`),
    and the active rows come in the manifest's order. The manifest also lists four members retired before the
    roster was written (`bmad-method-wds-expansion`, `bmad-autopilot`, `bmad-dashboard-extension`, `bmalph`), each
    deprecated; the roster carries no row for them."""
    from pyforge.steward.suite import repo_root

    members = yaml.safe_load(
        (repo_root() / "recipes" / "bmad-suite" / "suite-members.yaml").read_text(encoding="utf-8")
    )
    manifest = {m["name"]: bool(m.get("deprecated")) for m in members["members"]}
    roster = {p.name: p.deprecated for p in SUITE_PACKAGES}
    assert {name: manifest.get(name) for name in roster} == roster
    assert all(manifest[name] for name in set(manifest) - set(roster))
    assert [name for name, dep in manifest.items() if not dep] == [p.name for p in ACTIVE_SUITE_PACKAGES]


def test_baseline_2026_08_22_reproduces_research_matrix_shape(tmp_path: Path):
    """Fixture/recorded baseline reproduces the 2026-08-22 research matrix."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")

    report = build_pipeline_truth_report(
        tmp_path,
        hooks=hooks_from_baseline(BASELINE_2026_08_22),
        baseline_id=BASELINE_ID_2026_08_22,
    )

    assert report.baseline_id == BASELINE_ID_2026_08_22
    assert len(report.packages) == 13

    by_name = {p.name: p for p in report.packages}

    # Every package's stage values must match the recorded baseline row.
    for name, expected in BASELINE_2026_08_22.items():
        row = by_name[name]
        assert row.upstream_npm.value == expected["upstream_npm"], name
        assert row.upstream_github.value == expected["upstream_github"], name
        assert row.recipe.value == expected["recipe"], name
        assert row.channel.value == expected["channel"], name
        assert row.installed.value == expected["installed"], name
        assert row.wired.value == expected["wired"], name

    # Shared-GitHub collision must not steal mybmad's recorded upstream.
    assert by_name["mybmad-dashboard"].upstream_github.value == "0.1.0"
    assert by_name["bmad-dashboard"].upstream_github.value == "1.2.2"

    # Channel relic that motivated CAP-21 / STEWRD-CAP-25.
    method = by_name["bmad-method"]
    assert "channel" in method.drifts

    # TEA: npm current, GitHub tag ahead (watch).
    tea = by_name["bmad-method-test-architecture-enterprise"]
    assert "upstream_npm_github_divergence" in tea.drifts
    assert "wired" in tea.drifts

    # npm-stale / GitHub-canonical.
    assert "upstream_npm_github_divergence" in by_name["bmad-builder"].drifts

    # npm-invisible package still reports GitHub (skipped npm, not failed).
    loop = by_name["bmad-loop"]
    assert loop.upstream_npm.value is None
    assert loop.upstream_npm.ok is True

    # eval-quality (joined 2026-09-05 in WDS's seat): bare CLI on PATH after the
    # same-day channel upload + pixi pin -> "runnable" settles the wired stage;
    # the 0.2.0.dev0 recipe is ahead of upstream's v0.1.0, not a recipe drift.
    eq = by_name["bmad-eval-quality"]
    assert eq.wired.value == "runnable"
    assert "wired" not in eq.drifts
    assert "recipe" not in eq.drifts
    assert eq.drifts == ()
    assert "bmad-method-wds-expansion" not in by_name

    # Unwired set from the Dream.
    for name in (
        "bmad-builder",
        "bmad-creative-intelligence-suite",
        "bmad-utility-skills",
        "bmad-manticore",
        "bmad-method-test-architecture-enterprise",
    ):
        assert by_name[name].wired.value == "unwired"


def test_fail_open_probe_never_aborts_whole_report(tmp_path: Path):
    """One probe raising / returning None must not stop the other 12 packages."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")

    def boom_npm(name: str) -> str | None:
        if name == "bmad-method":
            raise RuntimeError("npm down")
        return "9.9.9"

    def none_github(_owner_repo: str, _package: str | None = None) -> str | None:
        return None

    hooks = ProbeHooks(
        npm=boom_npm,
        github=none_github,
        channel=lambda _p: None,
        recipe=lambda _r, _p: "1.0.0",
        installed=lambda _r, _p: None,
        wired=lambda _r, pkg: StageProbe(value="unwired", ok=True),
    )
    report = build_pipeline_truth_report(tmp_path, hooks=hooks)
    assert len(report.packages) == 13
    method = next(p for p in report.packages if p.name == "bmad-method")
    assert method.upstream_npm.ok is False
    # Sibling package still present with a successful npm probe.
    forge = next(p for p in report.packages if p.name == "bmad-module-skill-forge")
    assert forge.upstream_npm.value == "9.9.9"
    assert forge.upstream_npm.ok is True


def test_cli_pipeline_truth_baseline_json(capsys):
    """`--baseline` replays the dated 2026-08-22 record over the roster of that date, all 13 rows."""
    rc = main(["suite", "pipeline-truth", "--baseline", "--json"])
    assert rc == EXIT_OK
    payload = json.loads(capsys.readouterr().out)
    assert payload["package_count"] == 13
    assert payload["baseline_id"] == BASELINE_ID_2026_08_22
    names = [p["name"] for p in payload["packages"]]
    assert names == [p.name for p in SUITE_PACKAGES]
    method = next(p for p in payload["packages"] if p["name"] == "bmad-method")
    assert method["channel"]["value"] == "6.3.0"
    assert "channel" in method["drifts"]
    mybmad = next(p for p in payload["packages"] if p["name"] == "mybmad-dashboard")
    assert mybmad["upstream_github"]["value"] == "0.1.0"


def test_suite_duty_lists_verb_when_bare():
    result = SuiteDuty().run(type("NS", (), {"suite_verb": None})())
    assert result.ok is True
    assert "pipeline-truth" in result.summary


def test_name_drifts_channel_and_wired():
    pkg = PackageTruth(
        name="x",
        upstream_npm=StageProbe("6.11.0", True),
        upstream_github=StageProbe("6.11.0", True),
        recipe=StageProbe("6.11.0", True),
        channel=StageProbe("6.3.0", True),
        installed=StageProbe("6.11.0", True),
        wired=StageProbe("unwired", True),
    )
    assert name_drifts(pkg) == ("channel", "wired")


def test_name_drifts_recipe_when_behind_upstream():
    pkg = PackageTruth(
        name="x",
        upstream_npm=StageProbe("2.0.0", True),
        upstream_github=StageProbe("2.0.0", True),
        recipe=StageProbe("1.0.0", True),
        channel=StageProbe("1.0.0", True),
        installed=StageProbe("1.0.0", True),
        wired=StageProbe("wired", True),
    )
    assert "recipe" in name_drifts(pkg)


def test_name_drifts_installed_when_behind_recipe():
    pkg = PackageTruth(
        name="x",
        upstream_npm=StageProbe("2.0.0", True),
        upstream_github=StageProbe("2.0.0", True),
        recipe=StageProbe("2.0.0", True),
        channel=StageProbe("2.0.0", True),
        installed=StageProbe("1.0.0", True),
        wired=StageProbe("wired", True),
    )
    assert "installed" in name_drifts(pkg)


def test_name_drifts_wired_when_probe_failed():
    pkg = PackageTruth(
        name="x",
        upstream_npm=StageProbe("1.0.0", True),
        upstream_github=StageProbe("1.0.0", True),
        recipe=StageProbe("1.0.0", True),
        channel=StageProbe("1.0.0", True),
        installed=StageProbe("1.0.0", True),
        wired=StageProbe(None, False, detail="boom"),
    )
    assert "wired" in name_drifts(pkg)


def test_wired_census_detects_bmad_dirs(tmp_path: Path):
    from pyforge.steward.suite import probe_wired

    (tmp_path / "_bmad" / "core").mkdir(parents=True)
    (tmp_path / "_bmad" / "bmm").mkdir(parents=True)
    pkg = SuitePackageDef(name="bmad-method", wire_bmad_dirs=("core", "bmm"))
    assert probe_wired(tmp_path, pkg).value == "wired"


def test_wired_census_detects_skill_prefix(tmp_path: Path):
    from pyforge.steward.suite import probe_wired

    skills = tmp_path / ".agents" / "skills"
    skills.mkdir(parents=True)
    (skills / "bmad-loop-setup").mkdir()
    pkg = SuitePackageDef(name="bmad-loop", wire_skill_prefixes=("bmad-loop-",))
    assert probe_wired(tmp_path, pkg).value == "wired"


def test_read_recipe_version_rejects_yaml_float(tmp_path: Path):
    recipe = tmp_path / "recipes" / "pkg"
    recipe.mkdir(parents=True)
    (recipe / "recipe.yaml").write_text("context:\n  version: 1.2\n", encoding="utf-8")
    assert read_recipe_version(tmp_path, "pkg") is None


def test_read_recipe_version_accepts_int(tmp_path: Path):
    recipe = tmp_path / "recipes" / "pkg"
    recipe.mkdir(parents=True)
    (recipe / "recipe.yaml").write_text("context:\n  version: 2\n", encoding="utf-8")
    assert read_recipe_version(tmp_path, "pkg") == "2"


def test_fetch_github_latest_non_dict_body_fail_open(monkeypatch):
    class _Resp:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

        def read(self):
            return b'["not", "a", "mapping"]'

    monkeypatch.setattr(
        "pyforge.steward.suite.urllib.request.urlopen",
        lambda *a, **k: _Resp(),
    )
    assert fetch_github_latest("owner/repo", "some-pkg") is None


# ── Story 46.9: installer-tree `installed` stage reads the APPLIED core ────
# Story 165.3: the applied core is read from the v7 install record (the module record that lists the `bmad` skill, and
# the lock), never from the 6.x manifest; these tests plant the record.


def _write_core_record(repo: Path, version: str, *, lock_ref: str | None = None) -> None:
    """The v7 record of an installed core: `bmod-core-tools` lists `bmad`, whose folder and lock entry are there."""
    skills = repo / ".agents" / "skills"
    (skills / "bmod-core-tools").mkdir(parents=True, exist_ok=True)
    (skills / "bmod-core-tools" / "bmod.toml").write_text(
        f'[bmod]\ncode = "core-tools"\nversion = "{version}"\nskills = ["bmad"]\n', encoding="utf-8"
    )
    (skills / "bmad").mkdir(exist_ok=True)
    (skills / "bmad" / "bmod.toml").write_text('[skill]\nbmod = "bmod-core-tools"\n', encoding="utf-8")
    ref = lock_ref if lock_ref is not None else f"v{version}"
    lock = {"version": 2, "skills": {"bmad": {"source": "acme/core", "ref": ref}}}
    (repo / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")


def _write_conda_meta(repo: Path, version: str) -> None:
    meta_dir = repo / ".pixi" / "envs" / "pyforge-guild" / "conda-meta"
    meta_dir.mkdir(parents=True, exist_ok=True)
    (meta_dir / f"bmad-method-{version}-h98f672e_0.json").write_text("{}", encoding="utf-8")


def test_read_applied_core_version_reads_the_install_record(tmp_path: Path):
    from pyforge.steward.suite import read_applied_core_version

    _write_core_record(tmp_path, "7.2.1")
    assert read_applied_core_version(tmp_path) == "7.2.1"


def test_read_applied_core_version_absent_record_fails_open(tmp_path: Path):
    from pyforge.steward.suite import read_applied_core_version

    assert read_applied_core_version(tmp_path) is None


def test_read_applied_core_version_falls_back_to_the_lock_tag_and_not_to_a_commit(tmp_path: Path):
    """A module record that does not parse leaves the lock's release tag for `bmad`; a ref that is a commit is no
    version, so the read fails open."""
    from pyforge.steward.suite import read_applied_core_version

    _write_core_record(tmp_path, "7.2.1")
    (tmp_path / ".agents/skills/bmod-core-tools/bmod.toml").write_text("[bmod\n", encoding="utf-8")
    assert read_applied_core_version(tmp_path) == "7.2.1"
    _write_core_record(tmp_path, "7.2.1", lock_ref="5b9138e610fb5f9d16e302b4be3f5f031f440864")
    (tmp_path / ".agents/skills/bmod-core-tools/bmod.toml").write_text("[bmod\n", encoding="utf-8")
    assert read_applied_core_version(tmp_path) is None


@pytest.mark.parametrize(
    ("ref", "version"),
    [
        ("v7.2.1", "7.2.1"),
        ("v7.10.0", "7.10.0"),
        ("v7.0.0-alpha.3", "7.0.0-alpha.3"),
        ("v7", None),
        ("v7foo", None),
        ("v7.2", None),
        ("v7.2.1junk", None),
        ("v7.2.1/../x", None),
        ("7.2.1", None),
        ("main", None),
    ],
)
def test_the_lock_tag_fallback_reads_only_a_release_tag_as_a_version(tmp_path: Path, ref: str, version: str | None):
    """The review of Story 165.3 (D13): the one version test of the lock-tag fallback takes `v` and a release version,
    and nothing that only starts like one."""
    from pyforge.steward.suite import read_applied_core_version

    _write_core_record(tmp_path, "7.2.1", lock_ref=ref)
    (tmp_path / ".agents/skills/bmod-core-tools/bmod.toml").write_text("[bmod\n", encoding="utf-8")
    assert read_applied_core_version(tmp_path) == version


def test_read_applied_core_version_an_unreadable_lock_fails_open(tmp_path: Path):
    """The review of Story 165.3: a lock that does not parse leaves the applied core unknown; it never raises."""
    from pyforge.steward.suite import read_applied_core_version

    _write_core_record(tmp_path, "7.2.1")
    (tmp_path / "skills-lock.json").write_text("{not json", encoding="utf-8")
    assert read_applied_core_version(tmp_path) is None


def test_installer_tree_installed_stage_record_only_no_conda_meta(tmp_path: Path):
    """AC: record-only, no conda-meta -> installed = the record's version, ok=True, no drift."""
    from pyforge.steward.suite import ProbeHooks, _installer_tree_installed_stage

    _write_core_record(tmp_path, "7.2.1")
    stage = _installer_tree_installed_stage(tmp_path, "bmad-method", hooks=ProbeHooks())
    assert stage.value == "7.2.1"
    assert stage.ok is True
    assert stage.detail is None


def test_installer_tree_installed_stage_applied_wins_on_disagreement(tmp_path: Path):
    """AC: the 2026-09-05 shape on v7 -- the record says 7.2.1, conda-meta 7.3.0 -> applied (7.2.1) wins, detail
    names both, name_drifts gains core_applied_env_drift."""
    from pyforge.steward.suite import (
        PackageTruth,
        ProbeHooks,
        StageProbe,
        _installer_tree_installed_stage,
        name_drifts,
    )

    _write_core_record(tmp_path, "7.2.1")
    _write_conda_meta(tmp_path, "7.3.0")
    stage = _installer_tree_installed_stage(tmp_path, "bmad-method", hooks=ProbeHooks())
    assert stage.value == "7.2.1"
    assert stage.ok is True
    assert "7.2.1" in stage.detail
    assert "7.3.0" in stage.detail
    assert "core-applied-env-drift" in stage.detail

    pkg = PackageTruth(
        name="bmad-method",
        upstream_npm=StageProbe("7.2.1", True),
        upstream_github=StageProbe("7.2.1", True),
        recipe=StageProbe("7.2.1", True),
        channel=StageProbe("7.2.1", True),
        installed=stage,
        wired=StageProbe("present", True),
    )
    assert "core_applied_env_drift" in name_drifts(pkg)


def test_installer_tree_installed_stage_no_record_and_no_environment_reads_nothing(tmp_path: Path):
    """DW-steward-164-5-4: neither the record nor conda-meta -> no value, not ok, the fallback's own detail."""
    from pyforge.steward.suite import ProbeHooks, _installer_tree_installed_stage

    stage = _installer_tree_installed_stage(tmp_path, "bmad-method", hooks=ProbeHooks())
    assert (stage.value, stage.ok, stage.detail) == (None, False, "probe returned nothing")


def test_installer_tree_installed_stage_record_and_environment_that_agree_name_no_drift(tmp_path: Path):
    """DW-steward-164-5-4: the record and conda-meta both say 7.2.1 -> that version, ok, and no drift detail."""
    from pyforge.steward.suite import ProbeHooks, _installer_tree_installed_stage

    _write_core_record(tmp_path, "7.2.1")
    _write_conda_meta(tmp_path, "7.2.1")
    stage = _installer_tree_installed_stage(tmp_path, "bmad-method", hooks=ProbeHooks())
    assert (stage.value, stage.ok, stage.detail) == ("7.2.1", True, None)


def test_installer_tree_installed_stage_falls_back_when_the_record_is_absent(tmp_path: Path):
    """AC: no install record -> unchanged conda-meta fallback, no new drift."""
    from pyforge.steward.suite import (
        PackageTruth,
        ProbeHooks,
        StageProbe,
        _installer_tree_installed_stage,
        name_drifts,
    )

    _write_conda_meta(tmp_path, "6.12.0")
    stage = _installer_tree_installed_stage(tmp_path, "bmad-method", hooks=ProbeHooks())
    assert stage.value == "6.12.0"
    assert stage.ok is True
    assert stage.detail is None

    pkg = PackageTruth(
        name="bmad-method",
        upstream_npm=StageProbe("6.12.0", True),
        upstream_github=StageProbe("6.12.0", True),
        recipe=StageProbe("6.12.0", True),
        channel=StageProbe("6.12.0", True),
        installed=stage,
        wired=StageProbe("present", True),
    )
    assert "core_applied_env_drift" not in name_drifts(pkg)


def test_cli_pipeline_truth_json_exits_as_today_on_a_tree_with_no_6x_manifest(tmp_path: Path, monkeypatch, capsys):
    """Then (Story 165.3): `steward suite pipeline-truth --json` exits as it does today on a v7 tree, which holds no
    6.x manifest; the applied core and the method's wired stage come from the install record."""
    _write_core_record(tmp_path, "7.2.1")
    monkeypatch.setattr(suite_module, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(
        suite_module,
        "ProbeHooks",
        lambda: ProbeHooks(npm=lambda _n: None, github=lambda *_a: None, channel=lambda _p: None),
    )

    rc = main(["suite", "pipeline-truth", "--json"])

    assert rc == EXIT_OK
    method = next(p for p in json.loads(capsys.readouterr().out)["packages"] if p["name"] == "bmad-method")
    assert method["installed"]["value"] == "7.2.1"
    assert method["wired"]["value"] == "present"
    assert not any(p.name == "manifest.yaml" for p in tmp_path.rglob("*"))


#: The 6.x manifest's folder, spelled in parts so that no string constant of this file holds it.
_SIX_X_CONFIG_DIR = "_" + "config"


def _folded(node: ast.AST) -> str | None:
    """The text of a string constant, or of strings joined with ``+``; ``None`` for anything computed at run time."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = _folded(node.left), _folded(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _six_x_manifest_plants(source: str) -> list[str]:
    """Each string constant of ``source`` that can plant the 6.x manifest: one with the manifest's folder as a path
    segment (the folder's name alone is a path built in components), or one that holds both the folder's name and the
    manifest's file name. Strings joined with ``+`` are judged whole (DW-steward-165-3-10), except the folder's name
    alone, which is how this file spells it. The file name alone stays legal, so a test may assert that no such file
    exists."""
    tree = ast.parse(source)
    parts = {id(part) for node in ast.walk(tree) if _folded(node) is not None for part in ast.iter_child_nodes(node)}
    found = []
    for node in ast.walk(tree):
        text = _folded(node)
        if text is None or id(node) in parts:
            continue
        if isinstance(node, ast.BinOp) and text == _SIX_X_CONFIG_DIR:
            continue
        if _SIX_X_CONFIG_DIR in re.split(r"[/\\]", text) or (_SIX_X_CONFIG_DIR in text and "manifest.yaml" in text):
            found.append(f"line {node.lineno}: {text!r}")
    return found


def test_the_pipeline_truth_and_session_tests_plant_no_6x_manifest():
    """Then (Story 165.3): their tests plant no 6.x manifest, whether the path is one literal or built in parts."""
    here = Path(__file__).parent
    for name in ("test_suite_pipeline_truth.py", "test_session.py"):
        assert _six_x_manifest_plants((here / name).read_text(encoding="utf-8")) == [], name


# The 6.x plant this file held before Story 165.3 (`git show b04c01cc82:` this file, its `_write_manifest` helper and
# the malformed-manifest test), with the folder written as a placeholder so that this constant holds no plant itself.
_THE_OLD_PLANT = """
def _write_manifest(repo: Path, version: str) -> None:
    manifest = repo / "_bmad" / "@CFG@" / "manifest.yaml"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(f"installation:\\n  version: {version}\\n", encoding="utf-8")


def test_read_applied_core_version_malformed_yaml_fails_open(tmp_path: Path):
    manifest = tmp_path / "_bmad" / "@CFG@" / "manifest.yaml"
    manifest.parent.mkdir(parents=True)
    manifest.write_text("installation: [this is not a mapping\\n", encoding="utf-8")
"""


def test_the_no_plant_guard_finds_the_old_helper_and_a_one_literal_path():
    old = _THE_OLD_PLANT.replace("@CFG@", _SIX_X_CONFIG_DIR)
    assert _six_x_manifest_plants(old) == [f"line 3: {_SIX_X_CONFIG_DIR!r}", f"line 9: {_SIX_X_CONFIG_DIR!r}"]
    literal = "_bmad/" + _SIX_X_CONFIG_DIR + "/manifest.yaml"
    assert _six_x_manifest_plants(f"path = {literal!r}\n") == [f"line 1: {literal!r}"]
    assert _six_x_manifest_plants('assert not any(p.name == "manifest.yaml" for p in tmp_path.rglob("*"))\n') == []


def test_the_no_plant_guard_finds_a_manifest_path_joined_with_plus():
    """DW-steward-165-3-10: a path split across `+` constants (neither holds the folder) is folded and judged whole; the
    folder's name joined alone, as this file spells it, is no path."""
    folded = "_bmad/" + _SIX_X_CONFIG_DIR + "/manifest.yaml"
    assert _six_x_manifest_plants('path = "_bmad/" + "_conf" + "ig/manifest.yaml"\n') == [f"line 1: {folded!r}"]
    assert _six_x_manifest_plants('path = "_bmad/_con" + "fig"\n') == [f"line 1: {'_bmad/' + _SIX_X_CONFIG_DIR!r}"]
    assert _six_x_manifest_plants('name = "_" + "config"\n') == []
    assert _six_x_manifest_plants('name = "manifest" + ".yaml"\n') == []


def test_installer_tree_installed_stage_live_repo_follows_the_trees_two_reads():
    """The installer-tree `installed` stage, on THIS repository's real tree, is
    the stage that follows from the tree's two reads: the tracked v7 install
    record (applied; Story 165.3) and the newest ``bmad-method``
    conda-meta record under this checkout's own, untracked ``.pixi/envs/*``
    (env). Which reads exist is a fact about the machine, not about the repo,
    so the expected stage is derived from the two reads, never from a version
    literal; the fixture tests above hold each shape's literals on planted
    trees, and this test is the live-tree confirmation they cannot give. It
    never skips: a disagreement between the reads is a verdict the stage
    reports (``steward suite pipeline-truth`` and doctor's version-drift check
    surface it), not a failure of this test.

    - both present and different: the applied version wins, ok, and the detail
      is exactly the stable drift sentinel naming both versions;
    - both present and equal, or only one present: that version, ok, no detail;
    - neither present: not ok, the helper's own "nothing" detail.
    """
    from pyforge.steward.suite import (
        ProbeHooks,
        _installer_tree_installed_stage,
        read_applied_core_version,
        read_installed_version,
        repo_root,
    )

    repo = repo_root()
    applied = read_applied_core_version(repo)
    env = read_installed_version(repo, "bmad-method")
    stage = _installer_tree_installed_stage(repo, "bmad-method", hooks=ProbeHooks())

    if applied is not None and env is not None and applied != env:
        expected = (applied, True, f"applied {applied} / env {env} -- core-applied-env-drift")
    elif applied is not None or env is not None:
        expected = (applied if applied is not None else env, True, None)
    else:
        expected = (None, False, "probe returned nothing")
    assert (stage.value, stage.ok, stage.detail) == expected, f"reads: applied={applied!r}, env={env!r}"


def test_build_package_truth_installer_tree_class_uses_new_helper(tmp_path: Path):
    """`build_package_truth` branches the installed-stage computation on
    `install_class == INSTALL_CLASS_INSTALLER_TREE` -- every other class's
    computation is byte-for-byte unchanged."""
    from pyforge.steward.suite import (
        INSTALL_CLASS_INSTALLER_TREE,
        ProbeHooks,
        SuitePackageDef,
        build_package_truth,
    )

    _write_core_record(tmp_path, "6.11.0")
    _write_conda_meta(tmp_path, "6.12.0")
    pkg = SuitePackageDef(
        name="bmad-method",
        wire_bmad_dirs=("core", "bmm"),
        install_class=INSTALL_CLASS_INSTALLER_TREE,
    )
    offline_hooks = ProbeHooks(
        npm=lambda _n: None,
        github=lambda *_a: None,
        channel=lambda _p: None,
    )
    truth = build_package_truth(tmp_path, pkg, hooks=offline_hooks)
    assert truth.installed.value == "6.11.0"
    assert "core_applied_env_drift" in truth.drifts
