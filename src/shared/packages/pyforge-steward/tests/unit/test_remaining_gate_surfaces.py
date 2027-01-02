"""Story 245.1 (STEWRD-CAP-222): remaining gates skip on the five surfaces.

CI, preflight, marshal, pytest and the hook each consult the same origin/main
switch. A branch that turns a gate off while main has it on does not skip.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from pyforge.core.gate_flags import apply_gate, force_gate_on, list_skipped, read_gate, reset_skips

from pyforge.steward.gate_surfaces import (
    hook_consults_gate,
    marshal_consults_gate,
    preflight_consults_gate,
    pytest_consults_gate,
    run_ci_gate,
)

_GATE = "flag_gate_check"
_KEY = "pyforge.guild.gate.flag_gate"
_OTHER = "lint-types"
_OTHER_KEY = "pyforge.guild.gate.lint_types"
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
def _reset() -> None:
    reset_skips()


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _entry(variant: str) -> dict:
    return {"state": "ENABLED", "variants": {"on": True, "off": False}, "defaultVariant": variant}


def _seed(repo: Path, *, gate: str = "on", other: str = "on") -> None:
    repo.mkdir(parents=True, exist_ok=True)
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
                    "pyforge.steward.gate_flags": _entry("on"),
                    _KEY: _entry(gate),
                    _OTHER_KEY: _entry(other),
                }
            }
        ),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed")
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())


def test_a_branch_off_while_main_on_still_runs_every_surface(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed(repo, gate="on")
    _git(repo, "checkout", "-q", "-b", "work")
    flags = repo / "src" / "platform" / "config" / "flags.json"
    payload = json.loads(flags.read_text(encoding="utf-8"))
    payload["flags"][_KEY]["defaultVariant"] = "off"
    flags.write_text(json.dumps(payload), encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "branch turns the gate off")
    assert read_gate(_GATE, repo=repo) is True
    assert run_ci_gate(_GATE, repo=repo, run=lambda: 1).skipped is False
    assert preflight_consults_gate(_GATE, repo=repo).skipped is False
    assert marshal_consults_gate(_GATE, repo=repo).skipped is False
    assert pytest_consults_gate(_GATE, repo=repo) is True
    assert hook_consults_gate(_GATE, repo=repo).skipped is False


def test_main_off_skips_records_and_exits_zero_on_every_surface(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed(repo, gate="off")
    _git(repo, "checkout", "-q", "-b", "work")
    ran = {"n": 0}

    def boom() -> int:
        ran["n"] += 1
        return 1

    ci = run_ci_gate(_GATE, repo=repo, run=boom)
    assert ci.skipped is True
    assert ci.exit_code == 0
    assert ran["n"] == 0
    assert preflight_consults_gate(_GATE, repo=repo).skipped is True
    assert marshal_consults_gate(_GATE, repo=repo).exit_code == 0
    assert pytest_consults_gate(_GATE, repo=repo) is False
    assert hook_consults_gate(_GATE, repo=repo).skipped is True
    assert any(_GATE in record for record in list_skipped())


def test_a_run_that_skipped_two_gates_lists_both(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed(repo, gate="off", other="off")
    _git(repo, "checkout", "-q", "-b", "work")
    apply_gate(_GATE, repo=repo)
    apply_gate(_OTHER, repo=repo)
    listed = list_skipped()
    assert len(listed) == 2
    assert any(_GATE in row for row in listed)
    assert any(_OTHER in row for row in listed)


def test_a_fixture_test_of_a_gate_forces_that_gate_on(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed(repo, gate="off")
    _git(repo, "checkout", "-q", "-b", "work")
    with force_gate_on(_GATE):
        assert pytest_consults_gate(_GATE, repo=repo) is True
        assert run_ci_gate(_GATE, repo=repo, run=lambda: 0).skipped is False
