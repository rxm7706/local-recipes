"""Story 241.3 (STEWRD-CAP-218): pyforge.steward.gate.detectors_sweep in each of its states."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.detectors_sweep_gate import FLAG_KEY, enabled, run_ci_step

flag_provider = make_flag_provider_fixture()

_SWEEP_FLAG = "pyforge.steward.gate.detectors_sweep"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _repo_with_origin_main_switch(tmp_path: Path, variant: str) -> Path:
    """A branch whose origin/main carries the detectors-sweep switch at ``variant``."""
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
                    "pyforge.steward.gate.detectors_sweep": {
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


@flag_states("pyforge.steward.gate.detectors_sweep")
def test_detectors_sweep_flag_states(flag_provider: dict[str, bool], tmp_path: Path) -> None:
    flag_on = flag_provider["pyforge.steward.gate.detectors_sweep"]
    assert FLAG_KEY == "pyforge.steward.gate.detectors_sweep"
    assert FLAG_KEY == _SWEEP_FLAG
    repo = _repo_with_origin_main_switch(tmp_path, "on" if flag_on else "off")
    planted = run_ci_step(sweep=lambda: 1, repo=repo)
    clean = run_ci_step(sweep=lambda: 0, repo=repo)
    if flag_on:
        assert enabled(repo=repo) is True
        assert planted.skipped is False
        assert planted.exit_code == 1
        assert planted.ok is False
        assert clean.skipped is False
        assert clean.exit_code == 0
        assert clean.ok is True
    else:
        assert enabled(repo=repo) is False
        assert planted.skipped is True
        assert planted.exit_code == 0
        assert planted.ok is True
        assert "skip" in planted.record.lower()
        assert clean.skipped is True
        assert clean.exit_code == 0
