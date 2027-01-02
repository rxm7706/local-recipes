"""Story 241.1: the summary step passes skipped suite jobs and fails failed or cancelled ones.

Story 245.1: ``main()`` skips when ``summary_checks`` is off on the gate reader,
and still judges when ``pyforge.steward.gate_flags`` is off (the 241.1 fallback).
"""

from __future__ import annotations

import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core.gate_flags import apply_gate, reset_skips

from pyforge.steward.summary_checks import enabled, judge, main, results_from_environ

_STORY_FLAG = "pyforge.steward.gate_flags"
_GATE_KEY = "pyforge.steward.gate.summary_checks"
_OTHER_KEY = "pyforge.guild.gate.lint_types"
_REGISTRY = """\
[[gate]]
name = "summary_checks"
key = "pyforge.steward.gate.summary_checks"
protected = false

[[gate]]
name = "lint-types"
key = "pyforge.guild.gate.lint_types"
protected = true
"""


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=_git_env()).stdout


def _entry(variant: str) -> dict[str, object]:
    return {"state": "ENABLED", "variants": {"on": True, "off": False}, "defaultVariant": variant}


def _switch_repo(tmp_path: Path, *, story: str, gate: str, other: str = "on") -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    registry = repo / "scripts" / "gate_flags.toml"
    registry.parent.mkdir(parents=True)
    registry.write_text(_REGISTRY, encoding="utf-8")
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    _STORY_FLAG: _entry(story),
                    _GATE_KEY: _entry(gate),
                    _OTHER_KEY: _entry(other),
                }
            }
        ),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed flags")
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    _git(repo, "checkout", "-q", "-b", "work")
    return repo


@pytest.mark.parametrize(
    "results",
    [
        {"cfe-meta": "skipped"},
        {"build": "skipped", "deploy": "skipped"},
        {"pip-install": "success"},
        {"changes": "success", "cfe-meta": "skipped"},
        {"test": "success", "checks": "skipped"},
    ],
)
def test_untouched_or_successful_suite_jobs_pass(results: dict[str, str]) -> None:
    verdict = judge(results)
    assert verdict.ok is True
    assert verdict.exit_code == 0


@pytest.mark.parametrize("result", ["failure", "cancelled"])
def test_a_failed_or_cancelled_suite_job_fails_the_summary(result: str) -> None:
    verdict = judge({"cfe-meta": result, "changes": "success"})
    assert verdict.ok is False
    assert verdict.exit_code == 1
    assert result in verdict.reason


def test_judge_reads_the_flag_when_flag_on_is_omitted(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.summary_checks.enabled", lambda: False)
    verdict = judge({"cfe-meta": "failure"})
    assert verdict.ok is True
    assert "flag off" in verdict.reason


def test_enabled_reads_the_flag_tree(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: dict[str, object] = {}

    def fake_gate_on(
        name: str, key: str, *, flags_path: object = None, default: bool = True, repo: object = None
    ) -> bool:
        seen["name"] = name
        seen["key"] = key
        seen["default"] = default
        seen["flags_path"] = flags_path
        return False

    monkeypatch.setattr("pyforge.core.gate_flags.gate_on", fake_gate_on)
    assert enabled() is False
    assert seen == {
        "name": "summary_checks",
        "key": "pyforge.steward.gate.summary_checks",
        "default": True,
        "flags_path": None,
    }
    assert enabled(flags_path="flags.json") is False
    assert seen["flags_path"] == "flags.json"


def test_results_from_environ_keeps_summary_result_keys() -> None:
    found = results_from_environ(
        {"SUMMARY_RESULT_CHANGES": "success", "SUMMARY_RESULT_BUILD": "skipped", "PATH": "/bin"}
    )
    assert found == {"changes": "success", "build": "skipped"}


def test_main_exits_zero_when_suite_jobs_succeed_or_skip(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        "pyforge.steward.summary_checks.results_from_environ",
        lambda: {"changes": "success", "build": "skipped"},
    )
    assert main() == 0
    assert "succeeded or skipped" in capsys.readouterr().out


def test_main_exits_one_when_a_suite_job_fails(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        "pyforge.steward.summary_checks.results_from_environ",
        lambda: {"changes": "success", "build": "failure"},
    )
    assert main() == 1
    err = capsys.readouterr().err
    assert "failure" in err


def test_main_skips_when_summary_checks_is_off_on_the_gate_reader(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    reset_skips()
    repo = _switch_repo(tmp_path, story="on", gate="off", other="off")
    monkeypatch.chdir(repo)
    apply_gate("lint-types")
    monkeypatch.setattr(
        "pyforge.steward.summary_checks.results_from_environ",
        lambda: {"changes": "failure"},
    )
    try:
        assert main() == 0
        out = capsys.readouterr().out
        assert "skipped summary_checks: switch off" in out
        assert "skipped lint-types: switch off" in out
    finally:
        reset_skips()


def test_main_still_judges_when_gate_flags_is_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    reset_skips()
    repo = _switch_repo(tmp_path, story="off", gate="off")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(
        "pyforge.steward.summary_checks.results_from_environ",
        lambda: {"changes": "success", "build": "failure"},
    )
    try:
        assert main() == 1
        err = capsys.readouterr().err
        assert "failure" in err
        assert "skipped summary_checks" not in err
    finally:
        reset_skips()


def test_module_main_raises_system_exit(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv("SUMMARY_RESULT_CHANGES", "success")
    monkeypatch.setenv("SUMMARY_RESULT_BUILD", "skipped")
    sys.modules.pop("pyforge.steward.summary_checks", None)
    with pytest.raises(SystemExit) as raised:
        runpy.run_module("pyforge.steward.summary_checks", run_name="__main__")
    assert raised.value.code == 0
    assert "succeeded or skipped" in capsys.readouterr().out
