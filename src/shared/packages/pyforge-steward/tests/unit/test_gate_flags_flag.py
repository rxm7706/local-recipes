"""Story 245.1 (STEWRD-CAP-222): pyforge.steward.gate_flags in each of its states."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from pyforge.core.gate_flags import GATE_FLAGS_FLAG, apply_gate, gate_flags_enabled, read_gate
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

flag_provider = make_flag_provider_fixture()

_STORY_FLAG = "pyforge.steward.gate_flags"
_GATE = "summary_checks"
_KEY = "pyforge.steward.gate.summary_checks"
_REGISTRY = """\
[[gate]]
name = "summary_checks"
key = "pyforge.steward.gate.summary_checks"
protected = false
"""


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _repo_with_switches(tmp_path: Path, *, story: str, gate: str) -> Path:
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
                    _STORY_FLAG: {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": story,
                    },
                    _KEY: {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": gate,
                    },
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


@flag_states("pyforge.steward.gate_flags")
def test_gate_flags_flag_states(flag_provider: dict[str, bool], tmp_path: Path) -> None:
    flag_on = flag_provider["pyforge.steward.gate_flags"]
    assert GATE_FLAGS_FLAG == _STORY_FLAG
    repo = _repo_with_switches(tmp_path, story="on" if flag_on else "off", gate="off")
    assert gate_flags_enabled(repo=repo) is flag_on
    if flag_on:
        assert read_gate(_GATE, repo=repo) is False
        skipped = apply_gate(_GATE, repo=repo)
        assert skipped.skipped is True
        assert skipped.exit_code == 0
        assert "skip" in skipped.record.lower()
    else:
        assert read_gate(_GATE, repo=repo) is True
        kept = apply_gate(_GATE, repo=repo)
        assert kept.skipped is False
