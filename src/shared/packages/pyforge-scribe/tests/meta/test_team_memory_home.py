"""Story 46.5 (SCRIBE-CAP-43): team memory lives in the neutral folder, and scribe reads it from one constant.

`scribe capture` writes under `.agents/memory/` from a primary checkout and from a linked worktree (each is a repo
root, the working directory scribe resolves against), and `scribe recall --mode memory` reads what a compile took from
there. Nothing here touches the real repository's team memory: every test works in its own `tmp_path`.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
from typer.testing import CliRunner

import pyforge.scribe.cli as cli_module
from pyforge.scribe.cli import app
from pyforge.scribe.models import TEAM_MEMORY_DIR, TEAM_MEMORY_ROOT

runner = CliRunner()

_INDEX = "# Team Memory Index\n\n## Feedback\n\n## Project\n\n## Reference\n"


def _scaffold(root: Path) -> Path:
    memory = root / ".agents" / "memory"
    for capture_type in ("feedback", "project", "reference"):
        (memory / capture_type).mkdir(parents=True)
        (memory / "hubs").mkdir(exist_ok=True)
        (memory / "hubs" / f"{capture_type}.md").write_text(
            f"# {capture_type.title()}\n\n## Entries\n", encoding="utf-8"
        )
    (memory / "MEMORY.md").write_text(_INDEX, encoding="utf-8")
    return memory


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
    )


def test_the_declared_home_is_the_neutral_folder_and_the_cli_reads_it() -> None:
    assert TEAM_MEMORY_DIR == ".agents/memory"
    assert TEAM_MEMORY_ROOT == Path(".agents") / "memory"
    assert cli_module._MEMORY_ROOT == TEAM_MEMORY_ROOT


def test_capture_writes_under_the_neutral_folder_from_a_primary_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold(tmp_path)

    result = runner.invoke(
        app, ["capture", "--type", "feedback", "--text", "Pin the runner image.", "--description", "Pin the image."]
    )

    assert result.exit_code == 0, result.output
    assert len(list((memory / "feedback").glob("*.md"))) == 1
    assert not (tmp_path / ".claude" / "memory").exists()


def test_capture_writes_under_the_neutral_folder_from_a_linked_worktree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    primary = tmp_path / "primary"
    primary.mkdir()
    _git(primary, "init", "-q", "-b", "main")
    _scaffold(primary)
    _git(primary, "add", "-A")
    _git(primary, "commit", "-q", "-m", "seed team memory")
    linked = tmp_path / "linked"
    _git(primary, "worktree", "add", "-q", str(linked), "-b", "side")
    monkeypatch.chdir(linked)

    result = runner.invoke(
        app, ["capture", "--type", "project", "--text", "The ruling holds.", "--description", "The ruling holds."]
    )

    assert result.exit_code == 0, result.output
    assert len(list((linked / ".agents" / "memory" / "project").glob("*.md"))) == 1
    assert list((primary / ".agents" / "memory" / "project").glob("*.md")) == []
    assert not (linked / ".claude" / "memory").exists()


def test_recall_in_memory_mode_reads_what_a_compile_took_from_the_neutral_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    memory = _scaffold(tmp_path)
    (memory / "project" / "kuzu-drop.md").write_text(
        '---\nname: "kuzu-drop"\ndescription: "d"\nmetadata:\n  type: project\n---\n'
        "We dropped Kuzu because it was archived upstream after an acquisition.\n",
        encoding="utf-8",
    )
    assert runner.invoke(app, ["graph", "compile", "--nightly"]).exit_code == 0

    result = runner.invoke(app, ["recall", "why did we drop Kuzu", "--mode", "memory"])

    assert result.exit_code == 0, result.output
    assert "archived upstream" in result.output
    assert "[source: .agents/memory/project/kuzu-drop.md]" in result.output
