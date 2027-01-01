"""Story 73.1 send-back: the documented hub read is the public path a session is told to open.

`MEMORY.md` names that path. A flag-on capture writes only the record, so the hub
file on disk does not list it; the documented read still does.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from pyforge.scribe.cli import app

pytestmark = pytest.mark.live_tree

runner = CliRunner()
SESSION_CLOSE_SLUG = "a-pre-commit-ruff-fix-that-collapses-a-return-onto-one-line"
SESSION_CLOSE_HUB = "skills-tooling"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "memory").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/memory)")


def test_memory_index_names_the_public_hub_read() -> None:
    text = (_repo_root() / ".agents" / "memory" / "MEMORY.md").read_text(encoding="utf-8")
    assert "scribe hub" in text, "MEMORY.md must name the public hub-read verb a session runs"


def test_the_documented_hub_read_lists_the_session_close_record() -> None:
    # Path reads use a subdirectory of the located root; TEAM_MEMORY_ROOT is
    # cwd-relative and pixi runs this suite from the worktree root, so the CLI
    # does not need chdir (which would hand the bare repo root to the code).
    memory = _repo_root() / ".agents" / "memory"
    record = memory / "feedback" / f"{SESSION_CLOSE_SLUG}.md"
    assert record.is_file(), record
    hub_file = (memory / "hubs" / f"{SESSION_CLOSE_HUB}.md").read_text(encoding="utf-8")
    assert SESSION_CLOSE_SLUG not in hub_file

    result = runner.invoke(app, ["hub", SESSION_CLOSE_HUB])

    assert result.exit_code == 0, result.output
    assert SESSION_CLOSE_SLUG in result.stdout


def test_public_capture_text_does_not_claim_every_capture_appends_a_hub_line() -> None:
    root = _repo_root()
    paths = (
        root / ".agents" / "skills" / "pyforge-scribe" / "0.1.4" / "pyforge-scribe" / "SKILL.md",
        root / "src" / "shared" / "packages" / "pyforge-scribe" / "README.md",
    )
    for path in paths:
        text = path.read_text(encoding="utf-8")
        assert "and appends its index line under `## Entries` in a hub" not in text, path
        assert "and appends one\nindex line under `## Entries` in a hub" not in text, path
