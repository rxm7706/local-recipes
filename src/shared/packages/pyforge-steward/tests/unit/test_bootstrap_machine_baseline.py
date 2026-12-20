"""Story 168.2 (STEWRD-CAP-203): ``steward setup`` installs the machine baseline.

Behind the flag ``pyforge.steward.machine_baseline`` the setup sequence gains the baseline: the git hooks (its own
``hooks`` step, as before) and Claude Code's documented attribution setting, switched off in the user's settings. Folder
trust is reported with the operator's step and never written (ruling 2026-12-19 (eu)); ``--dry-run`` writes nothing.
Every test runs a fixture checkout against a fixture home folder given through ``HOME``; the pixi and git steps are
replaced, so no test installs an environment.
"""

from __future__ import annotations

import json
import subprocess
from collections.abc import Callable
from pathlib import Path

import pytest
from machine_baseline_testkit import _checkout, _claude_attribution, _dirty_home, _json, _rows, _snapshot

from pyforge.steward import bootstrap
from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main

_TODAY = ["clone", "pixi-install", "hooks", "mcp-config"]


def _setup_checkout(parent: Path) -> Path:
    root = _checkout(parent, hooks=())
    (root / "pixi.toml").write_text("[workspace]\nname = 'fixture'\n", encoding="utf-8")
    (root / ".pre-commit-config.yaml").write_text("repos: []\n", encoding="utf-8")
    return root


@pytest.fixture
def fake_steps(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """Replace what setup runs: the environment install and the hook install. Returns the names of what ran."""
    ran: list[str] = []

    def install_hooks(*, root: Path, env: str) -> None:
        ran.append(f"pre-commit install ({env})")
        for kind in ("pre-commit", "commit-msg", "pre-push"):
            (root / ".git" / "hooks" / kind).write_text("#!/bin/sh\n", encoding="utf-8")

    monkeypatch.setattr(bootstrap, "materialize_environment", lambda env, cwd: ran.append(f"pixi install ({env})"))
    monkeypatch.setattr(bootstrap, "_run_pre_commit_install", install_hooks)
    return ran


def _setup(root: Path, capsys: pytest.CaptureFixture[str], *flags: str) -> tuple[int, dict[str, object]]:
    code = main(["setup", "--dest", str(root), "--json", *flags])
    captured = capsys.readouterr()
    return code, json.loads(captured.out or captured.err)


def _steps(payload: dict[str, object]) -> dict[str, dict[str, object]]:
    return {step["name"]: step for step in payload["steps"]}  # type: ignore[index, union-attr]


def test_with_the_flag_off_setup_does_what_it_did_and_leaves_the_home_alone(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    fake_steps: list[str],
) -> None:
    baseline_flag(False)
    root, home = _setup_checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    monkeypatch.setenv("HOME", str(home))
    before = _snapshot(home)

    code, payload = _setup(root, capsys)

    assert code == EXIT_OK
    assert list(_steps(payload)) == _TODAY
    assert _snapshot(home) == before
    assert fake_steps == ["pixi install (pyforge-guild)", "pre-commit install (pyforge-guild)"]


def test_with_the_flag_on_setup_installs_the_hooks_and_switches_attribution_off_and_reports_folder_trust(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    fake_steps: list[str],
) -> None:
    baseline_flag(True)
    root, home = _setup_checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    _json(
        home / ".cursor" / "cli-config.json",
        {"attribution": {"attributeCommitsToAgent": False, "attributePRsToAgent": False}},
    )
    monkeypatch.setenv("HOME", str(home))
    trust_before = (home / ".claude.json").read_bytes()
    assert _rows(root, home)["machine-guards"].items, "the fixture machine lacks guards before setup"

    code, payload = _setup(root, capsys)

    steps = _steps(payload)
    assert code == EXIT_OK and payload["ok"] is True
    assert list(steps) == [*_TODAY, "baseline-claude-code", "baseline-guards"]
    assert all((root / ".git" / "hooks" / kind).is_file() for kind in ("pre-commit", "commit-msg", "pre-push"))
    assert "switched attribution off in ~/.claude/settings.json" in str(steps["baseline-claude-code"]["detail"])
    assert _claude_attribution(home) == {"commit": "", "pr": "", "sessionUrl": False}
    guards = str(steps["baseline-guards"]["detail"])
    assert "folder trust (Claude Code)" in guards and "operator step: start Claude Code here" in guards
    assert "attribution" not in guards
    assert (home / ".claude.json").read_bytes() == trust_before, "the harness's trust state is never written"
    after = _rows(root, home)["machine-guards"].items
    assert [item.split(" (")[0] for item in after] == ["folder trust", "folder trust"], "no guard missing but trust"


def test_setup_with_the_flag_on_names_each_write_in_its_text_report(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    fake_steps: list[str],
) -> None:
    baseline_flag(True)
    root, home = _setup_checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    monkeypatch.setenv("HOME", str(home))

    code = main(["setup", "--dest", str(root)])
    out = capsys.readouterr().out

    assert code == EXIT_OK
    assert "  ok   baseline-claude-code: Claude Code: switched attribution off in ~/.claude/settings.json" in out
    assert "  ok   baseline-guards: " in out and "operator step: " in out
    assert str(tmp_path) not in out.split("baseline-claude-code")[1], "a home path is shown as ~"
    assert out.rstrip().endswith("steward setup: PASS")


def test_a_baseline_write_that_fails_fails_setup_and_names_the_operator_step(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    fake_steps: list[str],
) -> None:
    baseline_flag(True)
    root, home = _setup_checkout(tmp_path), tmp_path / "home"
    (home / ".claude").mkdir(parents=True)
    (home / ".claude" / "settings.json").write_text("{ not json", encoding="utf-8")
    monkeypatch.setenv("HOME", str(home))

    code, payload = _setup(root, capsys)

    step = _steps(payload)["baseline-claude-code"]
    assert code == EXIT_FAILED and step["ok"] is False
    assert str(step["remedy"]).startswith("operator step: set attribution.commit")
    assert (home / ".claude" / "settings.json").read_text(encoding="utf-8") == "{ not json"


@pytest.mark.parametrize("flag_on", [True, False])
def test_a_dry_run_runs_no_step_writes_nothing_and_says_what_it_would_do(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    fake_steps: list[str],
    flag_on: bool,
) -> None:
    baseline_flag(flag_on)
    root, home = _setup_checkout(tmp_path), tmp_path / "home"
    _dirty_home(home, root)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(bootstrap, "_run_git_clone", lambda *_a, **_k: pytest.fail("cloned"))
    real_run = subprocess.run

    def only_git_reads(argv: list[str], *args: object, **kwargs: object) -> subprocess.CompletedProcess[str]:
        assert argv[0] == "git" and "rev-parse" in argv, f"a dry run ran {argv}"
        return real_run(argv, *args, **kwargs)  # type: ignore[call-overload, no-any-return]

    monkeypatch.setattr(subprocess, "run", only_git_reads)
    before_home, before_checkout = _snapshot(home), _snapshot(root)

    code = main(["setup", "--dest", str(root), "--dry-run", "--json"])
    payload = json.loads(capsys.readouterr().out)

    assert code == EXIT_OK
    assert _snapshot(home) == before_home and _snapshot(root) == before_checkout
    assert fake_steps == [], "no environment or hook install ran"
    steps = _steps(payload)
    assert str(steps["dry-run"]["detail"]).startswith("nothing below is run or written")
    assert "would run pixi install -e pyforge-guild" in str(steps["pixi-install"]["detail"])
    assert "would run pre-commit install" in str(steps["hooks"]["detail"])
    assert ("baseline-claude-code" in steps) is flag_on
    if flag_on:
        assert (
            steps["baseline-claude-code"]["detail"]
            == "Claude Code: would switch attribution off in ~/.claude/settings.json"
        )
        assert "attribution (Claude Code)" not in str(steps["baseline-guards"]["detail"])
        # The git hooks are the ``hooks`` step's: the dry run says it would install them, so it must not also list
        # them as a guard setup does not install (the 2026-12-20 review reproduced both lines).
        assert "git hooks" not in str(steps["baseline-guards"]["detail"])


def test_a_dry_run_lists_the_git_hooks_guard_when_there_is_no_hook_config_to_install_them_from(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    baseline_flag: Callable[[bool], None],
    fake_steps: list[str],
) -> None:
    baseline_flag(True)
    root, home = _setup_checkout(tmp_path), tmp_path / "home"
    (root / ".pre-commit-config.yaml").unlink()
    _dirty_home(home, root)
    monkeypatch.setenv("HOME", str(home))

    code = main(["setup", "--dest", str(root), "--dry-run", "--json"])
    steps = _steps(json.loads(capsys.readouterr().out))

    assert code == EXIT_OK and fake_steps == []
    assert "would skip" in str(steps["hooks"]["detail"])
    assert "git hooks: " in str(steps["baseline-guards"]["detail"])


def test_a_dry_run_of_a_clone_that_does_not_exist_says_it_would_clone_it(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], baseline_flag: Callable[[bool], None]
) -> None:
    baseline_flag(True)
    dest = tmp_path / "fresh"

    code = main(["setup", "--dest", str(dest), "--url", "https://example.invalid/r.git", "--dry-run", "--json"])
    payload = json.loads(capsys.readouterr().out)

    assert code == EXIT_OK and not dest.exists()
    assert _steps(payload)["clone"]["detail"] == f"would clone https://example.invalid/r.git into {dest}"
    assert "baseline-claude-code" not in _steps(payload), "no checkout yet, so no baseline to judge"


def test_setup_help_lists_the_dry_run_flag(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["setup", "--help"]) == EXIT_OK
    out = " ".join(capsys.readouterr().out.split())
    assert "--dry-run" in out and "machine baseline" in out
