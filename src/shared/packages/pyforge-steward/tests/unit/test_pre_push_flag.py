"""Story 241.4 (STEWRD-CAP-218): pyforge.steward.gate.pre_push in each of its states."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.pre_push_gate import FLAG_KEY, enabled, hook_decision

flag_provider = make_flag_provider_fixture()

_PRE_PUSH_FLAG = "pyforge.steward.gate.pre_push"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _repo_with_origin_main_switch(tmp_path: Path, variant: str) -> Path:
    """A branch whose origin/main carries the pre-push switch at ``variant``."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate.pre_push": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": variant,
                    }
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


@flag_states("pyforge.steward.gate.pre_push")
def test_pre_push_flag_states(flag_provider: dict[str, bool], tmp_path: Path) -> None:
    flag_on = flag_provider["pyforge.steward.gate.pre_push"]
    assert FLAG_KEY == "pyforge.steward.gate.pre_push"
    assert FLAG_KEY == _PRE_PUSH_FLAG
    repo = _repo_with_origin_main_switch(tmp_path, "on" if flag_on else "off")
    unset = hook_decision(repo=repo, environ={})
    full = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "full"})
    off = hook_decision(repo=repo, environ={"PYFORGE_PREFLIGHT": "off"})
    if flag_on:
        assert enabled(repo=repo) is True
        assert unset.action == "run"
        assert unset.scope == "touched"
        assert full.action == "run"
        assert full.scope == "full"
        assert off.action == "skip"
    else:
        assert enabled(repo=repo) is False
        assert unset.action == "legacy"
        assert unset.scope == "full"
        assert full.action == "legacy"
        assert off.action == "legacy"
