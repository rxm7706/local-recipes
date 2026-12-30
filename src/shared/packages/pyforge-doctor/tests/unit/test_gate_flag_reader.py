"""Unit tests for the binary gate reader (Story 96.4, DOCTOR-CAP-124).

Every git case drives a real repository under ``tmp_path``. The reader reads
``refs/remotes/origin/main``, never a local branch of that name, and never HEAD.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest
from pyforge.testing_kit.flags import flagd_tree

from pyforge.doctor.gate_flag_reader import (
    GATE_FLAG_READER_FLAG,
    GateSwitchError,
    apply_gate,
    force_gate_on,
    read_gate,
    recorded_skips,
    reset_skips,
    validate_switch,
)

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

_GATE = "flag_gate_check"
_KEY = "pyforge.guild.gate.flag_gate"
_REGISTRY = """\
[[gate]]
name = "flag_gate_check"
key = "pyforge.guild.gate.flag_gate"
protected = true
"""


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    monkeypatch.delenv("PYFORGE_FLAGS_PATH", raising=False)
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    monkeypatch.delenv("GITHUB_BASE_SHA", raising=False)
    monkeypatch.delenv("GITHUB_BASE_REF", raising=False)
    reset_skips()


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=_git_env()).stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _commit_all(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


def _origin_main_at(repo: Path, sha: str) -> None:
    _git(repo, "update-ref", "refs/remotes/origin/main", sha)


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _flags_payload(*, gate_variant: str | None, reader_variant: str = "on") -> dict:
    flags: dict[str, dict] = {
        GATE_FLAG_READER_FLAG: {
            "state": "ENABLED",
            "variants": {"on": True, "off": False},
            "defaultVariant": reader_variant,
        }
    }
    if gate_variant is not None:
        flags[_KEY] = {
            "state": "ENABLED",
            "variants": {"on": True, "off": False},
            "defaultVariant": gate_variant,
        }
    return {"flags": flags}


def _seed_main(repo: Path, *, gate_variant: str | None, reader_variant: str = "on") -> str:
    _init_repo(repo)
    _write(repo, "scripts/gate_flags.toml", _REGISTRY)
    _write(
        repo,
        "src/platform/config/flags.json",
        json.dumps(_flags_payload(gate_variant=gate_variant, reader_variant=reader_variant), indent=2) + "\n",
    )
    sha = _commit_all(repo, "main holds the gate switch")
    _origin_main_at(repo, sha)
    return sha


def _enable_reader(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, *, on: bool = True) -> None:
    folder = tmp_path / "reader-flags"
    folder.mkdir(parents=True, exist_ok=True)
    tree = flagd_tree(folder, {GATE_FLAG_READER_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def test_a_gate_switch_with_another_value_fails_validation() -> None:
    with pytest.raises(GateSwitchError, match="pr"):
        validate_switch("pr")
    with pytest.raises(GateSwitchError, match="schedule"):
        validate_switch("schedule")
    assert validate_switch("on") == "on"
    assert validate_switch("off") == "off"


def test_a_branch_that_turns_a_gate_off_while_main_has_it_on_reads_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="on")
    _enable_reader(tmp_path, monkeypatch)
    _git(repo, "checkout", "-q", "-b", "work")
    _write(
        repo,
        "src/platform/config/flags.json",
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
    )
    _commit_all(repo, "branch turns the gate off")
    assert read_gate(_GATE, repo=repo) is True


def test_a_ci_pull_request_checkout_reads_the_base_commit(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    base = _seed_main(repo, gate_variant="on")
    _enable_reader(tmp_path, monkeypatch)
    _git(repo, "checkout", "-q", "-b", "work")
    _write(
        repo,
        "src/platform/config/flags.json",
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
    )
    _commit_all(repo, "pull request turns the gate off")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_SHA", base)
    assert read_gate(_GATE, repo=repo) is True


def test_a_missing_key_reads_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant=None)
    _enable_reader(tmp_path, monkeypatch)
    assert read_gate(_GATE, repo=repo) is True


def test_an_unreadable_tree_reads_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write(repo, "scripts/gate_flags.toml", _REGISTRY)
    _write(repo, "src/platform/config/flags.json", "{not json")
    sha = _commit_all(repo, "unreadable tree")
    _origin_main_at(repo, sha)
    _enable_reader(tmp_path, monkeypatch)
    assert read_gate(_GATE, repo=repo) is True


def test_a_gate_whose_switch_is_off_records_a_skip_and_exits_0(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off")
    _enable_reader(tmp_path, monkeypatch)
    result = apply_gate(_GATE, repo=repo)
    assert result.skipped is True
    assert result.exit_code == 0
    assert _GATE in result.record
    assert any(_GATE in row for row in recorded_skips())


def test_a_schedule_trigger_is_not_a_flag_value(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="on")
    _enable_reader(tmp_path, monkeypatch)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    assert read_gate(_GATE, repo=repo) is True
    with pytest.raises(GateSwitchError, match="schedule"):
        validate_switch("schedule")


def test_when_the_reader_flag_is_off_every_gate_runs_as_before(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off")
    _enable_reader(tmp_path, monkeypatch, on=False)
    assert read_gate(_GATE, repo=repo) is True
    result = apply_gate(_GATE, repo=repo)
    assert result.skipped is False


def test_a_fixture_forces_a_gate_on_even_when_main_has_it_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off")
    _enable_reader(tmp_path, monkeypatch)
    assert read_gate(_GATE, repo=repo) is False
    with force_gate_on(_GATE):
        assert read_gate(_GATE, repo=repo) is True
        result = apply_gate(_GATE, repo=repo)
        assert result.skipped is False
