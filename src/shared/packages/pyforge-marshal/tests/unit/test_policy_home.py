"""Story 139.8: a station's policy, the gate's fence, the default epic surface and the upstream register follow the
ticket tree (``pyforge.core.planning_store``).

Every test runs on a written fixture checkout under ``tmp_path``; the tracked tree is read by
``test_policy_home_live_tree.py``.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pytest
from pyforge.core.planning_store import execution_dir, initiative_dir

from pyforge.marshal.cli import config as config_module
from pyforge.marshal.cli import gate as gate_module
from pyforge.marshal.cli import upstream as upstream_cli
from pyforge.marshal.cli.main import main
from pyforge.marshal.core.gate import default_epic_surface

_POLICY = "marshal-policy.toml"


def _root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    monkeypatch.setattr(config_module, "repo_root", lambda: root)
    monkeypatch.setattr(gate_module, "repo_root", lambda: root)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    return root


def _plant(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    return path


def _config_json(capsys: pytest.CaptureFixture[str], *argv: str) -> dict:
    exit_code = main(["config", *argv, "--format", "json"])
    payload = json.loads(capsys.readouterr().out)
    payload["exit_code"] = exit_code
    return payload


# --- the project layer ------------------------------------------------------------------------------------------


@pytest.mark.parametrize("slug", ["pyforge-marshal", "marshal"])
def test_a_station_policy_path_is_in_its_initiative_folder(tmp_path, monkeypatch, slug):
    root = _root(tmp_path, monkeypatch)
    assert config_module.conventional_project_policy_path(slug) == initiative_dir(root, "marshal") / _POLICY


def test_a_station_composes_its_project_layer_from_the_initiative_folder(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    _plant(initiative_dir(root, "doctor") / _POLICY, 'verify_commands = ["true"]\n')

    payload = _config_json(capsys, "--project", "pyforge-doctor")

    assert payload["exit_code"] == 0
    assert payload["data"]["policy"]["verify_commands"]["layer"] == "project"
    assert payload["data"]["policy"]["verify_commands"]["value"] == ["true"]


def test_a_station_policy_left_at_the_pre_move_place_is_not_read(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    old = root / "_bmad-output" / "projects" / "pyforge-doctor" / "planning-artifacts" / _POLICY
    _plant(old, 'verify_commands = ["true"]\n')

    payload = _config_json(capsys, "--project", "pyforge-doctor")

    assert payload["data"]["policy"]["verify_commands"]["layer"] != "project"


def test_a_slug_that_names_no_station_keeps_its_pre_move_place(tmp_path, monkeypatch):
    """Reading 3 of the plan: only the eight stations have an initiative, so only their policies moved."""
    root = _root(tmp_path, monkeypatch)
    assert config_module.conventional_project_policy_path("acme") == (
        root / "_bmad-output" / "projects" / "acme" / "planning-artifacts" / _POLICY
    )


def test_the_four_layers_keep_their_order_with_the_project_layer_in_the_initiative_folder(
    tmp_path, monkeypatch, capsys
):
    root = _root(tmp_path, monkeypatch)
    _plant(
        root / "_bmad-output" / "policy-defaults.toml",
        'gate_mode = "per-epic"\nverify_commands = ["repo"]\nmax_dev_attempts = 4\n',
    )
    _plant(initiative_dir(root, "scribe") / _POLICY, 'verify_commands = ["project"]\nmax_dev_attempts = 5\n')

    payload = _config_json(capsys, "--project", "pyforge-scribe", "--set", "max_dev_attempts=6")
    policy = payload["data"]["policy"]

    assert payload["exit_code"] == 0, payload["findings"]
    assert policy["gate_mode"]["layer"] == "repo_defaults"
    assert policy["verify_commands"]["layer"] == "project"
    assert policy["verify_commands"]["value"] == ["project"]
    assert policy["max_dev_attempts"]["layer"] == "flag"
    assert policy["max_dev_attempts"]["value"] == 6
    assert policy["max_review_cycles"]["layer"] == "default"


# --- a checkout with no Tier-3 folder ---------------------------------------------------------------------------


def test_config_answers_the_same_with_and_without_the_tier3_folder_and_creates_none(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    _plant(initiative_dir(root, "warden") / _POLICY, 'verify_commands = ["true"]\n')
    tier3 = execution_dir(root, "warden")

    without = _config_json(capsys, "--project", "pyforge-warden")
    assert not tier3.parent.exists()

    tier3.mkdir(parents=True)
    with_folder = _config_json(capsys, "--project", "pyforge-warden")

    assert without == with_folder


def test_the_gate_answers_the_same_with_and_without_the_tier3_folder_and_creates_none(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    _plant(initiative_dir(root, "warden") / _POLICY, 'verify_commands = ["true"]\n')
    tier3 = execution_dir(root, "warden")

    first = main(["gate", "evaluate", "--project", "pyforge-warden", "--format", "json"])
    without = json.loads(capsys.readouterr().out)
    assert not tier3.parent.exists()

    tier3.mkdir(parents=True)
    second = main(["gate", "evaluate", "--project", "pyforge-warden", "--format", "json"])
    with_folder = json.loads(capsys.readouterr().out)

    assert first == second == 0
    assert without["data"]["commands"] == with_folder["data"]["commands"]
    assert without["verdict"] == with_folder["verdict"]


# --- the gate's fence -------------------------------------------------------------------------------------------


def test_the_gate_reads_a_station_policy_from_its_initiative_folder(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    _plant(initiative_dir(root, "herald") / _POLICY, 'verify_commands = ["true"]\n')

    exit_code = main(["gate", "evaluate", "--project", "pyforge-herald", "--format", "json"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert [entry["command"] for entry in payload["data"]["commands"]] == ["true"]
    assert payload["data"]["policy_source"] == str((initiative_dir(root, "herald") / _POLICY).resolve())


def test_a_station_policy_that_resolves_into_another_initiative_is_refused(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    marker = tmp_path / "victim-ran"
    victim = _plant(initiative_dir(root, "atlas") / _POLICY, f'verify_commands = ["touch {marker}"]\n')
    link = initiative_dir(root, "herald") / _POLICY
    link.parent.mkdir(parents=True)
    link.symlink_to(victim)

    exit_code = main(["gate", "evaluate", "--project", "pyforge-herald", "--format", "json"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code != 0
    assert "MRS-POLICY-004" in [finding["code"] for finding in payload["findings"]]
    assert payload["data"]["commands"] == []
    assert not marker.exists()


def test_a_station_policy_that_resolves_to_its_pre_move_place_is_refused(tmp_path, monkeypatch, capsys):
    """The old project folder is outside the initiative folder: the fence is the initiative folder."""
    root = _root(tmp_path, monkeypatch)
    marker = tmp_path / "old-place-ran"
    old = _plant(
        root / "_bmad-output" / "projects" / "pyforge-herald" / "planning-artifacts" / _POLICY,
        f'verify_commands = ["touch {marker}"]\n',
    )
    link = initiative_dir(root, "herald") / _POLICY
    link.parent.mkdir(parents=True)
    link.symlink_to(old)

    exit_code = main(["gate", "evaluate", "--project", "pyforge-herald", "--format", "json"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code != 0
    assert "MRS-POLICY-004" in [finding["code"] for finding in payload["findings"]]
    assert not marker.exists()


def test_a_station_policy_symlinked_inside_its_own_initiative_is_read(tmp_path, monkeypatch, capsys):
    root = _root(tmp_path, monkeypatch)
    shared = _plant(initiative_dir(root, "mason") / "shared" / "policy.toml", 'verify_commands = ["true"]\n')
    link = initiative_dir(root, "mason") / _POLICY
    link.symlink_to(shared)

    exit_code = main(["gate", "evaluate", "--project", "pyforge-mason", "--format", "json"])
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert payload["data"]["policy_source"] == str(shared.resolve())


# --- the derived default surface --------------------------------------------------------------------------------


def test_the_default_epic_surface_names_the_ticket_tree_and_the_tier3_folder():
    surface = default_epic_surface("pyforge-scribe")
    assert surface[:4] == (
        "src/shared/packages/pyforge-scribe/**",
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md",
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md",
        "_bmad-output/projects/pyforge-scribe/implementation-artifacts/**",
    )
    assert not any("planning-artifacts" in glob for glob in surface)


def test_the_default_epic_surface_leaves_a_station_governance_files_outside():
    import fnmatch

    surface = default_epic_surface("pyforge-scribe")
    init = initiative_dir(Path(), "scribe").as_posix()  # the store's resolver, not a path literal: this reads no file
    inside = f"{init}/tickets/epic-x/tickets/story-a-plan.md"
    outside = (
        f"{init}/marshal-policy.toml",
        f"{init}/tickets.toml",
        f"{init}/tickets/epic-x/tickets/tickets.toml",
        f"{init}/spec-pyforge-scribe/SPEC.md",
        f"{init}/tickets/epic-x/tickets/story-a.md",
    )
    assert any(fnmatch.fnmatch(inside, glob) for glob in surface)
    for path in outside:
        assert not any(fnmatch.fnmatch(path, glob) for glob in surface), path


def test_the_default_epic_surface_of_a_slug_that_names_no_station_is_unchanged():
    assert default_epic_surface("acme")[:3] == (
        "src/shared/packages/acme/**",
        "_bmad-output/projects/acme/planning-artifacts/specs/**",
        "_bmad-output/projects/acme/implementation-artifacts/**",
    )


# --- the upstream register --------------------------------------------------------------------------------------


def test_upstream_reads_the_register_from_marshals_initiative_folder(tmp_path, monkeypatch, capsys):
    root = tmp_path / "repo"
    monkeypatch.setattr(upstream_cli, "repo_root", lambda: root)
    entry = {
        "id": "x",
        "gap": "g",
        "workaround": "w",
        "compensating_fr": "FR-1",
        "upstream_status": "open",
    }
    _plant(initiative_dir(root, "marshal") / "upstream-register.json", json.dumps({"entries": [entry]}))

    exit_code = upstream_cli.run_upstream(argparse.Namespace(format="json"))
    payload = json.loads(capsys.readouterr().out)

    assert exit_code == 0, payload
    assert payload["data"]["path"] == str(initiative_dir(root, "marshal") / "upstream-register.json")
