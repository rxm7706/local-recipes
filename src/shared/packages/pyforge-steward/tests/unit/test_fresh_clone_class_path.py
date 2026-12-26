"""Story 31.3 — fresh clone class-path is proven (install-class CAP-29)."""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

import pytest

from pyforge.steward.cli import EXIT_OK, build_parser, main
from pyforge.steward.fresh_clone import (
    _IMPROVISED_INSTALLER,
    FRESH_CLONE_HEADING,
    _pixi_task_table_present,
    native_fragments_in_section,
    prove,
)
from pyforge.steward.provision import module_provision_hint
from pyforge.steward.suite import INSTALL_CLASS_PLAYBOOK_REL, INSTALL_MATRIX_REL, SUITE_PACKAGES, probe_wired

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "pixi.toml").is_file() and (parent / "_bmad-output").is_dir():
            return parent
    raise AssertionError("could not locate repository root from test file")


def _playbook() -> Path:
    return _repo_root() / INSTALL_CLASS_PLAYBOOK_REL


def _matrix() -> Path:
    return _repo_root() / INSTALL_MATRIX_REL


def _section() -> str:
    text = _playbook().read_text(encoding="utf-8")
    idx = text.find(FRESH_CLONE_HEADING)
    assert idx >= 0, "playbook missing CAP-29 fresh-clone heading"
    rest = text[idx:]
    nxt = rest.find("\n## ", 1)
    return rest if nxt < 0 else rest[:nxt]


def test_provision_help_names_prove_class_path_without_inventing_natives(capsys):
    with pytest.raises(SystemExit) as exc:
        build_parser().parse_args(["provision", "--help"])
    assert exc.value.code == 0
    out = capsys.readouterr().out
    assert "--prove-class-path" in out
    assert "--runner" in out
    assert "install-class-playbook.md" in out
    assert "npx " not in out
    assert "uv tool install" not in out


def test_fresh_clone_native_commands_are_cited_from_matrix():
    matrix = _matrix().read_text(encoding="utf-8")
    section = _section()
    fragments = native_fragments_in_section(section)
    assert fragments, "CAP-29 section must cite native commands"
    for fragment in fragments:
        assert fragment in matrix, f"invented native fragment {fragment!r}"
    assert any(f.startswith("uv tool install ") for f in fragments)
    # The method rows of a clone come from the module set; the installer's own form is for another project, so the
    # section gives none (the review of Story 173.3).
    assert not any(f.startswith("bmad-method install") for f in fragments)
    assert "pyforge steward provision --module <row>" in section
    assert "pyforge steward upgrade bmad-core --target <ref> --apply" in section
    # A dashboard is built by its recipe: `build.sh` alone and the upstream's own build have no source to build here.
    for name in ("bmad-dashboard", "mybmad-dashboard"):
        assert f"pixi run -e cfe recipe-build recipes/{name}" in fragments
    manifest = tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))
    assert "recipe-build" in manifest["feature"]["cfe-tasks"]["tasks"]
    assert "cfe-tasks" in manifest["environments"]["cfe"]["features"]
    assert "npx " not in section
    assert "marshal init" in section
    assert "steward provision --module skf" in section
    assert "steward provision --plugin labs --skill" in section
    # Atlas Story 30.1: Kedro-Viz publishes as a workflow artifact, not through `steward deploy dashboard`.
    assert "kedro-viz-export" in section
    assert "viz-publish-stage" in section
    assert "steward deploy dashboard" not in section
    assert "/console/" in section
    assert "Use this template" in section


def test_fresh_clone_path_rejects_improvised_npm_installer():
    section = _section()
    assert _IMPROVISED_INSTALLER.search(section) is None
    poisoned = section + "\nThen run `node -e 'new Installer().run()'`\n"
    assert _IMPROVISED_INSTALLER.search(poisoned)


def test_the_class_path_provisions_skill_forge_as_the_module_set_says():
    """Story 173.3: the section names the command the hint derives from the module set, whose row Skill Forge is."""
    command = module_provision_hint("skf", cwd=_repo_root())
    assert command is not None
    assert command in _section()


_CLASS_PATH_COMMANDS = "`marshal init <slug>`, `pyforge steward provision --module skf`, `kedro-viz-export`"


@pytest.mark.parametrize(
    ("section", "reason"),
    [
        ("`steward provision --module bmb`", "provisions 'bmb', and docs/governance/bmad-module-set.toml holds no row"),
        ("`steward provision --plugin plans`", "provisions 'plans', and docs/governance/bmad-module-set.toml holds"),
        ("`steward provision --runner bmad-loop --env x`", "runs the retired provision --runner"),
        ("`npx bmad-module-skill-forge install`", "invented native fragment 'npx bmad-module-skill-forge install'"),
        ("`bmad-method install --custom-source x`", "invented native fragment 'bmad-method install --custom-source x'"),
        ("`steward provision --module skf --json`", None),
    ],
    ids=["no-such-module", "no-such-plugin", "retired-runner", "package-runner", "uncited-installer", "a-row"],
)
def test_prove_names_a_command_the_tree_does_not_hold(tmp_path: Path, section: str, reason: str | None):
    """Story 173.3, on a tree of its own whose module set holds one row, `skf`."""
    files = {
        INSTALL_CLASS_PLAYBOOK_REL: f"{FRESH_CLONE_HEADING}\n\n{_CLASS_PATH_COMMANDS}\n{section}\n",
        INSTALL_MATRIX_REL: "no native command\n",
        "docs/governance/bmad-module-set.toml": '[[source]]\nname = "skf"\n',
    }
    for relative, text in files.items():
        (tmp_path / relative).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / relative).write_text(text, encoding="utf-8")

    about_the_section = [f for f in prove(tmp_path).failures if not f.startswith("bmad-")]

    if reason is None:
        assert about_the_section == []
    else:
        (failure,) = about_the_section
        assert reason in failure


def test_prove_asks_for_the_loop_home_and_the_skill_forge_command(tmp_path: Path):
    playbook = tmp_path / INSTALL_CLASS_PLAYBOOK_REL
    playbook.parent.mkdir(parents=True)
    playbook.write_text(f"{FRESH_CLONE_HEADING}\n\nnothing\n", encoding="utf-8")

    failures = prove(tmp_path).failures

    assert any("does not cite marshal init" in f for f in failures)
    assert any("does not cite steward provision --module skf" in f for f in failures)


def test_deleted_guildhall_pixi_tasks_stay_gone():
    pixi = (_repo_root() / "pixi.toml").read_text(encoding="utf-8")
    for task in (
        "dashboard-gen",
        "dashboard-watch",
        "dashboard-check",
        "dashboard-drift-check",
    ):
        assert not _pixi_task_table_present(pixi, task), task
    section = _section()
    assert "`dashboard-gen`" not in section
    assert "`pixi run dashboard-gen`" not in section


def test_live_checkout_proves_six_class_outcomes():
    report = prove(_repo_root())
    assert report.ok, report.summary()
    by_name = {o.name: o for o in report.outcomes}
    assert by_name["bmad-method"].actual == "present"
    assert by_name["bmad-loop"].actual == "provisionable"
    assert by_name["bmad-module-skill-forge"].actual == "present"
    # Story 46.9: this repo's own live state has all four Story 46.5-
    # consented skills provisioned, so the corrected plugin-path probe
    # reports "wired", not the stale "documented".
    assert by_name["bmad-labs-skills"].actual == "wired"
    assert by_name["bmad-dashboard"].actual == "runnable"
    assert by_name["bmad-module-template"].actual == "n/a"
    assert by_name["bmad-module-template"].actual != "wired"


def _dashboard_repo(tmp_path: Path, *, task: bool = True, upload: str | None = "kedro-viz-export") -> Path:
    """A checkout with only what the bmad-dashboard class reads: playbook, pixi.toml, the producer."""
    playbook = tmp_path / INSTALL_CLASS_PLAYBOOK_REL
    playbook.parent.mkdir(parents=True)
    playbook.write_text("Kedro-Viz: `viz-publish-stage`, `kedro-viz-export`; Lane 1 `/console/`.\n", encoding="utf-8")
    pixi = "[workspace]\n" + ("[feature.pyforge-atlas.tasks.viz-publish-stage]\ncmd = 'true'\n" if task else "")
    (tmp_path / "pixi.toml").write_text(pixi, encoding="utf-8")
    workflow = tmp_path / ".github" / "workflows" / "kedro-viz-publish.yml"
    workflow.parent.mkdir(parents=True)
    steps = [{"run": "pixi run -e pyforge-atlas viz-publish-stage"}]
    if upload is not None:
        steps.append(
            {"uses": "actions/upload-artifact@v4", "with": {"name": upload, "path": "docs/dashboard/kedro-viz/"}}
        )
    workflow.write_text(json.dumps({"jobs": {"publish": {"steps": steps}}}), encoding="utf-8")
    return tmp_path


@pytest.mark.parametrize(
    ("kwargs", "reason"),
    [
        ({}, None),
        ({"task": False}, "viz-publish-stage] missing (the Kedro-Viz producer)"),
        ({"upload": None}, "uploads no kedro-viz-export artifact"),
        ({"upload": "something-else"}, "uploads no kedro-viz-export artifact"),
    ],
    ids=["wired", "no-stage-task", "no-upload", "wrong-artifact"],
)
def test_dashboard_runnable_reads_the_kedro_viz_producer_not_a_tracked_export(tmp_path: Path, kwargs, reason):
    """Atlas Story 30.1: runnable means the producer is wired; no docs/dashboard/kedro-viz/ is ever asked for."""
    from pyforge.steward.fresh_clone import _dashboard_runnable

    repo = _dashboard_repo(tmp_path, **kwargs)
    assert not (repo / "docs" / "dashboard" / "kedro-viz").exists()
    playbook = next(repo.rglob("install-class-playbook.md")).read_text(encoding="utf-8")
    outcome = _dashboard_runnable(repo, playbook, (repo / "pixi.toml").read_text(encoding="utf-8"))
    if reason is None:
        assert outcome.ok and outcome.actual == "runnable", outcome.detail
        return
    assert not outcome.ok
    assert outcome.actual == "not-runnable"
    assert reason in outcome.detail


def test_template_into_repo_never_wired():
    pkg = next(p for p in SUITE_PACKAGES if p.name == "bmad-module-template")
    probe = probe_wired(_repo_root(), pkg)
    assert probe.value == "n/a"


def test_prove_fails_when_playbook_improvises_installer(tmp_path: Path):
    playbook = tmp_path / INSTALL_CLASS_PLAYBOOK_REL
    playbook.parent.mkdir(parents=True)
    matrix = tmp_path / INSTALL_MATRIX_REL
    matrix.parent.mkdir(parents=True, exist_ok=True)  # the playbook's folder since CHNSTN-CAP-11
    matrix.write_text("npx bmad-method install\n", encoding="utf-8")
    playbook.write_text(
        FRESH_CLONE_HEADING  # the heading as the page writes it (Story 165.5)
        + "\n\nDrive `new Installer()` from the transcript.\n",
        encoding="utf-8",
    )
    (tmp_path / "pixi.toml").write_text("[workspace]\n", encoding="utf-8")
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "bmad-loop-worktree").write_text("#!/bin/sh\n", encoding="utf-8")
    report = prove(tmp_path)
    assert not report.ok
    assert any("Installer" in f for f in report.failures)


def test_cli_prove_class_path_on_live_checkout(capsys):
    rc = main(["provision", "--prove-class-path"])
    out = capsys.readouterr().out
    assert rc == EXIT_OK, out
    assert "PASS" in out
    rc_json = main(["provision", "--prove-class-path", "--json"])
    payload = json.loads(capsys.readouterr().out)
    assert rc_json == EXIT_OK
    assert payload["ok"] is True
    names = {row["name"] for row in payload["outcomes"]}
    assert names >= {
        "bmad-method",
        "bmad-loop",
        "bmad-module-skill-forge",
        "bmad-labs-skills",
        "bmad-dashboard",
        "bmad-module-template",
    }


@pytest.mark.parametrize(
    ("pixi", "present"),
    [
        ('[feature.local-recipes.tasks.dashboard-gen]\ncmd = "true"\n', True),
        # steward Story 159.4: the factory's tasks left `local-recipes`, so a deleted task can return in any feature
        ('[feature.cfe-tasks.tasks.dashboard-gen]\ncmd = "true"\n', True),
        ('[feature.guild-tasks.tasks.dashboard-gen]\ncmd = "true"\n', True),
        ('[tasks.dashboard-gen]\ncmd = "true"\n', True),
        # the review of steward Epic 159: an inline key in a tasks table, and a target's tasks
        ('[feature.guild-tasks.tasks]\ndashboard-gen = "true"\n', True),
        ('[tasks]\ndashboard-gen = { cmd = "true" }\n', True),
        ('[feature.cfe-tasks.target.linux-64.tasks.dashboard-gen]\ncmd = "true"\n', True),
        ('[target.win-64.tasks]\ndashboard-gen = "true"\n', True),
        ('[feature.guild-tasks.tasks.dashboard-gen-docs]\ncmd = "true"\n', False),
        ("# [feature.cfe-tasks.tasks.dashboard-gen]\n", False),
    ],
)
def test_a_deleted_task_table_is_seen_in_any_feature(pixi: str, present: bool) -> None:
    assert _pixi_task_table_present(pixi, "dashboard-gen") is present
