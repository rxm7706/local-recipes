"""Story 46.5 — the plugin-path install class: `steward provision --plugin labs --skill <name>`.

It installs exactly ONE named skill per invocation, and refuses any name outside the operator's fixed 2026-09-06 consent
list of four (`mcp-builder`, `slides-generator`, `multi-repo-git-ops`, `release-please`). What is refused is refused
before the tree is read, so these tests need no fixture tree. The install itself is the plugin's row in the module set
(Story 165.3), and `test_provision_module.py` covers it.
"""

from __future__ import annotations

import argparse
import json

from pyforge.steward.cli import EXIT_FAILED, main
from pyforge.steward.provision import _LABS_CONSENT_SKILLS, _SUPPORTED_PLUGINS, ProvisionDuty

NOT_CONSENTED_SKILL = "software-research"  # a real labs skill, not on the consent list


def _full_namespace(**overrides):
    base = {
        "module": None,
        "plugin": None,
        "skill": None,
        "prove_class_path": False,
        "env": None,
        "runner": None,
        "list": False,
        "verify": False,
        "list_modules": False,
        "json": False,
    }
    base.update(overrides)
    return argparse.Namespace(**base)


# ── _run_plugin / ProvisionDuty / CLI dispatch ───────────────────────────


def test_run_plugin_missing_skill_flag_is_a_duty_error(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    result = ProvisionDuty().run(_full_namespace(plugin="labs"))

    assert result.ok is False
    assert "--skill" in result.summary
    assert not (tmp_path / "_bmad/custom/config.toml").exists()


def test_run_plugin_unregistered_plugin_is_reported_even_without_skill(tmp_path, monkeypatch):
    """Review finding: --plugin bogus with no --skill must name 'bogus' as
    unsupported, not report the unrelated '--skill is required' message --
    plugin registration is checked before --skill's presence."""
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    result = ProvisionDuty().run(_full_namespace(plugin="bogus"))

    assert result.ok is False
    assert "bogus" in result.summary
    assert "--skill is required" not in result.summary


def test_run_plugin_unregistered_plugin_names_labs_as_supported(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    result = ProvisionDuty().run(_full_namespace(plugin="bogus", skill="mcp-builder"))

    assert result.ok is False
    assert "labs" in result.summary
    assert not (tmp_path / ".claude/skills/mcp-builder").exists()


def test_skill_without_plugin_falls_through_to_bare_provision_help(tmp_path, monkeypatch):
    """AD-7: `--skill` alone (no `--plugin`) is not a recognized top-level
    action -- it falls through to the existing bare-`provision` help
    behavior, never crashing."""
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    result = ProvisionDuty().run(_full_namespace(skill="mcp-builder"))

    assert result.ok is True
    assert "available flags" in result.summary


def test_run_plugin_json_failure_is_valid_json(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    result = ProvisionDuty().run(_full_namespace(plugin="labs", skill=NOT_CONSENTED_SKILL, json=True))

    assert result.ok is False
    payload = json.loads(result.summary)
    assert "error" in payload


def test_cli_provision_plugin_consent_refusal_exits_failed(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--plugin", "labs", "--skill", NOT_CONSENTED_SKILL])

    assert rc == EXIT_FAILED
    err = capsys.readouterr().err
    for name in _LABS_CONSENT_SKILLS:
        assert name in err


def test_labs_is_the_only_registered_plugin():
    assert set(_SUPPORTED_PLUGINS) == {"labs"}


def test_the_labs_consent_list_is_the_operators_four():
    assert _SUPPORTED_PLUGINS["labs"] == (
        "mcp-builder",
        "slides-generator",
        "multi-repo-git-ops",
        "release-please",
    )
