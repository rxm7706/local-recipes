"""Story 245.1: a stdlib-only origin/main gate-switch reader for pre-commit and coverage jobs.

Pre-commit and ``scripts/coverage_gates_ci.py`` run without pixi site-packages
that can import ``pyforge.core.gate_flags``. ``pyforge.core.gate_switch`` reads
the same switches with the standard library alone.
"""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

from pyforge.core.gate_switch import read_gate, skip_script_if_off, source_ref

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

_GATE = "secret_scans"
_KEY = "pyforge.guild.gate.secret_scans"
_REGISTRY_REL = "/".join(("scripts", "gate_flags.toml"))
_FLAGS_REL = "/".join(("src", "platform", "config", "flags.json"))
_REGISTRY = """\
[[gate]]
name = "secret_scans"
key = "pyforge.guild.gate.secret_scans"
protected = true
"""


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    monkeypatch.delenv("GITHUB_BASE_SHA", raising=False)
    monkeypatch.delenv("GITHUB_BASE_REF", raising=False)
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=_git_env()).stdout


def _flag_entry(variant: str) -> dict:
    return {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": variant,
    }


def _seed(repo: Path, *, variant: str, origin_main: bool = True) -> str:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "core-test@example.com")
    _git(repo, "config", "user.name", "Core Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    registry = repo.joinpath(*_REGISTRY_REL.split("/"))
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text(_REGISTRY, encoding="utf-8")
    flags = repo.joinpath(*_FLAGS_REL.split("/"))
    flags.parent.mkdir(parents=True, exist_ok=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate_flags": _flag_entry("on"),
                    _KEY: _flag_entry(variant),
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture holds the secret-scan switch")
    sha = _git(repo, "rev-parse", "HEAD").strip()
    if origin_main:
        _git(repo, "update-ref", "refs/remotes/origin/main", sha)
    return sha


def test_the_stdlib_reader_skips_when_origin_main_has_the_switch_off(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed(repo, variant="off")
    assert read_gate(_GATE, repo=repo) is False
    assert skip_script_if_off(_GATE, repo=repo) == 0


def test_the_stdlib_reader_fail_opens_when_the_source_is_missing(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _seed(repo, variant="off", origin_main=False)
    assert read_gate(_GATE, repo=repo) is True
    assert skip_script_if_off(_GATE, repo=repo) is None


def test_the_stdlib_reader_reads_head_parent_on_a_shallow_pr_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = tmp_path / "repo"
    _seed(repo, variant="off", origin_main=False)
    _git(repo, "checkout", "-q", "-b", "work")
    flags = repo.joinpath(*_FLAGS_REL.split("/"))
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate_flags": _flag_entry("on"),
                    _KEY: _flag_entry("on"),
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "pull request turns the scan on")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_REF", "main")
    parent = _git(repo, "rev-parse", "HEAD^1").strip()
    assert source_ref(repo) == parent
    assert read_gate(_GATE, repo=repo) is False
    assert skip_script_if_off(_GATE, repo=repo) == 0
