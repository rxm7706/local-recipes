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


SKILL_PACKAGE = Path(".agents") / "skills" / "pyforge-scribe" / "0.1.4" / "pyforge-scribe"


def _skill_text(root: Path, relative: str) -> str:
    return (root / SKILL_PACKAGE / relative).read_text(encoding="utf-8")


def test_skill_architecture_does_not_claim_every_capture_appends_a_hub_line() -> None:
    text = _skill_text(_repo_root(), "SKILL.md")
    collapsed = " ".join(text.split())
    assert "one line appended to a hub" not in collapsed
    assert "the line appended to the hub" not in collapsed
    architecture = text.split("## Architecture at a Glance", 1)[1].split("## CLI", 1)[0]
    assert "scribe hub" in architecture or "derived" in architecture.lower(), architecture


def test_skill_api_does_not_say_the_hub_receives_the_index_line() -> None:
    text = _skill_text(_repo_root(), "references/full-api-reference.md")
    assert "receives its index line" not in text
    assert "hub:" in text or "derived" in text.lower() or "scribe hub" in text


def test_full_cli_contracts_name_scribe_hub() -> None:
    text = _skill_text(_repo_root(), "references/full-cli-contracts.md")
    assert "scribe hub" in text, "full-cli-contracts.md must name the public hub-read verb"
    assert "writes the record file and appends the line with `_append_hub_line`" not in text


def test_agents_md_boot_names_the_public_hub_read() -> None:
    text = (_repo_root() / "AGENTS.md").read_text(encoding="utf-8")
    team = text.split("## Team memory", 1)[1].split("## ", 1)[0]
    assert "scribe hub" in team, "AGENTS.md § Team memory must name the documented hub read"
    assert "open a hub when its trigger fires" not in team


def test_agents_md_on_trigger_names_the_public_hub_read() -> None:
    text = (_repo_root() / "docs" / "reference" / "agents-md-on-trigger.md").read_text(encoding="utf-8")
    assert "scribe hub" in text, "agents-md-on-trigger.md must name the documented hub read"
    assert "open a hub (`.agents/memory/hubs/<name>.md`" not in text


def test_memory_index_instruction_names_scribe_hub_not_the_hub_file() -> None:
    text = (_repo_root() / ".agents" / "memory" / "MEMORY.md").read_text(encoding="utf-8")
    intro = text.split("## Feedback", 1)[0]
    assert "scribe hub" in intro
    assert "open" in intro and "hubs/<name>.md" not in intro


def test_gemini_boot_names_the_public_hub_read() -> None:
    text = (_repo_root() / "GEMINI.md").read_text(encoding="utf-8")
    assert "scribe hub" in text, "GEMINI.md must name the documented hub read"
    assert "open a hub when its trigger" not in text


def test_brief_template_does_not_tell_the_lead_to_read_the_hub_file_as_the_listing() -> None:
    """A flag-on capture does not rewrite the hub file. The lead must be told to run scribe hub."""
    text = (_repo_root() / "docs" / "reference" / "agent-brief-template.md").read_text(encoding="utf-8")
    header = text.split("## ", 1)[0]
    collapsed = " ".join(header.split())
    assert "scribe hub" in collapsed, "the brief template must name the documented hub read"
    assert "read it before briefing" not in collapsed
    assert "hubs/orchestration.md`; read it" not in collapsed


def test_on_trigger_briefing_instruction_names_the_public_hub_read() -> None:
    text = (_repo_root() / "docs" / "reference" / "agents-md-on-trigger.md").read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if "Briefing, starting or coordinating" in line]
    assert lines, "the on-trigger page must keep the briefing pointer"
    assert "scribe hub" in lines[0], "the briefing instruction must name the documented hub read"
