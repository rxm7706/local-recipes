"""Steward Story 246.2 (STEWRD-CAP-223): remaining checks judge only what they need.

Unit cases: workspace clean skips empty and dirty worktrees; a missing preflight
budget row is allowed.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from pyforge.steward.narrowed_gates import remaining_checks_narrowed
from pyforge.steward.preflight_budget import evaluate_budget
from pyforge.steward.workspace import clean_workspaces, start_workspace


def _git(*args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True)


def _make_repo(tmp_path: Path) -> Path:
    origin = tmp_path / "origin.git"
    subprocess.run(["git", "init", "--bare", str(origin)], check=True, capture_output=True)
    work = tmp_path / "local-recipes"
    work.mkdir()
    _git("init", "-b", "main", cwd=work)
    _git("config", "user.email", "test@example.com", cwd=work)
    _git("config", "user.name", "Test", cwd=work)
    scripts = work / "scripts"
    scripts.mkdir()
    (scripts / "bmad-loop-worktree").write_text("#!/usr/bin/env true\n", encoding="utf-8")
    (work / "README.md").write_text("scratch\n", encoding="utf-8")
    _git("add", "-A", cwd=work)
    _git("commit", "-m", "init", cwd=work)
    _git("remote", "add", "origin", str(origin), cwd=work)
    _git("push", "-u", "origin", "main", cwd=work)
    return work


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    return _make_repo(tmp_path)


def _clean(repo: Path, tmp_path: Path, slug: str) -> dict:
    bookkeeping = repo / ".steward" / "workspaces.yaml"
    return clean_workspaces(
        slug=slug,
        root=repo,
        bookkeeping=bookkeeping,
        archive_dir=tmp_path / "archive",
        confirm=lambda _s: True,
    )


def test_workspace_clean_skips_an_empty_worktree(repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.workspace.remaining_checks_narrowed", lambda: True)
    bookkeeping = repo / ".steward" / "workspaces.yaml"
    dest = tmp_path / "empty-wt"
    start_workspace("empty-wt", root=repo, bookkeeping=bookkeeping, path=dest, from_ref="origin/main")
    for child in list(dest.iterdir()):
        if child.is_dir() and not child.is_symlink():
            subprocess.run(["rm", "-rf", str(child)], check=True)
        else:
            child.unlink()
    assert dest.is_dir()
    assert list(dest.iterdir()) == []

    result = _clean(repo, tmp_path, "empty-wt")

    assert result["archived"] == []
    assert result["skipped"][0]["reason"] == "empty"
    assert dest.is_dir()


def test_workspace_clean_skips_a_dirty_worktree(repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.workspace.remaining_checks_narrowed", lambda: True)
    bookkeeping = repo / ".steward" / "workspaces.yaml"
    dest = tmp_path / "dirty-wt"
    start_workspace("dirty-wt", root=repo, bookkeeping=bookkeeping, path=dest, from_ref="origin/main")
    (dest / "README.md").write_text("edited, not committed\n", encoding="utf-8")

    result = _clean(repo, tmp_path, "dirty-wt")

    assert result["archived"] == []
    assert result["skipped"][0]["reason"] == "dirty"
    assert dest.is_dir()
    assert (dest / "README.md").read_text(encoding="utf-8") == "edited, not committed\n"


def test_workspace_clean_keeps_earlier_reach_when_the_flag_is_off(
    repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("pyforge.steward.workspace.remaining_checks_narrowed", lambda: False)
    bookkeeping = repo / ".steward" / "workspaces.yaml"
    dest = tmp_path / "dirty-off"
    start_workspace("dirty-off", root=repo, bookkeeping=bookkeeping, path=dest, from_ref="origin/main")
    (dest / "README.md").write_text("edited, not committed\n", encoding="utf-8")

    result = _clean(repo, tmp_path, "dirty-off")

    assert [row["slug"] for row in result["archived"]] == ["dirty-off"]


def test_a_missing_preflight_budget_row_is_allowed(tmp_path: Path) -> None:
    budgets = tmp_path / "docs/governance/preflight-budgets.toml"
    budgets.parent.mkdir(parents=True)
    budgets.write_text(
        "[defaults]\nsingle_station = 90\nfull = 240\n\n[lanes]\n\n[work]\n",
        encoding="utf-8",
    )
    journal = tmp_path / ".steward" / "preflight-runs.jsonl"
    journal.parent.mkdir(parents=True)
    journal.write_text(
        '{"run_id": "r1", "total_seconds": 10.0, "selection": {"mode": "full"}, '
        '"lanes": [{"task": "lint-types", "environment": "pyforge-guild", "status": "ok", "seconds": 9.0}]}\n',
        encoding="utf-8",
    )
    result = evaluate_budget(tmp_path)
    assert result.exit_code == 0


def test_keys_check_allows_a_planted_missing_budget_row_when_narrowed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The keys check itself, flag on, allows a lane that has no budget row."""
    from pyforge.steward.preflight_budget import missing_budget_rows_exit

    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.remaining_checks_narrowed",
        lambda: True,
    )
    monkeypatch.setattr(
        "pyforge.steward.preflight_budget.remaining_checks_narrowed",
        lambda: True,
    )
    planted_missing = ["lint-types@pyforge-guild"]
    assert missing_budget_rows_exit(planted_missing) == 0


def test_keys_check_fails_a_planted_missing_budget_row_when_the_flag_is_off(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from pyforge.steward.preflight_budget import missing_budget_rows_exit

    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.remaining_checks_narrowed",
        lambda: False,
    )
    monkeypatch.setattr(
        "pyforge.steward.preflight_budget.remaining_checks_narrowed",
        lambda: False,
    )
    planted_missing = ["lint-types@pyforge-guild"]
    assert missing_budget_rows_exit(planted_missing) != 0


def test_remaining_checks_narrowed_follows_the_flag(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.read_boolean",
        lambda key, default=False, **_kw: True,
    )
    assert remaining_checks_narrowed() is True
    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.read_boolean",
        lambda key, default=False, **_kw: False,
    )
    assert remaining_checks_narrowed() is False
