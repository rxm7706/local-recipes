"""Story 245.1 (STEWRD-CAP-222): one origin/main gate-switch reader for every station.

Stations cannot import ``pyforge.doctor``, so the shared reader lives in
``pyforge.core.gate_flags``. Every git case drives a real repository under
``tmp_path``. The reader takes switches from ``refs/remotes/origin/main``, or
from the pull request's base in CI, never from the branch tip.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

from pyforge.core.gate_flags import (
    GATE_FLAGS_FLAG,
    GateSwitchError,
    apply_gate,
    force_gate_on,
    gate_flags_enabled,
    gate_on,
    list_skipped,
    read_gate,
    recorded_skips,
    reset_skips,
    skip_script_if_off,
    source_ref,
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
_OTHER = "lint-types"
_OTHER_KEY = "pyforge.guild.gate.lint_types"
_REGISTRY_REL = "/".join(("scripts", "gate_flags.toml"))
_FLAGS_REL = "/".join(("src", "platform", "config", "flags.json"))
_OVERLAYS_REL = "/".join(("src", "platform", "config", "flag-overlays.json"))
_REGISTRY = """\
[[gate]]
name = "flag_gate_check"
key = "pyforge.guild.gate.flag_gate"
protected = true

[[gate]]
name = "lint-types"
key = "pyforge.guild.gate.lint_types"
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
    _git(repo, "config", "user.email", "core-test@example.com")
    _git(repo, "config", "user.name", "Core Test")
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


def _flag_entry(variant: str) -> dict:
    return {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": variant,
    }


def _flags_payload(
    *,
    gate_variant: str | None = "on",
    other_variant: str | None = None,
    story_variant: str = "on",
) -> dict:
    flags: dict[str, dict] = {GATE_FLAGS_FLAG: _flag_entry(story_variant)}
    if gate_variant is not None:
        flags[_KEY] = _flag_entry(gate_variant)
    if other_variant is not None:
        flags[_OTHER_KEY] = _flag_entry(other_variant)
    return {"flags": flags}


def _seed_main(
    repo: Path,
    *,
    gate_variant: str | None = "on",
    other_variant: str | None = None,
    story_variant: str = "on",
) -> str:
    _init_repo(repo)
    _write(repo, _REGISTRY_REL, _REGISTRY)
    _write(
        repo,
        _FLAGS_REL,
        json.dumps(
            _flags_payload(
                gate_variant=gate_variant,
                other_variant=other_variant,
                story_variant=story_variant,
            ),
            indent=2,
        )
        + "\n",
    )
    sha = _commit_all(repo, "main holds the gate switch")
    _origin_main_at(repo, sha)
    return sha


def test_a_gate_switch_with_another_value_fails_validation() -> None:
    with pytest.raises(GateSwitchError, match="pr"):
        validate_switch("pr")
    with pytest.raises(GateSwitchError, match="schedule"):
        validate_switch("schedule")
    assert validate_switch("on") == "on"
    assert validate_switch("off") == "off"


def test_the_reader_does_not_treat_schedule_as_a_switch_value() -> None:
    with pytest.raises(GateSwitchError):
        validate_switch("schedule")
    with pytest.raises(GateSwitchError):
        validate_switch("pull_request")
    with pytest.raises(GateSwitchError):
        validate_switch("push")


def test_a_branch_that_turns_a_gate_off_while_main_has_it_on_reads_on(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="on")
    _git(repo, "checkout", "-q", "-b", "work")
    _write(
        repo,
        _FLAGS_REL,
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
    )
    _commit_all(repo, "branch turns the gate off")
    assert read_gate(_GATE, repo=repo) is True


def test_a_ci_pull_request_checkout_reads_the_base_commit(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    base = _seed_main(repo, gate_variant="on")
    _git(repo, "checkout", "-q", "-b", "work")
    _write(
        repo,
        _FLAGS_REL,
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
    )
    _commit_all(repo, "pull request turns the gate off")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_SHA", base)
    assert source_ref(repo) == base
    assert read_gate(_GATE, repo=repo) is True


def _drop_origin_main(repo: Path) -> None:
    _git(repo, "update-ref", "-d", "refs/remotes/origin/main")


def test_a_live_shallow_pr_checkout_without_base_sha_reads_the_parent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A CI pull-request checkout is depth 2 with no origin/main and no GITHUB_BASE_SHA.

    HEAD is the merge commit (or the two-commit tip) and HEAD^1 stands for the base.
    """
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write(repo, _REGISTRY_REL, _REGISTRY)
    _write(
        repo,
        _FLAGS_REL,
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
    )
    _commit_all(repo, "base holds the gate off")
    _git(repo, "checkout", "-q", "-b", "work")
    _write(
        repo,
        _FLAGS_REL,
        json.dumps(_flags_payload(gate_variant="on"), indent=2) + "\n",
    )
    _commit_all(repo, "pull request turns the gate on")
    _drop_origin_main(repo)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_REF", "main")
    parent = _git(repo, "rev-parse", "HEAD^1").strip()
    assert source_ref(repo) == parent
    assert read_gate(_GATE, repo=repo) is False
    skipped = skip_script_if_off(_GATE, repo=repo)
    assert skipped == 0


def test_a_missing_pr_source_fail_opens(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """When the base commit cannot be read, the gate stays on."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write(repo, _REGISTRY_REL, _REGISTRY)
    _write(
        repo,
        _FLAGS_REL,
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
    )
    _commit_all(repo, "only commit, gate off on the branch")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_REF", "main")
    assert read_gate(_GATE, repo=repo) is True
    assert skip_script_if_off(_GATE, repo=repo) is None


def test_a_missing_key_reads_on(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant=None)
    assert read_gate(_GATE, repo=repo) is True


def test_a_gate_whose_switch_is_off_skips_records_and_exits_zero(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off")
    applied = apply_gate(_GATE, repo=repo)
    assert applied.skipped is True
    assert applied.exit_code == 0
    assert _GATE in applied.record
    assert recorded_skips() == (applied.record,)


def test_a_run_that_skipped_two_gates_lists_both(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off", other_variant="off")
    first = apply_gate(_GATE, repo=repo)
    second = apply_gate(_OTHER, repo=repo)
    listed = list_skipped()
    assert first.record in listed
    assert second.record in listed
    assert listed == (first.record, second.record)


def test_a_fixture_force_keeps_the_gate_on_when_main_has_it_off(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off")
    assert read_gate(_GATE, repo=repo) is False
    with force_gate_on(_GATE):
        assert read_gate(_GATE, repo=repo) is True
    assert read_gate(_GATE, repo=repo) is False


def test_story_flag_off_runs_each_gate_as_before(tmp_path: Path) -> None:
    """Fallback: WHILE ``pyforge.steward.gate_flags`` is off, each gate runs as on this Story's start."""
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="off", story_variant="off")
    assert gate_flags_enabled(repo=repo) is False
    assert read_gate(_GATE, repo=repo) is True
    applied = apply_gate(_GATE, repo=repo)
    assert applied.skipped is False


def test_source_ref_defaults_to_origin_main(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed_main(repo)
    assert source_ref(repo) == "refs/remotes/origin/main"


def test_a_fixture_tree_keeps_the_local_switch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A fixture that points PYFORGE_FLAGS_PATH at a tree keeps that tree's switch."""
    repo = tmp_path / "repo"
    _seed_main(repo, gate_variant="on")
    tree = tmp_path / "fixture-flags.json"
    tree.write_text(
        json.dumps(_flags_payload(gate_variant="off"), indent=2) + "\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert gate_on(_GATE, _KEY, repo=repo) is False
    assert read_gate(_GATE, repo=repo) is True


def test_a_parked_check_fixture_under_pytest_still_runs_when_main_has_it_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A parked-loop check's own fixture tests still run the check while its switch is off."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write(
        repo,
        _REGISTRY_REL,
        _REGISTRY
        + """
[[gate]]
name = "loop_stall_check"
key = "pyforge.marshal.gate.loop_stall_check"
protected = false
""",
    )
    payload = _flags_payload()
    payload["flags"]["pyforge.marshal.gate.loop_stall_check"] = _flag_entry("off")
    _write(repo, _FLAGS_REL, json.dumps(payload, indent=2) + "\n")
    sha = _commit_all(repo, "parked loop-stall switch off")
    _origin_main_at(repo, sha)
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "fixture")
    assert skip_script_if_off("loop_stall_check", repo=repo) is None
    monkeypatch.delenv("PYTEST_CURRENT_TEST")
    assert skip_script_if_off("loop_stall_check", repo=repo) == 0
