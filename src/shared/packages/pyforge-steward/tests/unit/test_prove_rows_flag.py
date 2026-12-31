"""Story 241.2 (STEWRD-CAP-218): pyforge.steward.gate.prove_rows in each of its states."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.prove_rows_gate import FLAG_KEY, enabled, run_ci_step, skip_preflight_lane

flag_provider = make_flag_provider_fixture()

_PROVE_ROWS_FLAG = "pyforge.steward.gate.prove_rows"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _repo_with_origin_main_switch(tmp_path: Path, variant: str) -> Path:
    """A branch whose origin/main carries the prove-rows switch at ``variant``."""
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
                    "pyforge.steward.gate.prove_rows": {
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


@flag_states("pyforge.steward.gate.prove_rows")
def test_prove_rows_flag_states(flag_provider: dict[str, bool], tmp_path: Path) -> None:
    flag_on = flag_provider["pyforge.steward.gate.prove_rows"]
    assert FLAG_KEY == "pyforge.steward.gate.prove_rows"
    assert FLAG_KEY == _PROVE_ROWS_FLAG
    repo = _repo_with_origin_main_switch(tmp_path, "on" if flag_on else "off")
    ci = run_ci_step(prove=lambda: 0, repo=repo)
    lane = skip_preflight_lane(repo=repo)
    if flag_on:
        assert enabled(repo=repo) is True
        assert ci.skipped is False
        assert ci.exit_code == 0
        assert lane.skipped is False
    else:
        assert enabled(repo=repo) is False
        assert ci.skipped is True
        assert ci.exit_code == 0
        assert "skip" in ci.record.lower()
        assert lane.skipped is True
        assert "skip" in lane.record.lower()
