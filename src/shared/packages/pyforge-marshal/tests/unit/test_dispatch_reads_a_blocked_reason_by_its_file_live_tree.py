"""A relaunch and the drain's plan read a ticket's ``blocked_reason`` by the name of its file (marshal Story 142.5).

Live half: the store holds the checkout's own ``tickets.py``, as in ``test_dispatch_runs_one_ticket.py``, whose store
and fakes these tests use. The other callers are held in ``test_land_gate_reads_markdown.py``.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import _init_git_repo
from test_dispatch_runs_one_ticket import (
    _REPO,
    _STEWARD,
    _SURFACE,
    FakeLanding,
    RecordingHarness,
    TreeVcs,
    _codes,
    _dispatch,
    _launched,
    _plan_text,
    _store,
)
from test_drain_reads_the_ticket_tree import ScriptProcess
from test_drain_reads_the_ticket_tree import _plan as _drain_plan

from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.core import dispatch as dispatch_core

pytestmark = pytest.mark.live_tree

_UNQUOTED = "waits on a ruling"
#: A blocked stop whose reason is a sentence without quotes: a result file's reader reads it, a plan's does not.
_UNQUOTED_STOP = _plan_text("blocked").replace("ticket: 1\n", f"ticket: 1\nblocked_reason: {_UNQUOTED}\n")


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "checkout"
    root.mkdir()
    _init_git_repo(root)
    monkeypatch.chdir(root)
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _STEWARD)
    _store(root)
    return root


@pytest.mark.parametrize(("kind", "said"), [("plan", None), ("result", _UNQUOTED)])
def test_a_relaunch_reads_the_reason_by_the_file_s_name(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, kind: str, said: str | None
) -> None:
    if kind == "plan":
        (story,) = planning_store.initiative_dir(checkout, _STEWARD).rglob("story-ready-one*.md")
        story.with_name(f"{story.stem}-plan.md").write_text(_plan_text("ready-for-dev"), encoding="utf-8")
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", FakeLanding())
    blocked = _launched(checkout, vcs, harness, process)
    assert blocked.name.endswith(f"-{kind}.md")
    blocked.write_text(_UNQUOTED_STOP, encoding="utf-8")

    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)

    assert _codes(attempt) == ["MRS-DISP-045"]
    assert attempt.data["blocked_reason"] == said
    assert f"(blocking condition: {said or 'not stated'})" in attempt.findings[-1].message


@pytest.mark.parametrize(("kind", "said"), [("plan", None), ("result", _UNQUOTED)])
def test_the_drain_plan_reads_the_reason_by_the_file_s_name(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], kind: str, said: str | None
) -> None:
    root = tmp_path / "checkout"
    root.mkdir()
    _init_git_repo(root)
    monkeypatch.chdir(root)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    entry = kit.Entry(1, "Ready one", v6_key="7-1-ready-one", story=_SURFACE)
    built = kit.build_store(
        root, [kit.Initiative("marshal"), kit.Initiative(_STEWARD, [kit.Epic(7, "Steward", [entry])])]
    )
    kit.install_tickets_script(root, _REPO)
    (root / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)
    (story,) = built.story_files.values()
    ticket_file = story.with_name(f"{story.stem}-{kind}.md")
    ticket_file.write_text(_plan_text("ready-for-dev"), encoding="utf-8")
    worktree = dispatch_core.dispatch_worktree_path(root, _STEWARD, "7.1")
    TreeVcs(root).add_worktree(root, worktree, "dispatch", base="origin/main")
    (worktree / ticket_file.relative_to(root)).write_text(_UNQUOTED_STOP, encoding="utf-8")

    _code, envelope = _drain_plan(root, ScriptProcess(), capsys)

    refusals = [f["message"] for f in envelope["findings"] if "MRS-DISP-045" in f["message"]]
    assert len(refusals) == 1, envelope["findings"]
    assert f"(blocking condition: {said or 'not stated'})" in refusals[0]
