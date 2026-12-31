"""Story 241.4 (STEWRD-CAP-218): a touched preflight honors a lane's gate switch."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.steward import preflight

pytestmark = pytest.mark.live_tree


def _git(repo: Path, *args: str) -> str:
    import subprocess

    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


def _branch_with_prove_rows_off(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    ledger = repo / "_bmad-output/program-pyforge/tickets/initiative-pyforge-alpha/deferred-work-ledger.md"
    ledger.parent.mkdir(parents=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    ledger.write_text("# Deferred work\n\n## DW-a-1: a finding\n  status: open\n", encoding="utf-8")
    flags = repo / "src/platform/config/flags.json"
    flags.parent.mkdir(parents=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate.prove_rows": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "off",
                    }
                }
            }
        ),
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "seed")
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    _git(repo, "checkout", "-q", "-b", "burn-down")
    ledger.write_text(
        "# Deferred work\n\n## DW-a-1: a finding\n  status: resolved\n"
        "  resolution: 2026-12-01 — fixed: `core.py:1`; `tests/test_core.py::test_a`\n",
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "close a row")
    return repo


_PROVE_ROWS_TOML = (
    "[feature.guild-tasks.tasks.pr-preflight-lanes]\n"
    'depends-on = ["a", "preflight-prove-rows"]\n'
    "[feature.guild-tasks.tasks.a]\ncmd = 'true'\n"
    "[feature.guild-tasks.tasks.preflight-prove-rows]\ncmd = 'true'\n"
)


def test_a_touched_run_records_a_switched_off_lane_as_skipped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _branch_with_prove_rows_off(tmp_path)
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(_PROVE_ROWS_TOML, encoding="utf-8")
    ran: list[str] = []
    monkeypatch.setenv("PYFORGE_PREFLIGHT_SCOPE", "touched")

    def run_ctx(ctx: preflight.LaneRunContext) -> int:
        ran.append(ctx.lane.task)
        return 0

    code = preflight.run_preflight(
        repo,
        pixi_path=pixi_path,
        run_lane_ctx=run_ctx,
        jobs=1,
        install_environment=lambda _env: 0,
        scratch_parent=tmp_path / "scratch",
    )

    assert code == preflight.EXIT_OK
    assert "preflight-prove-rows" not in ran
    lines = (repo / preflight.JOURNAL_RELATIVE).read_text(encoding="utf-8").strip().splitlines()
    records = [json.loads(line) for line in lines if line.strip()]
    record = next(item for item in reversed(records) if "lanes" in item)
    lane = next(item for item in record["lanes"] if item["task"] == "preflight-prove-rows")
    assert "skip" in str(lane).lower()
