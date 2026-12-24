"""`provision_module` + `provision --module` CLI dispatch — Story 6.1.

Covers the I/O matrix's happy-path (two-script success sequence), unknown-
name, missing-backend-dir, script-failure, and `--json` rows, both at the
primitive level (`provision_module`) and through the duty/CLI
(`ProvisionDuty().run()` / `main(["provision", "--module", ...])`). The real
`uv run merge-config.py`/`merge-help-csv.py` invocations are never
exercised here — `subprocess.run` and `pyforge.steward.provision.repo_root`
are monkeypatched, mirroring `test_provision_env.py`'s own rationale.

The dedicated AC-5 regression guard
(`test_provision_module_never_invokes_cleanup_legacy_or_passes_legacy_dir`)
asserts no call's argv ever contains `cleanup-legacy.py` or `--legacy-dir`
— the collateral-deletion risk the story spec's Design Notes identify
against this repo's real `_bmad/core/config.yaml` (a different, already
governance-owned module's legacy config).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main
from pyforge.steward.provision import ProvisionDuty, provision_module

_MODULE_YAML = """\
code: bmb
name: "BMad Builder"
description: "Standard Skill Compliant Factory for BMad Agents, Workflows and Modules"
module_version: 1.0.0
default_selected: false
module_greeting: >
  Enjoy making your dream creations with the BMad Builder Module!

bmad_builder_output_folder:
  prompt: "Where should your custom output (agent, workflow, module config) be saved?"
  default: "{project-root}/skills"
  result: "{project-root}/{value}"

bmad_builder_reports:
  prompt: "Output for Evals, Test, Quality and Planning Reports?"
  default: "{project-root}/skills/reports"
  result: "{project-root}/{value}"
"""

_MODULE_HELP_CSV = (
    "module,skill,display-name,menu-code,description,action,args,phase,"
    "after,before,required,output-location,outputs\n"
    'BMad Builder,bmad-bmb-setup,Setup Builder Module,SB,"Install or update.",'
    "configure,,anytime,,,false,{project-root}/_bmad,config.yaml\n"
)

_SKILL_RELATIVE_PATH = Path(".pixi/envs/pyforge-guild/share/bmad-builder/skills/bmad-bmb-setup")


def _write_bmb_skill(root: Path) -> Path:
    skill_dir = root / _SKILL_RELATIVE_PATH
    (skill_dir / "assets").mkdir(parents=True)
    (skill_dir / "assets" / "module.yaml").write_text(_MODULE_YAML, encoding="utf-8")
    (skill_dir / "assets" / "module-help.csv").write_text(_MODULE_HELP_CSV, encoding="utf-8")
    (skill_dir / "scripts").mkdir()
    return skill_dir


# ── Story 46.4: the five real bmad-builder skills under `skills_source_dir`
# (`.pixi/envs/pyforge-guild/share/bmad-builder/skills/`) ───────────────────

_SKILLS_SOURCE_RELATIVE_PATH = Path(".pixi/envs/pyforge-guild/share/bmad-builder/skills")

_SIBLING_BUILDER_SKILL_NAMES = (
    "bmad-agent-builder",
    "bmad-workflow-builder",
    "bmad-module-builder",
    "bmad-eval-runner",
)

_ALL_BUILDER_SKILL_NAMES = frozenset({"bmad-bmb-setup", *_SIBLING_BUILDER_SKILL_NAMES})


def _write_bmb_skill_with_siblings(root: Path) -> Path:
    """`_write_bmb_skill` plus the four sibling builder skills and the two
    files (`module.yaml`, `module-help.csv`) confirmed live to sit alongside
    all five skill dirs at `skills_source_dir` -- distinct from
    `bmad-bmb-setup`'s own `assets/module.yaml` the merge scripts read.
    Gives the directory-only discovery filter real files to skip, not just
    directories to find."""
    skill_dir = _write_bmb_skill(root)
    skills_source = root / _SKILLS_SOURCE_RELATIVE_PATH
    (skills_source / "module.yaml").write_text("code: bmad-builder\n", encoding="utf-8")
    (skills_source / "module-help.csv").write_text("module,skill\n", encoding="utf-8")
    for sibling in _SIBLING_BUILDER_SKILL_NAMES:
        sibling_dir = skills_source / sibling
        sibling_dir.mkdir()
        (sibling_dir / "SKILL.md").write_text(f"# {sibling}\n", encoding="utf-8")
    return skill_dir


def _fake_module_scripts_run(cmd, **kwargs):  # noqa: ARG001
    """Stand in for the real `uv run merge-config.py`/`merge-help-csv.py`
    subprocesses. Returns each script's own documented JSON success
    envelope AND performs the same minimal, realistic file write the real
    script performs -- a `bmb:` section landing in `_bmad/config.yaml`, a
    header + one data row landing in `module-help.csv` -- so
    `module_install_states` (Story 6.2's oracle, reused by Story 6.3's
    post-success verification gate) sees a real, consistent filesystem
    state in every happy-path test that uses this fixture, rather than an
    empty one the new gate would (correctly) reject."""
    if any("merge-config.py" in str(part) for part in cmd):
        config_path = Path(cmd[cmd.index("--config-path") + 1])
        config_path.parent.mkdir(parents=True, exist_ok=True)
        config_path.write_text("bmb:\n  bmad_builder_output_folder: skills\n", encoding="utf-8")
        stdout = json.dumps(
            {
                "status": "success",
                "module_code": "bmb",
                "module_keys": ["bmad_builder_output_folder", "bmad_builder_reports"],
                "legacy_configs_found": [],
                "legacy_configs_deleted": [],
            }
        )
    else:
        target_path = Path(cmd[cmd.index("--target") + 1])
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(_MODULE_HELP_CSV, encoding="utf-8")
        stdout = json.dumps(
            {
                "status": "success",
                "module_codes": ["bmb"],
                "rows_added": 9,
                "legacy_csvs_deleted": [],
            }
        )
    return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr="")


def _fake_module_scripts_run_without_writing_config(cmd, **kwargs):  # noqa: ARG001
    """Simulates a backend inconsistency (story spec Design Notes: not
    reachable via the real `bmb` backend today, but a defensive contract
    for FR-21's literal wording): both scripts exit 0 and emit a
    `"status": "success"` envelope, but neither ever writes `<name>` into
    `_bmad/config.yaml` -- exercising `_run_module`'s post-success
    verification gate."""
    if any("merge-config.py" in str(part) for part in cmd):
        stdout = json.dumps(
            {
                "status": "success",
                "module_code": "bmb",
                "module_keys": [],
                "legacy_configs_found": [],
                "legacy_configs_deleted": [],
            }
        )
    else:
        stdout = json.dumps(
            {
                "status": "success",
                "module_codes": ["bmb"],
                "rows_added": 0,
                "legacy_csvs_deleted": [],
            }
        )
    return subprocess.CompletedProcess(cmd, 0, stdout=stdout, stderr="")


def _full_namespace(**overrides):
    base = {"module": None, "env": None, "runner": None, "list": False, "verify": False, "json": False}
    base.update(overrides)
    return argparse.Namespace(**base)


# ── provision_module (primitive) ─────────────────────────────────────────


def test_provision_module_happy_path_invokes_both_scripts_with_no_legacy_dir(tmp_path, monkeypatch):
    skill_dir = _write_bmb_skill(tmp_path)
    calls = []
    answers_seen = []

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        calls.append(cmd)
        if "--answers" in cmd:
            answers_path = cmd[cmd.index("--answers") + 1]
            answers_seen.append(json.loads(Path(answers_path).read_text(encoding="utf-8")))
        return _fake_module_scripts_run(cmd)

    monkeypatch.setattr(subprocess, "run", _fake_run)

    result = provision_module("bmb", cwd=tmp_path)

    assert len(calls) == 2
    merge_config_cmd, merge_help_cmd = calls

    expected_merge_config_prefix = [
        "uv",
        "run",
        str(skill_dir / "scripts" / "merge-config.py"),
        "--config-path",
        str(tmp_path / "_bmad" / "config.yaml"),
        "--user-config-path",
        str(tmp_path / "_bmad" / "config.user.yaml"),
        "--module-yaml",
        str(skill_dir / "assets" / "module.yaml"),
        "--answers",
    ]
    assert merge_config_cmd[:-1] == expected_merge_config_prefix
    assert merge_config_cmd[-1].endswith(".json")

    assert merge_help_cmd == [
        "uv",
        "run",
        str(skill_dir / "scripts" / "merge-help-csv.py"),
        "--target",
        str(tmp_path / "_bmad" / "module-help.csv"),
        "--source",
        str(skill_dir / "assets" / "module-help.csv"),
    ]

    # The answers JSON assembled from module.yaml's own declared defaults.
    assert answers_seen == [
        {
            "module": {
                "bmad_builder_output_folder": "{project-root}/skills",
                "bmad_builder_reports": "{project-root}/skills/reports",
            }
        }
    ]

    # {project-root}-prefixed output dirs are mkdir -p'd.
    assert (tmp_path / "skills").is_dir()
    assert (tmp_path / "skills" / "reports").is_dir()

    assert result["merge_config"]["status"] == "success"
    assert result["merge_help_csv"]["status"] == "success"
    assert result["output_dirs_created"] == ["skills", "skills/reports"]


def test_provision_module_never_invokes_cleanup_legacy_or_passes_legacy_dir(tmp_path, monkeypatch):
    """AC 5 regression guard: no call's argv may ever contain
    `cleanup-legacy.py` or `--legacy-dir` — passing `--legacy-dir` would pull
    this repo's real `_bmad/core/config.yaml` in as fallback defaults, and
    `cleanup-legacy.py --module-code bmb` would `shutil.rmtree` that
    governance-owned directory (story spec Design Notes)."""
    _write_bmb_skill(tmp_path)
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: calls.append(cmd) or _fake_module_scripts_run(cmd))

    provision_module("bmb", cwd=tmp_path)

    assert len(calls) == 2
    for call in calls:
        assert not any("cleanup-legacy.py" in str(part) for part in call), call
        assert "--legacy-dir" not in call, call


def test_provision_module_leaves_pre_existing_bmad_core_config_untouched(tmp_path, monkeypatch):
    """Regression guard for the collateral-deletion risk: `_bmad/core/
    config.yaml` (a different, already-governance-owned module's legacy
    config, genuinely present in this repo) must be left byte-for-byte
    untouched by a `--module bmb` run."""
    _write_bmb_skill(tmp_path)
    core_config = tmp_path / "_bmad" / "core" / "config.yaml"
    core_config.parent.mkdir(parents=True)
    core_config.write_text("output_folder: something\n", encoding="utf-8")
    before = core_config.read_text(encoding="utf-8")

    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    provision_module("bmb", cwd=tmp_path)

    assert core_config.read_text(encoding="utf-8") == before


def test_provision_module_missing_backend_dir_raises_file_not_found_before_any_subprocess(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: calls.append(cmd))  # noqa: ARG005

    with pytest.raises(FileNotFoundError):
        provision_module("bmb", cwd=tmp_path)

    assert calls == []


def test_provision_module_unregistered_name_raises_file_not_found_not_key_error(tmp_path):
    """A direct caller bypassing `_run_module`'s membership check (Story 6.2/
    6.3 code, or any future caller) must see the same documented
    `FileNotFoundError` the missing-backend-dir case raises, never a bare
    `KeyError` from `_SUPPORTED_MODULES[name]`."""
    with pytest.raises(FileNotFoundError):
        provision_module("not-a-registered-module", cwd=tmp_path)


def test_provision_module_malformed_module_yaml_is_a_clean_runtime_error(tmp_path):
    skill_dir = tmp_path / _SKILL_RELATIVE_PATH
    (skill_dir / "assets").mkdir(parents=True)
    (skill_dir / "assets" / "module.yaml").write_text("- just\n- a\n- list\n", encoding="utf-8")
    (skill_dir / "scripts").mkdir()

    with pytest.raises(RuntimeError, match="did not parse to a mapping"):
        provision_module("bmb", cwd=tmp_path)


def test_provision_module_code_mismatch_is_a_clean_runtime_error(tmp_path):
    """Guards against a registered `_SUPPORTED_MODULES` key silently drifting
    from the module's own declared `code:` field."""
    skill_dir = tmp_path / _SKILL_RELATIVE_PATH
    (skill_dir / "assets").mkdir(parents=True)
    (skill_dir / "assets" / "module.yaml").write_text("code: not-bmb\n", encoding="utf-8")
    (skill_dir / "scripts").mkdir()

    with pytest.raises(RuntimeError, match="does not match the registered name"):
        provision_module("bmb", cwd=tmp_path)


def test_provision_module_script_emits_unparseable_stdout_is_a_clean_runtime_error(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr(
        subprocess,
        "run",
        lambda cmd, **kwargs: subprocess.CompletedProcess(cmd, 0, stdout="not json", stderr=""),  # noqa: ARG005
    )

    with pytest.raises(RuntimeError, match="did not emit valid JSON"):
        provision_module("bmb", cwd=tmp_path)


def test_materialize_module_output_dirs_applies_the_value_substitution_branch(tmp_path):
    """`_materialize_module_output_dirs`'s `{value}`-substitution branch (a
    `default` that does NOT already contain `{project-root}`, combined with a
    `result` template that does) is dead for the real `bmb` module.yaml today
    but is a real, reachable code path — covered here directly rather than
    only through `bmb`'s own fixture."""
    from pyforge.steward.provision import _materialize_module_output_dirs

    module_yaml = {
        "code": "example",
        "custom_output": {
            "prompt": "Where?",
            "default": "reports",
            "result": "{project-root}/{value}",
        },
    }

    created = _materialize_module_output_dirs(module_yaml, cwd=tmp_path)

    assert created == ("reports",)
    assert (tmp_path / "reports").is_dir()


def test_provision_module_output_dir_path_occupied_by_a_file_is_a_clean_runtime_error(tmp_path):
    from pyforge.steward.provision import _materialize_module_output_dirs

    (tmp_path / "skills").write_text("not a directory", encoding="utf-8")
    module_yaml = {
        "code": "bmb",
        "bmad_builder_output_folder": {
            "prompt": "Where?",
            "default": "{project-root}/skills",
        },
    }

    with pytest.raises(RuntimeError, match="already exists and is not a directory"):
        _materialize_module_output_dirs(module_yaml, cwd=tmp_path)


def test_provision_module_second_script_failure_propagates_after_the_first_ran(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    calls = []

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        calls.append(cmd)
        if any("merge-help-csv.py" in str(part) for part in cmd):
            raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="No data rows found in source")
        return _fake_module_scripts_run(cmd)

    monkeypatch.setattr(subprocess, "run", _fake_run)

    with pytest.raises(subprocess.CalledProcessError):
        provision_module("bmb", cwd=tmp_path)

    assert len(calls) == 2  # merge-config.py ran to completion before merge-help-csv.py failed


def test_provision_module_can_run_twice_without_error(tmp_path, monkeypatch):
    """I/O matrix: re-running against an already-provisioned module is
    idempotent — the anti-zombie merge lives in the wrapped scripts
    themselves; this only asserts the wrap itself never errors on a second
    call."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    first = provision_module("bmb", cwd=tmp_path)
    second = provision_module("bmb", cwd=tmp_path)

    assert first["merge_config"]["status"] == "success"
    assert second["merge_config"]["status"] == "success"


# ── Story 46.4: bmb's five skills land beside skf ────────────────────────


def test_provision_module_bmb_copies_all_five_builder_skills_fresh(tmp_path, monkeypatch):
    """I/O Matrix 'Fresh bmb provision': all five skill dirs land under
    `.claude/skills/`, the two sibling files at `skills_source_dir` are
    excluded, and `_bmad/config.yaml` still gains `bmb` via the unchanged
    merge-config.py mechanism."""
    _write_bmb_skill_with_siblings(tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    result = provision_module("bmb", cwd=tmp_path)

    skills_dir = tmp_path / ".claude" / "skills"
    for skill_name in _ALL_BUILDER_SKILL_NAMES:
        assert (skills_dir / skill_name).is_dir(), skill_name
    assert not (skills_dir / "module.yaml").exists()
    assert not (skills_dir / "module-help.csv").exists()
    assert set(result["skills_copied"]) == _ALL_BUILDER_SKILL_NAMES
    assert (tmp_path / "_bmad" / "config.yaml").is_file()


def test_provision_module_bmb_reprovision_overwrites_skills_in_place(tmp_path, monkeypatch):
    """I/O Matrix 'Re-provision': the five dirs already exist from a prior,
    bmb-recorded run -- overwritten in place (idempotent), no error, no
    duplication. A stray leftover file inside a landed skill proves the
    second run actually replaces the directory rather than merging into
    whatever the first run left behind."""
    _write_bmb_skill_with_siblings(tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    provision_module("bmb", cwd=tmp_path)
    stray = tmp_path / ".claude" / "skills" / "bmad-agent-builder" / "STALE.md"
    stray.write_text("leftover from a previous version\n", encoding="utf-8")

    second = provision_module("bmb", cwd=tmp_path)

    assert not stray.exists()
    assert (tmp_path / ".claude" / "skills" / "bmad-agent-builder" / "SKILL.md").is_file()
    assert set(second["skills_copied"]) == _ALL_BUILDER_SKILL_NAMES


def test_provision_module_bmb_foreign_collision_refuses_and_writes_nothing(tmp_path, monkeypatch):
    """I/O Matrix 'Foreign collision': `.claude/skills/bmad-agent-builder`
    already exists but is NOT recorded as bmb-installed -- refuses with a
    named collision error before any subprocess call, copies nothing, and
    writes nothing to `_bmad/config.yaml`."""
    _write_bmb_skill_with_siblings(tmp_path)
    foreign = tmp_path / ".claude" / "skills" / "bmad-agent-builder"
    foreign.mkdir(parents=True)
    (foreign / "SKILL.md").write_text("not the real one\n", encoding="utf-8")
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: calls.append(cmd))  # noqa: ARG005

    with pytest.raises(RuntimeError, match="skill-name collision"):
        provision_module("bmb", cwd=tmp_path)

    assert calls == [], "collision refusal must happen before any subprocess call"
    assert not (tmp_path / "_bmad" / "config.yaml").exists()
    assert (foreign / "SKILL.md").read_text(encoding="utf-8") == "not the real one\n"
    assert not (tmp_path / ".claude" / "skills" / "bmad-bmb-setup").exists()


def test_provision_module_bmb_refuses_a_linked_harness_folder_before_any_subprocess(tmp_path, monkeypatch):
    """The review of Story 164.13 (DW-steward-164-13-7): the setup-skill path holds its skills to
    `skill_tree.refuse_write` before it copies, so a `.claude/skills` that is a link refuses, no subprocess runs, and
    nothing is written through the link. Removing that call lets the copy write through the link, and this fails."""
    from pyforge.steward import skill_tree

    _write_bmb_skill_with_siblings(tmp_path)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (tmp_path / ".claude").mkdir(exist_ok=True)
    (tmp_path / ".claude" / "skills").symlink_to(elsewhere, target_is_directory=True)
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: calls.append(cmd))  # noqa: ARG005

    with pytest.raises(skill_tree.SkillWriteRefused, match=r"\.claude/skills is a link; a harness folder is a real"):
        provision_module("bmb", cwd=tmp_path)

    assert calls == []
    assert list(elsewhere.iterdir()) == []
    assert not (tmp_path / "_bmad" / "config.yaml").exists()


def test_remove_tree_unlinks_a_link_and_never_follows_it(tmp_path):
    """The review of Story 164.13 (DW-steward-164-13-7): `_remove_tree` removes a link to a folder as a link, so the
    folder it reaches and its files stay; following the link would remove them, or refuse."""
    from pyforge.steward import provision

    target = tmp_path / "kept"
    target.mkdir()
    (target / "SKILL.md").write_text("# kept\n", encoding="utf-8")
    link = tmp_path / "staging"
    link.symlink_to(target, target_is_directory=True)

    provision._remove_tree(link)

    assert not os.path.lexists(link)
    assert (target / "SKILL.md").read_text(encoding="utf-8") == "# kept\n"


def test_provision_module_bmb_via_cli_reports_skills_copied_count(tmp_path, monkeypatch):
    """The `--json` output surfaces `skills_copied` alongside the unchanged
    `merge_config`/`merge_help_csv` keys, and the text summary names the
    skill count -- both mirror the `CondaInstallBackend` path's own
    `skills_installed` reporting rather than staying silent about the new
    copy step."""
    _write_bmb_skill_with_siblings(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    duty = ProvisionDuty()
    json_result = duty.run(_full_namespace(module="bmb", json=True))
    text_result = duty.run(_full_namespace(module="bmb"))

    assert json_result.ok is True
    payload = json.loads(json_result.summary)
    assert set(payload["skills_copied"]) == _ALL_BUILDER_SKILL_NAMES
    assert text_result.ok is True
    assert "5 skill(s)" in text_result.summary


# ── ProvisionDuty / CLI dispatch ─────────────────────────────────────────


def test_provision_module_unknown_name_never_reaches_subprocess(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: calls.append(cmd))  # noqa: ARG005

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="nope"))

    assert result.ok is False
    assert "nope" in result.summary
    assert "bmb" in result.summary
    assert calls == [], "an unknown module name must never reach a subprocess"


def test_provision_module_unknown_name_via_cli_exits_failed(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--module", "nope"])

    assert rc == EXIT_FAILED


def test_provision_module_unknown_name_with_json_emits_a_parseable_error(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="nope", json=True))

    assert result.ok is False
    payload = json.loads(result.summary)
    assert "nope" in payload["error"]
    assert "bmb" in payload["error"]


def test_provision_module_missing_backend_dir_names_the_path_and_the_pixi_fix(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "bmad-bmb-setup" in result.summary
    assert "pixi install -e pyforge-guild" in result.summary


def test_provision_module_missing_backend_dir_via_cli_is_a_duty_failure_not_a_crash(tmp_path, monkeypatch):
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    rc = main(["provision", "--module", "bmb"])

    assert rc == EXIT_FAILED


def test_provision_module_bmb_via_cli_round_trips(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    rc = main(["provision", "--module", "bmb"])

    assert rc == EXIT_OK


def test_provision_module_bmb_json_emits_parseable_result_keyed_by_step(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb", json=True))

    assert result.ok is True
    payload = json.loads(result.summary)
    assert payload["merge_config"]["status"] == "success"
    assert payload["merge_help_csv"]["status"] == "success"


def test_provision_module_script_failure_surfaces_stderr_verbatim_and_honors_json(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="Error: Could not load module.yaml")

    monkeypatch.setattr(subprocess, "run", _fake_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb", json=True))

    assert result.ok is False
    payload = json.loads(result.summary)
    assert "Could not load module.yaml" in payload["error"]
    assert "nothing was written to _bmad/config.yaml" in payload["error"]


def test_provision_module_script_failure_via_cli_exits_failed(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="boom")

    monkeypatch.setattr(subprocess, "run", _fake_run)

    rc = main(["provision", "--module", "bmb"])

    assert rc == EXIT_FAILED


def test_provision_module_empty_string_is_treated_as_an_unsupported_name(tmp_path, monkeypatch):
    """`--module ""` must be reported as an unsupported name, not silently
    fall through to the bare-`provision` success summary — empty string is
    falsy, so the dispatch check must use `is not None`, not a truthiness
    check on `ns.module` itself."""
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    calls = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kwargs: calls.append(cmd))  # noqa: ARG005

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module=""))

    assert result.ok is False
    assert "bmb" in result.summary  # names the supported set, not the bare-provision help
    assert calls == []


def test_provision_module_takes_precedence_over_verify_and_list():
    """`--module` is the new first precedence check, ahead of `--verify` and
    `--list` (mirrors each new story's flag landing at the top of the
    if-chain)."""
    duty = ProvisionDuty()

    result = duty.run(_full_namespace(module="nope", list=True, verify=True))

    assert result.ok is False
    assert "nope" in result.summary  # --module's own handling ran, not --verify's/--list's


# ── Story 6.3: partial-install failure naming + post-success verification ──


def test_provision_module_mid_chain_failure_names_already_wrote_config_section(tmp_path, monkeypatch):
    """I/O Matrix row 1: `merge-config.py` exits 0 (writes `bmb:` into
    `_bmad/config.yaml`), `merge-help-csv.py` exits 1 -- the `DutyResult`
    must carry both the failing script's stderr AND a note that
    `_bmad/config.yaml` already gained a `bmb` section."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        if any("merge-help-csv.py" in str(part) for part in cmd):
            raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="No data rows found in source")
        return _fake_module_scripts_run(cmd)

    monkeypatch.setattr(subprocess, "run", _fake_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "No data rows found in source" in result.summary
    assert (
        "already wrote a 'bmb' section to _bmad/config.yaml during this run before the failure above" in result.summary
    )
    assert "INCOMPLETE" in result.summary


def test_provision_module_mid_chain_failure_with_json_names_already_wrote_config_section(tmp_path, monkeypatch):
    """Same scenario as above, with `--json`: the note must be parseable
    inside the existing `{"error": ...}` shape, matching every other
    error path's JSON contract."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        if any("merge-help-csv.py" in str(part) for part in cmd):
            raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="No data rows found in source")
        return _fake_module_scripts_run(cmd)

    monkeypatch.setattr(subprocess, "run", _fake_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb", json=True))

    assert result.ok is False
    payload = json.loads(result.summary)
    assert "No data rows found in source" in payload["error"]
    assert (
        "already wrote a 'bmb' section to _bmad/config.yaml during this run before the failure above"
        in payload["error"]
    )


def test_provision_module_first_script_failure_names_nothing_written(tmp_path, monkeypatch):
    """I/O Matrix row 2: `merge-config.py` itself exits 1 before writing
    anything -- the summary must state nothing was written to
    `_bmad/config.yaml`, not the "already wrote" note."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="Error: Could not load module.yaml")

    monkeypatch.setattr(subprocess, "run", _fake_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "Could not load module.yaml" in result.summary
    assert "nothing was written to _bmad/config.yaml" in result.summary
    assert "already wrote" not in result.summary


def test_provision_module_bmb_retry_after_first_script_failure_does_not_self_collide(tmp_path, monkeypatch):
    """Review finding: an earlier draft copied bmb's five skill directories
    BEFORE the merge-config.py/merge-help-csv.py subprocess calls. If those
    calls then failed, the freshly-copied skill dirs were left behind with
    _bmad/config.yaml never gaining the `bmb` key -- so a retry's own
    `already_installed` check still read False and treated the module's own
    leftover directories from the failed attempt as a foreign collision,
    permanently self-locking every retry. The copy now runs only after both
    scripts succeed, so a failed first attempt leaves nothing new behind to
    collide with, and a fixed-and-retried run succeeds cleanly."""
    _write_bmb_skill_with_siblings(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)

    def _failing_run(cmd, **kwargs):
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="transient uv error")

    monkeypatch.setattr(subprocess, "run", _failing_run)
    first = ProvisionDuty().run(_full_namespace(module="bmb"))
    assert first.ok is False
    assert not (tmp_path / ".claude/skills/bmad-bmb-setup").exists(), (
        "the failed first attempt must not have copied anything"
    )

    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)
    second = ProvisionDuty().run(_full_namespace(module="bmb"))

    assert second.ok is True, second.summary
    for skill in _ALL_BUILDER_SKILL_NAMES:
        assert (tmp_path / ".claude/skills" / skill).is_dir(), skill


def test_provision_module_bmb_target_exists_as_file_raises_named_error(tmp_path, monkeypatch):
    """Review finding: a foreign plain file (not a directory) sitting at a
    predicted skill path must fail with a clear, named RuntimeError, not an
    unclear shutil.copytree FileExistsError. Uses an already-installed `bmb`
    (the collision check is skipped once installed, per its own documented
    idempotent-re-provision contract) so the scenario reaches
    `_copy_setup_skill_dirs`'s own guard rather than the earlier collision
    check, which would otherwise catch this exact path first via its
    broader `.exists()` test. Story 164.13: the copy writes the one real
    tree, `.agents/skills/`, so the foreign file sits there; a real file in a
    harness folder is refused before any write, by the tree's own guard."""
    _write_bmb_skill_with_siblings(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)
    bmad_dir = tmp_path / "_bmad"
    bmad_dir.mkdir(parents=True)
    (bmad_dir / "config.yaml").write_text("bmb: {}\n", encoding="utf-8")
    skills_tree = tmp_path / ".agents/skills"
    skills_tree.mkdir(parents=True)
    (skills_tree / "bmad-bmb-setup").write_text("not a directory", encoding="utf-8")

    result = ProvisionDuty().run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "exists and is not a directory" in result.summary


def test_provision_module_output_dir_runtime_error_after_both_scripts_land_names_already_wrote_config(
    tmp_path, monkeypatch
):
    """I/O Matrix row 3: both scripts exit 0 (landing `_bmad/config.yaml`
    and `module-help.csv`), then `_materialize_module_output_dirs` raises
    `RuntimeError` because its target path is occupied by a file -- the
    summary must carry the `RuntimeError` text AND the same "already
    wrote" note, since the config/CSV writes happened before the output-dir
    step runs."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)
    (tmp_path / "skills").write_text("not a directory", encoding="utf-8")

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "already exists and is not a directory" in result.summary
    assert (
        "already wrote a 'bmb' section to _bmad/config.yaml during this run before the failure above" in result.summary
    )
    assert "INCOMPLETE" in result.summary


def test_provision_module_post_success_verification_gate_rejects_when_name_not_actually_installed(
    tmp_path, monkeypatch
):
    """I/O Matrix row 4: both scripts exit 0 and report `"status":
    "success"`, but a simulated backend inconsistency means `bmb` never
    lands in `_bmad/config.yaml` -- `_run_module`'s post-success
    verification gate must refuse to report `ok=True` on the strength of
    the exit code alone."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run_without_writing_config)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "exited 0" in result.summary
    assert "not counted as provisioned" in result.summary


def test_provision_module_post_success_verification_gate_via_cli_exits_failed(tmp_path, monkeypatch):
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run_without_writing_config)

    rc = main(["provision", "--module", "bmb"])

    assert rc == EXIT_FAILED


def test_provision_module_post_success_verification_gate_with_json(tmp_path, monkeypatch):
    """I/O Matrix row 5: `--json` honored on the post-success verification
    gate's failure path too, matching every other error path's shape."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run_without_writing_config)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb", json=True))

    assert result.ok is False
    payload = json.loads(result.summary)
    assert "not counted as provisioned" in payload["error"]


def test_provision_module_full_success_verification_gate_passes_with_realistic_fixture(tmp_path, monkeypatch):
    """I/O Matrix row 5 (full success, unchanged happy path): with the
    updated `_fake_module_scripts_run` actually landing `bmb` in
    `_bmad/config.yaml`, the post-success verification gate must not
    regress the true happy path -- `ok=True` exactly as Story 6.1
    established."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is True
    assert (tmp_path / "_bmad" / "config.yaml").is_file()


def test_provision_module_failure_against_an_already_installed_module_does_not_claim_incomplete(tmp_path, monkeypatch):
    """Review-pass regression: `bmb` was already fully provisioned by an
    earlier, successful run (`_bmad/config.yaml` already has a `bmb:`
    section BEFORE this run starts). This run's own `merge-config.py` call
    fails for a reason that never touches the filesystem (e.g. a transient
    `uv` invocation error). Since `module_install_states` only sees the
    file's PRESENT state, comparing it alone (with no before-snapshot)
    would wrongly conclude this run "already wrote a section ... INCOMPLETE"
    -- the state present is leftover from the PRIOR run, not new. The
    landed-state note must be omitted entirely: nothing about this run's
    own outcome is newly incomplete."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    config_path = tmp_path / "_bmad" / "config.yaml"
    config_path.parent.mkdir(parents=True)
    config_path.write_text("bmb:\n  name: BMad Builder\n", encoding="utf-8")

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="transient uv error")

    monkeypatch.setattr(subprocess, "run", _fake_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "transient uv error" in result.summary
    assert "INCOMPLETE" not in result.summary
    assert "already wrote" not in result.summary
    # the pre-existing install itself is untouched by this failed run
    assert config_path.read_text(encoding="utf-8") == "bmb:\n  name: BMad Builder\n"


def test_provision_module_malformed_config_during_failure_recovery_read_preserves_original_stderr(
    tmp_path, monkeypatch
):
    """Review-pass regression: if `_bmad/config.yaml` is malformed YAML at
    the moment `_run_module`'s except handler tries to check landed state,
    `module_install_states` itself raises `yaml.YAMLError` -- that read
    failure must degrade to "unknown" (no landed-state note), never
    replace the original, more diagnostic subprocess stderr with an
    unrelated YAML-parse error, and never crash past a clean
    `DutyResult(ok=False, ...)`."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    config_path = tmp_path / "_bmad" / "config.yaml"
    config_path.parent.mkdir(parents=True)
    config_path.write_text(": not: valid: yaml: [", encoding="utf-8")

    def _fake_run(cmd, **kwargs):  # noqa: ARG001
        raise subprocess.CalledProcessError(returncode=1, cmd=cmd, stderr="Error: Could not load module.yaml")

    monkeypatch.setattr(subprocess, "run", _fake_run)

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "Could not load module.yaml" in result.summary
    assert "already wrote" not in result.summary
    assert "nothing was written" not in result.summary


def test_provision_module_post_success_gate_survives_an_unreadable_config_yaml(tmp_path, monkeypatch):
    """Review-pass regression: if the post-success verification read
    itself raises (e.g. `OSError`/malformed YAML), `_run_module` must
    still return a clean `DutyResult(ok=False, ...)` -- never let a second
    exception from the verification step itself propagate past this
    story's own boundary as an internal crash."""
    _write_bmb_skill(tmp_path)
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: tmp_path)
    monkeypatch.setattr(subprocess, "run", _fake_module_scripts_run)

    def _raise_os_error(**kwargs):  # noqa: ARG001
        raise OSError("permission denied")

    monkeypatch.setattr(
        "pyforge.steward.provision.module_install_states",
        lambda *, cwd: _raise_os_error(),
    )

    duty = ProvisionDuty()
    result = duty.run(_full_namespace(module="bmb"))

    assert result.ok is False
    assert "not counted as provisioned" in result.summary


def test_toml_string_round_trips_a_non_bmp_scalar():
    import tomllib

    from pyforge.steward.provision import _toml_string

    rendered = "value = " + _toml_string("\U0001f600")
    assert tomllib.loads(rendered)["value"] == "\U0001f600"


def test_module_toml_skills_refuses_a_non_string_and_bad_toml(tmp_path):
    from pyforge.steward.provision import _module_toml_skills

    config = tmp_path / "_bmad" / "custom" / "config.toml"
    config.parent.mkdir(parents=True)
    config.write_text("[modules.tea]\nskills = [1]\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="list of strings"):
        _module_toml_skills("tea", cwd=tmp_path)

    config.write_text("not toml [[[", encoding="utf-8")
    with pytest.raises(RuntimeError, match="not valid TOML"):
        _module_toml_skills("tea", cwd=tmp_path)


def test_an_empty_skill_source_is_refused(tmp_path):
    from pyforge.steward.provision import (
        CondaInstallBackend,
        SetupSkillBackend,
        _provision_conda_install,
        _provision_setup_skill,
    )

    setup = tmp_path / "setup" / "assets"
    setup.mkdir(parents=True)
    (setup / "module.yaml").write_text("code: bmb\n", encoding="utf-8")
    (tmp_path / "skills").mkdir()
    with pytest.raises(RuntimeError, match="no skills discovered"):
        _provision_setup_skill(
            "bmb",
            SetupSkillBackend(skill_dir=Path("setup"), skills_source_dir=Path("skills")),
            cwd=tmp_path,
        )

    share = tmp_path / ".pixi" / "envs" / "pyforge-guild" / "share" / "pkg"
    share.mkdir(parents=True)
    with pytest.raises(RuntimeError, match="no skills discovered"):
        _provision_conda_install(
            "tea",
            CondaInstallBackend(installer="bmad-tea-install", share_package="pkg", skill_source_dirs=("skills",)),
            cwd=tmp_path,
        )


def test_a_failed_install_replace_puts_the_previous_tree_back(tmp_path, monkeypatch):
    from pyforge.steward.provision import _install_tree

    source = tmp_path / "incoming"
    source.mkdir()
    (source / "skill.txt").write_text("new")
    target = tmp_path / "skills"
    target.mkdir()
    (target / "skill.txt").write_text("old")
    real = os.replace

    def fail_the_install(src, dst):
        if str(src).endswith(".provision-new"):
            raise OSError("disk")
        return real(src, dst)

    monkeypatch.setattr("pyforge.steward.provision.os.replace", fail_the_install)
    with pytest.raises(OSError, match="disk"):
        _install_tree(source, target)
    assert (target / "skill.txt").read_text() == "old"
    assert not target.with_name(".skills.provision-old").exists()


# ── Story 165.3 (STEWRD-CAP-196, STEWRD-CAP-191): a module is its row in the module set, installed by the Skills
# CLI the locked bmad-method carries (Story 164.1), for the module set's install ids (Story 172.2, STEWRD-CAP-213),
# into the real tree (Story 164.13) ──────────────────────────────────────────────────────────────────────────────────

_SEVEN = ("claude-code", "cursor", "antigravity", "codex", "github-copilot", "devin", "gemini-cli")
#: The ids the Skills CLI is given: one for each of the three skill folders, never a name of ``_SEVEN`` in its place.
_THREE = ("claude-code", "devin", "universal")
_CLI = ".pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs"
_V7_ROWS = {"labs": ("mcp-builder", "slides-generator"), "tea": ("bmad-tea",), "utility": ("bmad-os-demo",)}


def _git_v7(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", *args],
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def _v7_tree(root: Path, monkeypatch: pytest.MonkeyPatch, *, installed: tuple[str, ...] = (), skills=None) -> Path:
    """A committed v7 tree: a module set with the rows of ``_V7_ROWS`` (or ``skills`` as the labs row), a lock that
    holds ``installed`` at their rows' refs, each a real folder linked from both harness folders, and the CLI file."""
    for key in list(os.environ):
        if key.startswith("GIT_"):
            monkeypatch.delenv(key)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    rows = dict(_V7_ROWS, **({"labs": skills} if skills is not None else {}))
    text = "schema = 1\nharnesses = [" + ", ".join(f'"{h}"' for h in _SEVEN) + "]\n"
    text += "install_ids = [" + ", ".join(f'"{i}"' for i in _THREE) + "]\n"
    for name, names in rows.items():
        quoted = ", ".join(f'"{n}"' for n in names)
        text += (
            f'\n[[source]]\nname = "{name}"\nrepo = "acme/{name}"\npath = "skills"\nref = "v2.0.0"\n'
            f'commit = "{"2" * 40}"\nskills = [{quoted}]\n'
        )
    (root / "docs/governance").mkdir(parents=True)
    (root / "docs/governance/bmad-module-set.toml").write_text(text, encoding="utf-8")
    owner = {skill: name for name, names in rows.items() for skill in names}
    lock = {"version": 2, "skills": {}}
    for skill in installed:
        (root / ".agents/skills" / skill).mkdir(parents=True)
        (root / ".agents/skills" / skill / "SKILL.md").write_text(f"# {skill}\n", encoding="utf-8")
        lock["skills"][skill] = {"source": f"acme/{owner[skill]}", "ref": "v2.0.0", "sourceType": "github"}
        for harness in (".claude/skills", ".devin/skills"):
            (root / harness).mkdir(parents=True, exist_ok=True)
            (root / harness / skill).symlink_to(f"../../.agents/skills/{skill}")
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    (root / ".gitignore").write_text(".pixi/\n", encoding="utf-8")
    (root / _CLI).parent.mkdir(parents=True)
    (root / _CLI).write_text("// the Skills CLI\n", encoding="utf-8")
    _git_v7(root, "init", "-q")
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "a v7 tree")
    monkeypatch.setattr("pyforge.steward.provision.repo_root", lambda: root)
    return root


def _fake_cli(root: Path, calls: list[list[str]], *, write: bool = True):
    def run(argv, *, cwd):
        calls.append(list(argv))
        if write:
            source, ref = argv[3].split("#")
            repo = source.rsplit("/", 1)[0]
            lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))
            for skill in argv[argv.index("-s") + 1 : argv.index("-a")]:
                (root / ".agents/skills" / skill).mkdir(parents=True, exist_ok=True)
                (root / ".agents/skills" / skill / "SKILL.md").write_text(f"# {skill}\n", encoding="utf-8")
                lock["skills"][skill] = {"source": repo, "ref": ref, "sourceType": "github"}
            (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
        return subprocess.CompletedProcess(argv, 0, stdout="[]", stderr="")

    return run


def _tree_bytes(root: Path) -> list[tuple[str, str | bytes]]:
    out = []
    for path in sorted(root.rglob("*")):
        if ".git" in path.relative_to(root).parts:
            continue
        rel = path.relative_to(root).as_posix()
        out.append(
            (rel, "-> " + os.readlink(path) if path.is_symlink() else path.read_bytes() if path.is_file() else "")
        )
    return out


def test_v7_module_row_is_installed_through_the_skills_cli_for_the_install_ids(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "utility-skills"])

    assert rc == EXIT_OK, capsys.readouterr().err
    prefix = root / ".pixi/envs/pyforge-guild"
    assert calls == [
        [str(prefix / "bin/node"), str(root / _CLI), "add", "acme/utility/skills#v2.0.0", "-s", "bmad-os-demo"]
        + ["-a", *_THREE, "-y", "--json"]
    ]
    # STEWRD-REQ-81: no name of a served harness that is not an install id reaches the CLI.
    assert not (set(_SEVEN) - set(_THREE)).intersection(calls[0])
    for harness in (".claude/skills", ".devin/skills"):
        assert os.readlink(root / harness / "bmad-os-demo") == "../../.agents/skills/bmad-os-demo"
    out = capsys.readouterr().out
    assert (
        "row 'utility' provisioned through the Skills CLI (1 skill(s) from acme/utility/skills#v2.0.0 "
        "for 3 install id(s) -> .agents/skills)"
    ) in out


def test_v7_a_provisioned_row_names_the_next_step_and_one_that_ran_nothing_does_not(tmp_path, monkeypatch, capsys):
    """DW-steward-165-3-16: after the CLI installs a row, the estate's setup step is next; a row the lock already holds
    changed nothing, so it names none."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea",))
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, []))
    next_step = "  next: `pixi run -e pyforge-guild bmad-setup` sets the estate's BMAD up from the tracked answers"

    assert main(["provision", "--module", "utility-skills"]) == EXIT_OK
    installed = capsys.readouterr().out
    assert main(["provision", "--module", "tea"]) == EXIT_OK
    already = capsys.readouterr().out

    assert next_step in installed.splitlines()
    assert "is already provisioned" in already and "next:" not in already


def test_v7_a_row_the_lock_already_holds_runs_nothing(tmp_path, monkeypatch, capsys):
    """This repository's case for `--module tea`, `--module utility-skills` and `--plugin labs`: each row is installed,
    so each reports it and runs and writes nothing."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea", "bmad-os-demo", "mcp-builder", "slides-generator"))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    (root / "_bmad/custom").mkdir(parents=True)
    (root / "_bmad/custom/config.toml").write_text(
        '[modules.tea]\ntest_artifacts = "{project-root}/_bmad-output/program-pyforge"\n', encoding="utf-8"
    )
    before = _tree_bytes(root)

    for argv in (["--module", "tea"], ["--module", "utility-skills"], ["--plugin", "labs", "--skill", "mcp-builder"]):
        assert main(["provision", *argv]) == EXIT_OK

    out = capsys.readouterr().out
    assert calls == []
    assert _tree_bytes(root) == before
    for row in ("tea", "utility", "labs"):
        assert f"row {row!r} is already provisioned" in out and "nothing was run" in out


def test_v7_a_module_with_no_row_is_refused_naming_the_module_set(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "bmb"])

    assert rc == EXIT_FAILED
    err = capsys.readouterr().err
    assert "docs/governance/bmad-module-set.toml has no row named 'bmb' (its rows: labs, tea, utility)" in err
    assert calls == []


def test_v7_refuses_an_uncommitted_tree_and_runs_nothing(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    (root / "notes.md").write_text("not committed\n", encoding="utf-8")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert "the tree is not committed (`git status --porcelain` shows ?? notes.md)" in capsys.readouterr().err
    assert calls == []
    assert not (root / ".agents").exists()


def test_v7_refuses_when_the_skills_cli_is_missing(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    (root / _CLI).unlink()
    monkeypatch.delenv("CONDA_PREFIX", raising=False)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert "the Skills CLI the locked bmad-method carries is missing at" in capsys.readouterr().err


def test_v7_a_cli_that_exits_zero_and_locks_nothing_is_not_counted(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls, write=False))

    rc = main(["provision", "--module", "tea", "--json"])

    assert rc == EXIT_FAILED
    error = json.loads(capsys.readouterr().err)["error"]
    assert error == (
        "the Skills CLI exited 0, but skills-lock.json does not hold bmad-tea from acme/tea at v2.0.0 with a folder "
        "-- not counted as provisioned"
    )


def test_v7_a_cli_that_fails_names_its_exit_and_where_it_may_have_written(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)

    def fail(argv, *, cwd):
        raise subprocess.CalledProcessError(1, argv, stderr="network unreachable")

    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", fail)

    rc = main(["provision", "--module", "tea"])

    err = capsys.readouterr().err
    assert rc == EXIT_FAILED
    assert "exited 1: network unreachable" in err
    assert "`git status` shows what it changed" in err
    assert root.is_dir()


def test_v7_plugin_keeps_its_consent_list_and_installs_only_the_named_skill(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    assert main(["provision", "--plugin", "labs", "--skill", "not-consented"]) == EXIT_FAILED
    assert "is not on the 'labs' consent list" in capsys.readouterr().err
    assert main(["provision", "--plugin", "labs", "--skill", "slides-generator"]) == EXIT_OK

    assert [call[3:6] for call in calls] == [["acme/labs/skills#v2.0.0", "-s", "slides-generator"]]
    assert not (root / ".agents/skills/mcp-builder").exists()


def test_v7_plugin_skill_the_row_does_not_name_is_refused(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, skills=("slides-generator",))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--plugin", "labs", "--skill", "mcp-builder"])

    assert rc == EXIT_FAILED
    assert (
        "the row 'labs' of docs/governance/bmad-module-set.toml does not name mcp-builder; its skills: slides-generator"
        in capsys.readouterr().err
    )
    assert calls == []


def test_v7_the_skills_cli_hint_names_the_module_sets_install_ids(tmp_path, monkeypatch):
    """The review of Story 165.3, and Story 172.2: the hint the catalog prints installs for the module set's install
    ids, and names none on a tree with no module set."""
    from pyforge.steward import provision

    (tmp_path / "v7").mkdir()
    root = _v7_tree(tmp_path / "v7", monkeypatch)
    assert provision.skills_cli_command("/some/catalog", cwd=root) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -a {' '.join(_THREE)} -y"
    )
    assert provision.skills_cli_command("/some/catalog", cwd=tmp_path) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -y"
    )
    # A module set that names harnesses and no install id: the hint names no agent, never the harness names.
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert "\nharnesses = [" in text
    module_set.write_text(re.sub(r"(?m)^install_ids = .*\n", "", text), encoding="utf-8")
    assert provision.skills_cli_command("/some/catalog", cwd=root) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -y"
    )


def test_v7_skills_cli_runs_with_telemetry_off_and_fails_loud(tmp_path):
    from pyforge.steward import provision

    ran = provision._run_skills_cli(
        [sys.executable, "-c", "import os; print(os.environ['DO_NOT_TRACK'], os.getcwd())"], cwd=tmp_path
    )
    assert ran.stdout.split() == ["1", str(tmp_path)]
    assert provision._SKILLS_CLI_TIMEOUT_S == 600

    with pytest.raises(subprocess.CalledProcessError) as failed:
        provision._run_skills_cli(
            [sys.executable, "-c", "import sys; print('why', file=sys.stderr); sys.exit(3)"], cwd=tmp_path
        )
    assert failed.value.returncode == 3 and failed.value.stderr.strip() == "why"


def _the_popen_the_cli_runs_with(tmp_path, monkeypatch) -> dict[str, object]:
    from pyforge.steward import provision

    seen: dict[str, object] = {}
    real = subprocess.Popen

    def popen(argv, **kwargs):
        seen.update(kwargs)
        return real(argv, **kwargs)

    monkeypatch.setattr(provision.subprocess, "Popen", popen)

    provision._run_skills_cli([sys.executable, "-c", "pass"], cwd=tmp_path)
    return seen


def test_v7_skills_cli_leads_its_own_process_group(tmp_path, monkeypatch):
    """DW-steward-165-3-6: the CLI runs in a session of its own, so its group can be killed whole."""
    seen = _the_popen_the_cli_runs_with(tmp_path, monkeypatch)

    assert seen["start_new_session"] is (os.name != "nt")


def test_v7_skills_cli_runs_with_no_stdin(tmp_path, monkeypatch):
    """DW-steward-165-3-7: the CLI never waits on a terminal prompt."""
    seen = _the_popen_the_cli_runs_with(tmp_path, monkeypatch)

    assert seen["stdin"] == subprocess.DEVNULL


def _alive(pid: int) -> bool:
    """Whether ``pid`` is a running process: gone, or a zombie nothing has reaped yet, is not."""
    try:
        state = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8").rsplit(")", 1)[1].split()[0]
    except FileNotFoundError, ProcessLookupError:
        return False
    return state != "Z"


@pytest.mark.skipif(not Path("/proc/self/stat").is_file(), reason="reads /proc")
def test_v7_a_skills_cli_stopped_at_its_timeout_takes_the_processes_it_started_with_it(tmp_path, monkeypatch):
    """DW-steward-165-3-6: `subprocess.run` kills only the direct child, so a `git clone` the CLI started outlived it."""
    from pyforge.steward import provision

    started = tmp_path / "grandchild.pid"
    cli = (
        "import subprocess, sys, time\n"
        "child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(120)'])\n"
        f"open({str(started)!r}, 'w').write(str(child.pid))\n"
        "time.sleep(120)\n"
    )
    grandchild = 0
    try:
        # The timeout is the real one, patched short. A Python that starts slower than it (a machine under heavy load)
        # is stopped before it names its child: that attempt proves nothing, so the next one has twice the time.
        timeout = 3
        for _ in range(4):
            started.unlink(missing_ok=True)
            monkeypatch.setattr(provision, "_SKILLS_CLI_TIMEOUT_S", timeout)
            began = time.monotonic()
            with pytest.raises(subprocess.TimeoutExpired):
                provision._run_skills_cli([sys.executable, "-c", cli], cwd=tmp_path)
            stopped_after = time.monotonic() - began
            if started.is_file() and started.read_text(encoding="utf-8"):
                break
            timeout *= 2
        assert started.is_file() and started.read_text(encoding="utf-8"), (
            f"the CLI did not start its child in {timeout} s"
        )
        # A kill of the CLI alone leaves its child holding the output pipes, so the call returns only when the child
        # (asleep for 120 s) does: it must return soon after the timeout instead.
        assert stopped_after < timeout + 30, f"the stopped CLI's call returned after {stopped_after:.0f} s"
        grandchild = int(started.read_text(encoding="utf-8"))
        deadline = time.monotonic() + 10
        while _alive(grandchild) and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not _alive(grandchild), f"process {grandchild}, started by the stopped CLI, is still running"
    finally:
        if grandchild and _alive(grandchild):
            os.kill(grandchild, signal.SIGKILL)


_MAY_HAVE_WRITTEN = (
    "; the Skills CLI may have written under .agents/skills and skills-lock.json: `git status` shows what it changed"
)


def _provision_tea_with_a_cli_that_raises(tmp_path, monkeypatch, capsys, raised) -> tuple[Path, str]:
    root = _v7_tree(tmp_path, monkeypatch)

    def run(argv, *, cwd):
        raise raised

    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", run)

    rc = main(["provision", "--module", "tea", "--json"])

    assert rc == EXIT_FAILED
    return root, json.loads(capsys.readouterr().err)["error"]


def test_v7_a_cli_that_hangs_is_a_refusal_with_the_may_have_written_note(tmp_path, monkeypatch, capsys):
    root, error = _provision_tea_with_a_cli_that_raises(
        tmp_path, monkeypatch, capsys, subprocess.TimeoutExpired(["node"], 600)
    )

    assert error.startswith(f"the Skills CLI ({root / '.pixi/envs/pyforge-guild/bin/node'} "), error
    assert "did not finish within 600 s and was stopped" in error
    assert error.endswith(_MAY_HAVE_WRITTEN)


@pytest.mark.parametrize(
    ("raised", "said"),
    [
        (PermissionError(13, "Permission denied"), "could not be run ([Errno 13] Permission denied)"),
        (OSError(8, "Exec format error"), "could not be run ([Errno 8] Exec format error)"),
    ],
    ids=["not-executable", "cannot-exec"],
)
def test_v7_a_cli_that_could_not_be_run_is_a_refusal_that_does_not_say_it_may_have_written(
    tmp_path, monkeypatch, capsys, raised, said
):
    """DW-steward-165-3-7: a `node` that never started wrote nothing, so the may-have-written note is not true of it."""
    root, error = _provision_tea_with_a_cli_that_raises(tmp_path, monkeypatch, capsys, raised)

    assert error.startswith(f"the Skills CLI ({root / '.pixi/envs/pyforge-guild/bin/node'} "), error
    assert error.endswith(said), error
    assert "may have written" not in error


# Story 164.13's review: each guard of `skill_tree.refuse_write` that provisioning reaches, one test each. Each plants
# the one shape its guard refuses, and the refusal names it, the CLI never runs and nothing is written.
def _guard_agents_link(root):
    real = root / ".agents-real"
    (root / ".agents").rename(real) if (root / ".agents").exists() else real.mkdir()
    (root / ".agents").symlink_to(real, target_is_directory=True)


def _guard_canonical_link(root):
    (root / ".agents").mkdir(exist_ok=True)
    (root / "elsewhere").mkdir()
    (root / ".agents/skills").symlink_to(root / "elsewhere", target_is_directory=True)


def _guard_harness_link(root):
    (root / "elsewhere").mkdir()
    (root / ".claude").mkdir()
    (root / ".claude/skills").symlink_to(root / "elsewhere", target_is_directory=True)


def _guard_target_link(root):
    (root / "elsewhere").mkdir()
    (root / ".agents/skills").mkdir(parents=True)
    (root / ".agents/skills/bmad-tea").symlink_to(root / "elsewhere", target_is_directory=True)


def _guard_harness_real(root):
    (root / ".devin/skills/bmad-tea").mkdir(parents=True)
    (root / ".devin/skills/bmad-tea/SKILL.md").write_text("# a real copy\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("plant", "refusal"),
    [
        (_guard_agents_link, ".agents is a link; a writer never writes through a link"),
        (_guard_canonical_link, ".agents/skills is a link; a writer never writes through a link"),
        (_guard_harness_link, ".claude/skills is a link; a harness folder is a real folder of links"),
        (_guard_target_link, ".agents/skills/bmad-tea is a link (-> "),
        (_guard_harness_real, ".devin/skills/bmad-tea is a real folder; a harness folder holds only links"),
    ],
    ids=["agents-link", "canonical-link", "harness-folder-link", "target-link", "harness-real-folder"],
)
def test_v7_provisioning_reaches_each_refuse_write_guard(tmp_path, monkeypatch, capsys, plant, refusal):
    root = _v7_tree(tmp_path, monkeypatch)
    plant(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert refusal in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


def test_v7_provisioning_reaches_the_one_folder_name_guard(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, skills=("../escape",))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--plugin", "labs", "--skill", "mcp-builder"])  # not in the row: refused before any guard
    assert rc == EXIT_FAILED
    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert "'../escape' is not one folder name" in capsys.readouterr().err
    assert calls == []
    assert not (tmp_path.parent / "escape").exists()


@pytest.mark.parametrize("bad", ["-y", "--all"])
def test_v7_a_skill_name_that_starts_with_a_dash_is_refused_before_any_argv(tmp_path, monkeypatch, capsys, bad):
    """The review of Story 165.3 (D5): a name the CLI would read as an option never reaches its argv."""
    from pyforge.steward import skill_tree

    root = _v7_tree(tmp_path, monkeypatch, skills=(bad,))
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    monkeypatch.setattr("pyforge.steward.provision.skills_cli_argv", lambda *a, **k: pytest.fail("an argv was built"))

    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert f"{bad!r} is not one folder name" in capsys.readouterr().err
    assert calls == []
    with pytest.raises(skill_tree.SkillWriteRefused, match=f"^{re.escape(repr(bad))} is not one folder name$"):
        skill_tree.refuse_write(tmp_path, (bad,), check_locked=())


def test_v7_a_row_name_that_starts_with_a_dash_is_refused_before_any_argv(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    module_set.write_text(module_set.read_text(encoding="utf-8").replace('name = "labs"', 'name = "-x"'), "utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    monkeypatch.setattr("pyforge.steward.provision.skills_cli_argv", lambda *a, **k: pytest.fail("an argv was built"))

    rc = main(["provision", "--module=-x"])

    assert rc == EXIT_FAILED
    assert "provision: '-x' is not one folder name, so it names no row of docs/governance/bmad-module-set.toml" in (
        capsys.readouterr().err
    )
    assert calls == []


def _commit_v7(root: Path) -> None:
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "the planted shape")


def test_v7_a_partial_row_runs_the_cli_for_the_missing_skills_and_links_every_wanted_one(tmp_path, monkeypatch, capsys):
    """The review of Story 165.3 (D3): the Skills CLI runs for the skills the lock does not hold, never for one it
    holds; every skill of the row gets its harness links, an installed one whose link is missing too."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("mcp-builder",))
    (root / ".claude/skills/mcp-builder").unlink()
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "labs", "--json"])

    assert rc == EXIT_OK, capsys.readouterr().err
    steps = json.loads(capsys.readouterr().out)
    assert [call[call.index("-s") + 1 : call.index("-a")] for call in calls] == [["slides-generator"]]
    assert (steps["skills_installed"], steps["skills_already_installed"]) == (["slides-generator"], ["mcp-builder"])
    # The report names what the CLI was given: the install ids, under their own key (Story 172.2).
    assert steps["install_ids"] == list(_THREE) and "harnesses" not in steps
    for harness in (".claude/skills", ".devin/skills"):
        for skill in ("mcp-builder", "slides-generator"):
            assert os.readlink(root / harness / skill) == f"../../.agents/skills/{skill}", (harness, skill)


def test_v7_a_real_folder_in_a_harness_folder_for_an_installed_skill_refuses_before_the_cli(
    tmp_path, monkeypatch, capsys
):
    root = _v7_tree(tmp_path, monkeypatch, installed=("mcp-builder",))
    (root / ".claude/skills/mcp-builder").unlink()
    (root / ".claude/skills/mcp-builder").mkdir()
    (root / ".claude/skills/mcp-builder/SKILL.md").write_text("# a real copy\n", encoding="utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert ".claude/skills/mcp-builder is a real folder; a harness folder holds only links" in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


def _relock(root: Path, skill: str, **fields: str) -> None:
    lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))
    lock["skills"][skill].update(fields)
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    _commit_v7(root)


def _git_not_found(argv):
    raise FileNotFoundError(2, "No such file or directory", "git")


# The review of Story 165.3 (D4): the guard branches of provisioning a row that no test reached, one test each.
@pytest.mark.parametrize(
    ("git", "said"),
    [
        (
            lambda argv: subprocess.CompletedProcess(argv, 128, stdout="", stderr="fatal: not a git repository"),
            "is committed: fatal: not a git repository",
        ),
        (_git_not_found, "is committed ([Errno 2] No such file or directory: 'git')"),
    ],
    ids=["git-status-fails", "git-cannot-run"],
)
def test_v7_a_tree_git_cannot_read_refuses_and_runs_nothing(tmp_path, monkeypatch, capsys, git, said):
    from pyforge.steward import provision

    root = _v7_tree(tmp_path, monkeypatch)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    real_run = subprocess.run
    monkeypatch.setattr(
        provision.subprocess, "run", lambda argv, **kw: git(argv) if argv[0] == "git" else real_run(argv, **kw)
    )

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert f"cannot tell whether the tree at {root} {said}" in capsys.readouterr().err
    assert calls == []


def test_v7_a_real_folder_the_lock_holds_from_another_source_is_refused(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea",))
    _relock(root, "bmad-tea", source="someone/else")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert (
        ".agents/skills/bmad-tea is a real folder and the lock holds it from someone/else; the Skills CLI would replace "
        "it with acme/tea/skills#v2.0.0, so nothing is run"
    ) in capsys.readouterr().err
    assert calls == []


def test_v7_a_skill_the_lock_holds_at_an_older_ref_is_installed_again_at_the_rows_ref(tmp_path, monkeypatch, capsys):
    """The row's ref moved on: the lock's entry from the row's own repo at the older ref is not the row held, and its
    real folder is not foreign, so the CLI runs for it at the row's ref."""
    root = _v7_tree(tmp_path, monkeypatch, installed=("bmad-tea",))
    _relock(root, "bmad-tea", ref="v1.0.0")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_OK, capsys.readouterr().err
    assert [call[3:6] for call in calls] == [["acme/tea/skills#v2.0.0", "-s", "bmad-tea"]]
    assert json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))["skills"]["bmad-tea"]["ref"] == "v2.0.0"


@pytest.mark.parametrize("line", ["install_ids = []\n", ""], ids=["an empty list", "no key"])
def test_v7_a_module_set_that_names_no_install_id_is_refused(tmp_path, monkeypatch, capsys, line):
    """Story 172.2 (STEWRD-REQ-81): with no install ids nothing runs; the seven harness names, which the module set
    still holds, are not passed in their place."""
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert "\nharnesses = [" in text and "\ninstall_ids = [" in text
    module_set.write_text(re.sub(r"(?m)^install_ids = .*\n", line, text), encoding="utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert (
        "provision: docs/governance/bmad-module-set.toml names no install id (`install_ids`)" in capsys.readouterr().err
    )
    assert calls == []


@pytest.mark.parametrize(
    ("line", "said"),
    [
        ('install_ids = ["claude-code", 5]\n', "`install_ids` holds 5, which is no id"),
        ('install_ids = ["claude-code", ""]\n', "`install_ids` holds '', which is no id"),
        ('install_ids = ["--global", "devin", "universal"]\n', "`install_ids` holds '--global', which is no id"),
        ('install_ids = [" "]\n', "`install_ids` holds ' ', which is no id"),
        ("install_ids = ['*']\n", "`install_ids` holds '*', which is no id"),
        ('install_ids = ["claude-code", " --global"]\n', "`install_ids` holds ' --global', which is no id"),
    ],
    ids=["a number", "an empty id", "a leading dash", "a blank id", "a star", "a dash after a space"],
)
def test_v7_an_install_id_that_is_no_id_is_refused_and_no_partial_list_is_passed(
    tmp_path, monkeypatch, capsys, line, said
):
    """Story 172.2's reviews: an entry of ``install_ids`` that is no id (``skill_tree.is_install_id``) was dropped and
    the rest passed on, or passed to the CLI as it stood; it is named now, and nothing runs."""
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    module_set.write_text(re.sub(r"(?m)^install_ids = .*\n", line, text), encoding="utf-8")
    _commit_v7(root)
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert f"docs/governance/bmad-module-set.toml: {said}" in capsys.readouterr().err
    assert calls == []


def test_v7_an_install_id_that_is_no_id_does_not_stop_what_only_reads_the_module_set(tmp_path, monkeypatch, capsys):
    """Story 172.2's second review: the refusal belongs to what installs. A reader that lists or reports names no
    agent, so an entry that is no id leaves it as it was: the record is read, the list prints, the hint for a module
    stands, and the command steward prints names no agent."""
    from pyforge.steward import provision

    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    module_set.write_text(
        re.sub(r"(?m)^install_ids = .*\n", 'install_ids = ["claude-code", 5]\n', text), encoding="utf-8"
    )

    record = provision.read_install_record(cwd=root)
    assert record is not None and record.install_ids == () and record.bad_install_ids == ("5",)
    assert provision.module_provision_hint("tea", cwd=root) == "steward provision --module tea"
    assert provision.skills_cli_command("/some/catalog", cwd=root) == (
        f"pixi run -e pyforge-guild node {_CLI} add /some/catalog -y"
    )
    assert main(["provision", "--list-modules"]) == EXIT_OK, capsys.readouterr().err


def test_v7_a_provisioned_row_with_a_real_harness_folder_refuses_before_any_link(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch, installed=("mcp-builder", "slides-generator"))
    (root / ".claude/skills/mcp-builder").unlink()
    (root / ".claude/skills/slides-generator").unlink()
    (root / ".claude/skills/slides-generator").mkdir()
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "labs"])

    assert rc == EXIT_FAILED
    assert ".claude/skills/slides-generator is a real folder" in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


def test_v7_the_locked_name_refusal_names_each_owner_in_its_own_words(tmp_path):
    """The review of Story 165.3 (D7): the owner lines of the locked-name refusal, pinned. The first row that names a
    skill owns it; a name only the lock holds is named as such; a name neither holds gets no line."""
    from pyforge.steward import skill_tree

    (tmp_path / "docs/governance").mkdir(parents=True)
    (tmp_path / "docs/governance/bmad-module-set.toml").write_text(
        'schema = 1\n\n[[source]]\nname = "first"\nskills = ["dup", "solo"]\n\n[[source]]\nname = "second"\n'
        'skills = ["dup"]\n',
        encoding="utf-8",
    )
    (tmp_path / "skills-lock.json").write_text(
        json.dumps({"version": 2, "skills": {"dup": {}, "lock-only": {}}}), encoding="utf-8"
    )

    assert skill_tree._owners(tmp_path, ("solo", "lock-only", "dup", "nobody")) == [
        "dup is held by skills-lock.json and the row 'first' of docs/governance/bmad-module-set.toml: install it with "
        "`steward provision --module first`, which runs the Skills CLI for that row",
        "lock-only is held by skills-lock.json, and no row of docs/governance/bmad-module-set.toml names it: add its "
        "row, then run `steward provision --module <row>`",
        "solo is held by the row 'first' of docs/governance/bmad-module-set.toml: install it with "
        "`steward provision --module first`, which runs the Skills CLI for that row",
    ]


def test_v7_the_locked_name_refusal_ends_on_its_finding_when_no_owner_line_follows(tmp_path, monkeypatch):
    from pyforge.steward import skill_tree

    finding = "skill-lock-check: [estate] odd: is a name a locked module owns"
    monkeypatch.setattr(skill_tree, "locked_name_findings", lambda repo, names: [finding])

    with pytest.raises(skill_tree.SkillWriteRefused) as refused:
        skill_tree.refuse_write(tmp_path, ("odd",))

    assert str(refused.value) == (
        "a locked module owns the name, so the Skills CLI writes it and steward does not: " + finding
    )


def test_v7_tea_answer_is_held_with_every_other_line_kept(tmp_path):
    """TEA's `test_artifacts` answer follows Story 164.3: provisioning the tea row holds it in `[modules.tea]` by a
    targeted line edit; a key already at the answer writes nothing."""
    from pyforge.steward.provision import _hold_module_key, tea_test_artifacts_answer

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    text = (
        '# the pin layer\n[modules.tea]\nci_platform = "auto"\ntest_artifacts = "{output_folder}/planning-artifacts"\n'
        'risk_threshold = "p1"\n\n# the labs section\n[modules.labs]\nskills = ["mcp-builder"]\n'
    )
    config.write_text(text, encoding="utf-8")

    assert tea_test_artifacts_answer() == "{project-root}/_bmad-output/program-pyforge"
    assert _hold_module_key("tea", "test_artifacts", tea_test_artifacts_answer(), cwd=tmp_path) is True
    assert config.read_text(encoding="utf-8") == text.replace(
        "{output_folder}/planning-artifacts", "{project-root}/_bmad-output/program-pyforge"
    )
    held = config.read_bytes()
    assert _hold_module_key("tea", "test_artifacts", tea_test_artifacts_answer(), cwd=tmp_path) is False
    assert config.read_bytes() == held

    config.write_text('[modules.tea]\nci_platform = "auto"\n\n# next\n[modules.labs]\n', encoding="utf-8")
    _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)
    assert config.read_text(encoding="utf-8") == (
        '[modules.tea]\nci_platform = "auto"\ntest_artifacts = "X"\n\n# next\n[modules.labs]\n'
    )

    config.unlink()
    _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)
    assert config.read_text(encoding="utf-8") == '[modules.tea]\ntest_artifacts = "X"\n'


# The review of Story 165.3 (D2): each shape a hand-kept config can take. Where the line edit can hold the key it does,
# keeping every other byte and the file's line ends; where it cannot, it refuses, writes nothing, and names the file and
# what to write by hand. The edit is read back with `tomllib` either way.
@pytest.mark.parametrize(
    ("text", "held"),
    [
        ('[modules.tea]\nci_platform = "auto"', '[modules.tea]\nci_platform = "auto"\ntest_artifacts = "X"'),
        (
            '[modules.tea] # the tea table\nci_platform = "auto"\n',
            '[modules.tea] # the tea table\nci_platform = "auto"\ntest_artifacts = "X"\n',
        ),
        ('[ modules.tea ]\nci_platform = "auto"\n', '[ modules.tea ]\nci_platform = "auto"\ntest_artifacts = "X"\n'),
        (
            '[modules.tea]\nlist = [\n  "a",\n  "b",\n]\n\n[modules.labs]\nskills = ["x"]\n',
            '[modules.tea]\nlist = [\n  "a",\n  "b",\n]\ntest_artifacts = "X"\n\n[modules.labs]\nskills = ["x"]\n',
        ),
        ('[modules.tea]\n"test_artifacts" = "old"\nci = 1\n', '[modules.tea]\ntest_artifacts = "X"\nci = 1\n'),
        ('[modules."tea"]\nci = 1\n', '[modules."tea"]\nci = 1\ntest_artifacts = "X"\n'),
        (
            '[modules.tea]\r\nci_platform = "auto"\r\n\r\n[modules.labs]\r\nskills = ["x"]\r\n',
            '[modules.tea]\r\nci_platform = "auto"\r\ntest_artifacts = "X"\r\n\r\n[modules.labs]\r\nskills = ["x"]\r\n',
        ),
        ('[modules.tea]\r\ntest_artifacts = "old"\r\n', '[modules.tea]\r\ntest_artifacts = "X"\r\n'),
        (
            '[modules.bmm]\r\nlevel = "x"\r\n',
            '[modules.bmm]\r\nlevel = "x"\r\n\r\n[modules.tea]\r\ntest_artifacts = "X"\r\n',
        ),
    ],
    ids=[
        "no-final-newline",
        "header-trailing-comment",
        "header-spaces",
        "multi-line-array-last",
        "quoted-key",
        "quoted-header",
        "crlf",
        "crlf-replace",
        "crlf-no-table",
    ],
)
def test_v7_tea_answer_holds_on_each_shape_the_line_edit_can_keep(tmp_path, text, held):
    import tomllib

    from pyforge.steward.provision import _hold_module_key

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    config.write_bytes(text.encode("utf-8"))

    assert _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path) is True

    assert config.read_bytes().decode("utf-8") == held
    assert tomllib.loads(held)["modules"]["tea"]["test_artifacts"] == "X"


@pytest.mark.parametrize(
    "text",
    ['[modules]\ntea = "x"\n', "modules = 3\n"],
    ids=["tea-is-a-string", "modules-is-a-number"],
)
def test_v7_tea_answer_refuses_where_modules_tea_is_not_a_table(tmp_path, text):
    """DW-steward-165-3-13: a `[modules.tea]` that is no table is refused and named, and the file is left as it is."""
    from pyforge.steward.provision import _hold_module_key

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    config.write_bytes(text.encode("utf-8"))

    with pytest.raises(RuntimeError) as refused:
        _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)

    assert config.read_bytes() == text.encode("utf-8")
    assert str(refused.value).startswith("_bmad/custom/config.toml was left as it is: modules.tea is not a table; ")


def test_v7_provisioning_a_row_with_no_module_set_names_the_missing_file(tmp_path):
    """DW-steward-165-3-13: with neither a module set nor a lock there is no record, and the refusal says so."""
    from pyforge.steward.provision import provision_row

    with pytest.raises(FileNotFoundError, match="docs/governance/bmad-module-set.toml is missing, so no row can be"):
        provision_row("tea", cwd=tmp_path)


@pytest.mark.parametrize(
    "text",
    [
        '[modules]\ntea = { ci_platform = "auto" }\n',
        'modules = { tea = { ci_platform = "auto" } }\n',
        '[modules]\ntea.ci_platform = "auto"\n',
        'modules.tea.ci_platform = "auto"\n',
        '[modules.tea]\ntest_artifacts = """\nold\n"""\nci = 1\n',
        'note = """\n[modules.tea]\n"""\n\n[modules.tea]\nci = 1\n',
    ],
    ids=["inline-table", "inline-table-at-root", "dotted-key", "dotted-key-at-root", "multi-line-value", "in-a-string"],
)
def test_v7_tea_answer_refuses_where_the_line_edit_cannot_keep_the_file(tmp_path, text):
    from pyforge.steward.provision import _hold_module_key

    config = tmp_path / "_bmad/custom/config.toml"
    config.parent.mkdir(parents=True)
    config.write_bytes(text.encode("utf-8"))

    with pytest.raises(RuntimeError) as refused:
        _hold_module_key("tea", "test_artifacts", "X", cwd=tmp_path)

    assert config.read_bytes() == text.encode("utf-8")
    assert str(refused.value).startswith("_bmad/custom/config.toml was left as it is: "), refused.value
    assert str(refused.value).endswith(
        '; write test_artifacts = "X" under [modules.tea] in _bmad/custom/config.toml by hand, then run the command '
        "again"
    )


def test_v7_a_tea_config_the_line_edit_cannot_keep_refuses_before_the_cli_runs(tmp_path, monkeypatch, capsys):
    root = _v7_tree(tmp_path, monkeypatch)
    (root / "_bmad/custom").mkdir(parents=True)
    (root / "_bmad/custom/config.toml").write_text('[modules]\ntea = { ci_platform = "auto" }\n', encoding="utf-8")
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "an inline tea table")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert "_bmad/custom/config.toml was left as it is: " in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


@pytest.mark.parametrize(
    ("old", "new", "said"),
    [('repo = "acme/tea"', 'repo = "-acme/tea"', "the source '-acme/tea/skills#v2.0.0'")],
    ids=["repository"],
)
def test_v7_a_repository_that_starts_with_a_dash_refuses_before_the_cli_runs(
    tmp_path, monkeypatch, capsys, old, new, said
):
    """DW-steward-165-3-9: the Skills CLI reads a token that starts with a dash as an option, not as what the row names."""
    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    text = module_set.read_text(encoding="utf-8")
    assert old in text
    module_set.write_text(text.replace(old, new), encoding="utf-8")
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "a dashed token in the module set")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    error = capsys.readouterr().err
    assert said in error and "starts with a dash" in error and "docs/governance/bmad-module-set.toml:" in error
    assert calls == []
    assert _tree_bytes(root) == before


@pytest.mark.parametrize("key", ["source", "harnesses", "install_ids"])
def test_v7_a_module_set_key_that_is_not_an_array_is_named_not_a_type_error(tmp_path, monkeypatch, capsys, key):
    """DW-steward-165-3-11: `source = 5` raised `TypeError` ("'int' object is not iterable") out of the record reader."""
    from pyforge.steward import provision

    root = _v7_tree(tmp_path, monkeypatch)
    module_set = root / "docs/governance/bmad-module-set.toml"
    module_set.write_text(f"{key} = 5\n", encoding="utf-8")
    message = f"docs/governance/bmad-module-set.toml: `{key}` is not an array (it is an integer)"

    with pytest.raises(RuntimeError) as refused:
        provision.read_install_record(cwd=root)
    assert str(refused.value) == message
    assert provision.module_provision_hint("tea", cwd=root) is None
    assert main(["provision", "--module", "tea"]) == EXIT_FAILED
    assert message in capsys.readouterr().err


def _plant_unreadable_tea_config(root: Path, kind: str) -> None:
    config = root / "_bmad/custom/config.toml"
    if kind == "not-utf8":
        config.parent.mkdir(parents=True)
        config.write_bytes(b'[modules.tea]\nci_platform = "caf\xe9"\n')
    else:  # a folder where the file belongs: it has to hold a file for git to commit it
        (config / "keep").mkdir(parents=True)
        (config / "keep/note.txt").write_text("not the config\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("kind", "said"),
    [
        ("not-utf8", "_bmad/custom/config.toml is not valid UTF-8"),
        ("a-folder", "_bmad/custom/config.toml is not a file"),
    ],
    ids=["not-utf8", "a-folder"],
)
def test_v7_a_tea_config_that_cannot_be_read_is_named_and_refuses_before_the_cli_runs(
    tmp_path, monkeypatch, capsys, kind, said
):
    """DW-steward-165-3-8: the pre-check passed a config that is a folder and named no file for one that is not UTF-8."""
    root = _v7_tree(tmp_path, monkeypatch)
    _plant_unreadable_tea_config(root, kind)
    _git_v7(root, "add", "-A")
    _git_v7(root, "commit", "-q", "-m", "an unreadable tea config")
    calls: list[list[str]] = []
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, calls))
    before = _tree_bytes(root)

    rc = main(["provision", "--module", "tea"])

    assert rc == EXIT_FAILED
    assert said in capsys.readouterr().err
    assert calls == []
    assert _tree_bytes(root) == before


# Story 165.3: a test fails when a hint or a remedy steward prints on a v7 tree names a 6.x command: the 6.x
# installer's custom-source and custom-content flags, its manifest, the Tier-3 sprint-status feed and the `cp` of the
# ledger, a 6.x module's conda `*-install` entry point, BMB's merge script, or an `npx` form of the installer or the
# Skills CLI (the route is the copy the locked bmad-method carries), or the 6.x installer's update action (the review of
# Story 165.3, D10).
_SIX_X_COMMAND = re.compile(
    r"--custom-(?:source|content)|_config/manifest|sprint-status|\bcp\b[^`]*ledger|\bbmad-[a-z-]+-install\b"
    r"|merge-config\.py|\bnpx (?:bmad-method|skills)\b|\bbmad-method install\b[^`\n]*--action\b"
)


def test_the_6x_command_pattern_fires_on_each_6x_form():
    planted = (
        "bmad-method install --custom-source /some/catalog",
        "cp planning-artifacts/sprint-status-ledger.yaml implementation-artifacts/sprint-status.yaml",
        "bmad-tea-install .claude/skills",
        "read _bmad/_config/manifest.yaml",
        "npx skills add bmad-labs/skills",
        "uv run merge-config.py --module-yaml x",
        "bmad-method install --action update -y --directory /repo",
        "run `bmad-method install --directory /repo --action update`",
    )
    for text in planted:
        assert _SIX_X_COMMAND.search(text), text
    assert not _SIX_X_COMMAND.search("pixi run -e pyforge-guild node .pixi/envs/x/cli.mjs add /some/catalog -y")


def test_no_hint_or_remedy_steward_prints_on_a_v7_tree_names_a_6x_command(tmp_path, monkeypatch):
    import types

    from pyforge.steward import catalog, provision, session, skill_tree

    (tmp_path / "repo").mkdir()
    root = _v7_tree(tmp_path / "repo", monkeypatch)
    monkeypatch.setattr("pyforge.steward.provision._run_skills_cli", _fake_cli(root, [], write=False))
    texts: list[str] = [provision.skills_cli_command("/some/catalog", cwd=root)]
    for argv in (["--module", "bmb"], ["--module", "tea"], ["--plugin", "labs", "--skill", "nope"]):
        result = ProvisionDuty().run(
            _full_namespace(**{"module": None, "plugin": None, "skill": None, **_argv_namespace(argv)})
        )
        texts.append(result.summary)
    (root / _CLI).unlink()
    monkeypatch.delenv("CONDA_PREFIX", raising=False)
    texts.append(ProvisionDuty().run(_full_namespace(module="tea", plugin=None, skill=None)).summary)
    texts.extend(skill_tree._owners(root, ("mcp-builder", "unlocked")))
    monkeypatch.setattr(
        "pyforge.steward.upgrade._run_bmad_drift_task",
        lambda repo, runner=None: types.SimpleNamespace(ok=False, detail="d"),
    )
    texts.append(str(session._bmad_method_finding(root).remedy))
    texts.append(str(session._ticket_store_finding(root=root, project="pyforge-steward").remedy))
    texts.append(str(session._ticket_store_finding(root=root, project="not-a-station").remedy))
    catalog_dir = tmp_path / "catalog"
    texts.append(catalog._installer_note(catalog_dir, root))
    (catalog_dir / catalog.SNAPSHOT_RELATIVE / catalog.CLAUDE_MANIFEST_RELATIVE).parent.mkdir(parents=True)
    (catalog_dir / catalog.SNAPSHOT_RELATIVE / catalog.CLAUDE_MANIFEST_RELATIVE).write_text("{}", encoding="utf-8")
    texts.append(catalog._installer_note(catalog_dir, root))
    texts.append(catalog._snapshot_readme(root))
    from pyforge.steward import cli

    texts.append(cli._HELP["session"])  # the review of Story 165.3 (D9): what the session check reads, in its help
    # The review of Story 165.3 (D10): `steward catalog list` prints each wielded module's install hint; on a v7 tree
    # a hint is a command that works there (a row of the module set) or there is none.
    hints = [row.install_hint for row in catalog.WieldedSuiteSource().listings(types.SimpleNamespace(repo_root=root))]
    texts.extend(hint for hint in hints if hint)
    rows = {"labs", "tea", "utility"}
    assert {m for hint in hints if hint for m in re.findall(r"steward provision --module (\S+)", hint)} <= rows, hints

    named = {text: _SIX_X_COMMAND.findall(text) for text in texts if _SIX_X_COMMAND.search(text)}
    assert named == {}
    assert all(texts), texts


def _argv_namespace(argv: list[str]) -> dict[str, object]:
    pairs = dict(zip(argv[::2], argv[1::2], strict=True))
    return {key.lstrip("-"): value for key, value in pairs.items()}
