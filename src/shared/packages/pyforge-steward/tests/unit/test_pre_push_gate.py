"""Story 241.4 (STEWRD-CAP-218): steward unit coverage of ``pre_push_gate``.

The coverage gate counts this package's tests, not ``tests/scripts/``. These
cases import the helper and drive the origin/main flag read, on and off, the
``off|touched|full`` switch, an unknown value, and the skip alias.
"""

from __future__ import annotations

import json
import os
import runpy
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core.process import ProcessError

from pyforge.steward import pre_push_gate
from pyforge.steward.pre_push_gate import enabled, hook_decision, main, source_ref

_FLAG = "pyforge.steward.gate.pre_push"


def _git_env() -> dict[str, str]:
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(
        GIT_AUTHOR_NAME="t",
        GIT_AUTHOR_EMAIL="t@example.com",
        GIT_COMMITTER_NAME="t",
        GIT_COMMITTER_EMAIL="t@example.com",
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_CONFIG_NOSYSTEM="1",
    )
    return env


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
        cwd=repo,
        env=_git_env(),
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def _flags_payload(variant: str) -> dict[str, object]:
    return {
        "flags": {
            _FLAG: {
                "state": "ENABLED",
                "variants": {"on": True, "off": False},
                "defaultVariant": variant,
            }
        }
    }


def _write_origin_files(
    repo: Path,
    *,
    flags: object | None,
    overlays: object | None = None,
    flags_text: str | None = None,
    overlays_text: str | None = None,
) -> None:
    config = repo / "src" / "platform" / "config"
    config.mkdir(parents=True, exist_ok=True)
    flags_path = config / "flags.json"
    overlays_path = config / "flag-overlays.json"
    if flags_text is not None:
        flags_path.write_text(flags_text, encoding="utf-8")
    elif flags is None:
        if flags_path.exists():
            flags_path.unlink()
    else:
        flags_path.write_text(json.dumps(flags), encoding="utf-8")
    if overlays_text is not None:
        overlays_path.write_text(overlays_text, encoding="utf-8")
    elif overlays is None:
        if overlays_path.exists():
            overlays_path.unlink()
    else:
        overlays_path.write_text(json.dumps(overlays), encoding="utf-8")


def _repo(
    tmp_path: Path,
    *,
    variant: str = "on",
    flags: object | None = ...,
    overlays: object | None = None,
    flags_text: str | None = None,
    overlays_text: str | None = None,
    commit_flags: bool = True,
) -> Path:
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    if commit_flags:
        payload: object | None
        if flags is ...:
            payload = _flags_payload(variant)
        else:
            payload = flags
        _write_origin_files(
            repo,
            flags=payload,
            overlays=overlays,
            flags_text=flags_text,
            overlays_text=overlays_text,
        )
        _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "--allow-empty", "-m", "seed flags")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "-b", "work")
    return repo


def test_origin_main_flag_read_ignores_the_working_tree(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="on")
    _write_origin_files(repo, flags=_flags_payload("off"))
    assert enabled(repo=repo) is True
    decision = hook_decision(repo=repo, environ={})
    assert decision.action == "run"
    assert decision.scope == "touched"


def test_origin_main_off_reads_off_even_when_the_branch_turns_it_on(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="off")
    _write_origin_files(repo, flags=_flags_payload("on"))
    assert enabled(repo=repo) is False
    decision = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "full"})
    assert decision.action == "legacy"
    assert decision.scope == "full"


def test_flag_on_honors_off_touched_and_full(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="on")
    unset = hook_decision(repo=repo, environ={})
    empty = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": ""})
    off = hook_decision(
        repo=repo,
        environ={"PYFORGE_PREFLIGHT": "off", "PYFORGE_PREFLIGHT_SKIP_REASON": "agent choice"},
    )
    touched = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "touched"})
    full = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "full"})
    assert unset.action == "run" and unset.scope == "touched"
    assert empty.action == "run" and empty.scope == "touched"
    assert off.action == "skip" and off.reason == "agent choice"
    assert touched.action == "run" and touched.scope == "touched"
    assert full.action == "run" and full.scope == "full"


def test_flag_off_keeps_legacy_scope(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="off")
    unset = hook_decision(repo=repo, environ={})
    scoped = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT_SCOPE": "touched"})
    ignored = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "off"})
    assert unset.action == "legacy" and unset.scope == "full"
    assert scoped.action == "legacy" and scoped.scope == "touched"
    assert ignored.action == "legacy"


def test_unknown_value_refuses_and_names_the_three_values(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="on")
    decision = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "sometimes"})
    assert decision.action == "refuse"
    for value in ("off", "touched", "full"):
        assert value in decision.message


def test_skip_alias_acts_as_off(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="on")
    named = hook_decision(
        repo=repo,
        environ={"PYFORGE_PREFLIGHT_SKIP": "1", "PYFORGE_PREFLIGHT_SKIP_REASON": "marshal"},
    )
    bare = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT_SKIP": "1"})
    wins = hook_decision(
        repo=repo,
        environ={"PYFORGE_PREFLIGHT_SKIP": "1", "PYFORGE_PREFLIGHT": "full"},
    )
    assert named.action == "skip" and named.reason == "marshal"
    assert named.message == "PYFORGE_PREFLIGHT_SKIP=1"
    assert bare.reason == "no reason given"
    assert wins.action == "skip"


def test_missing_or_unreadable_switch_reads_on(tmp_path: Path) -> None:
    missing = _repo(tmp_path / "missing", commit_flags=False)
    bad_json = _repo(tmp_path / "bad", flags_text="{")
    not_dict = _repo(tmp_path / "list", flags=["nope"])
    no_flags = _repo(tmp_path / "nokey", flags={"flags": {}})
    flags_not_dict = _repo(tmp_path / "flags", flags={"flags": []})
    entry_not_map = _repo(tmp_path / "entry", flags={"flags": {_FLAG: "on"}})
    for repo in (missing, bad_json, not_dict, no_flags, flags_not_dict, entry_not_map):
        assert enabled(repo=repo) is True


def test_overlay_can_turn_the_origin_main_switch_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    repo = _repo(
        tmp_path,
        variant="on",
        overlays={"dev": {_FLAG: "off"}},
    )
    assert enabled(repo=repo) is False


def test_unreadable_or_unusable_overlays_leave_the_tree(tmp_path: Path) -> None:
    bad = _repo(tmp_path / "bad", variant="off", overlays_text="{")
    not_dict = _repo(tmp_path / "list", variant="off", overlays=["nope"])
    env_not_map = _repo(tmp_path / "named", variant="off", overlays={"dev": "off"})
    no_env = _repo(tmp_path / "env", variant="off", overlays={"staging": {_FLAG: "on"}})
    flags_bad = _repo(
        tmp_path / "flags",
        flags={"flags": []},
        overlays={"dev": {_FLAG: "off"}},
    )
    skip_entry = _repo(
        tmp_path / "skip",
        flags={"flags": {_FLAG: "off", "other": {"defaultVariant": "on"}}},
        overlays={"dev": {_FLAG: "on", "other": 1, "missing": "on"}},
    )
    assert enabled(repo=bad) is False
    assert enabled(repo=not_dict) is False
    assert enabled(repo=env_not_map) is False
    assert enabled(repo=no_env) is False
    assert enabled(repo=flags_bad) is True
    assert enabled(repo=skip_entry) is True


def test_source_ref_reads_the_pull_request_base(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="on")
    sha = _git(repo, "rev-parse", "refs/remotes/origin/main").strip()
    assert source_ref(repo, environ={}) == "refs/remotes/origin/main"
    assert (
        source_ref(
            repo,
            environ={"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_SHA": sha},
        )
        == sha
    )
    _git(repo, "update-ref", "refs/remotes/origin/release", sha)
    assert (
        source_ref(
            repo,
            environ={
                "GITHUB_EVENT_NAME": "pull_request",
                "GITHUB_BASE_SHA": "0" * 40,
                "GITHUB_BASE_REF": "release",
            },
        )
        == "refs/remotes/origin/release"
    )
    assert (
        source_ref(
            repo,
            environ={"GITHUB_EVENT_NAME": "pull_request", "GITHUB_BASE_REF": "   "},
        )
        == "refs/remotes/origin/main"
    )
    assert (
        source_ref(
            repo,
            environ={
                "GITHUB_EVENT_NAME": "pull_request",
                "GITHUB_BASE_SHA": "0" * 40,
                "GITHUB_BASE_REF": "missing",
            },
        )
        == "refs/remotes/origin/main"
    )


def test_repo_root_walks_from_cwd_when_repo_is_omitted(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _repo(tmp_path, variant="off")
    nested = repo / "nested"
    nested.mkdir()
    monkeypatch.chdir(nested)
    assert enabled() is False
    nowhere = tmp_path / "nowhere"
    nowhere.mkdir()
    monkeypatch.chdir(nowhere)
    assert enabled() is True


def test_git_failures_read_as_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _repo(tmp_path, variant="on")

    def boom(*_args: object, **_kwargs: object) -> object:
        raise ProcessError("git missing")

    monkeypatch.setattr(pre_push_gate.PosixProcess, "run", boom)
    assert enabled(repo=repo) is True


def test_main_prints_the_decision_and_refuses_unknown(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _repo(tmp_path, variant="on")
    monkeypatch.chdir(repo)
    monkeypatch.delenv("PYFORGE_PREFLIGHT", raising=False)
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    assert main([]) == 0
    line = capsys.readouterr().out.strip().split("\t")
    assert line[0] == "run" and line[1] == "touched"
    monkeypatch.setenv("PYFORGE_PREFLIGHT", "sometimes")
    assert main([]) == 2
    refused = capsys.readouterr().out
    assert "refuse" in refused
    assert "off, touched, full" in refused


def test_module_main_exits_zero_for_an_unset_switch(tmp_path: Path) -> None:
    repo = _repo(tmp_path, variant="on")
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.pop("PYFORGE_PREFLIGHT", None)
    env.pop("PYFORGE_PREFLIGHT_SKIP", None)
    done = subprocess.run(
        [sys.executable, "-m", "pyforge.steward.pre_push_gate"],
        cwd=repo,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0
    action, scope, _reason, _message = done.stdout.strip().split("\t")
    assert action == "run"
    assert scope == "touched"


def test_runpy_covers_module_dunder_main(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _repo(tmp_path, variant="on")
    monkeypatch.chdir(repo)
    monkeypatch.delenv("PYFORGE_PREFLIGHT", raising=False)
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    with pytest.raises(SystemExit) as raised:
        runpy.run_path(pre_push_gate.__file__, run_name="__main__")
    assert raised.value.code == 0
