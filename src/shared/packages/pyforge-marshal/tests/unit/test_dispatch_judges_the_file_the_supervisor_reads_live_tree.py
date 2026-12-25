"""The launch and the drain's plan judge the file the supervisor reads: the one the dispatch worktree's own ticket tree
joins to the ticket (marshal Story 142.6, MARSHL-CAP-314).

``tickets.py find`` names a ticket's file in the checkout, ``<stem>-result.md`` where it has none. A reused worktree may
hold another: the ``-plan.md`` of an earlier build, or a file with the name a Story had before it was renamed. No session
starts in a worktree whose tree cannot be read, two files for one ticket among the reasons. Live half: the store, the
checkout's own ``tickets.py`` and the fakes are those of ``test_dispatch_runs_one_ticket.py``.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest
from pyforge.core import planning_store
from test_dispatch_fleet import FakeVcs, _init_git_repo
from test_dispatch_runs_one_ticket import (
    _STEWARD,
    FakeLanding,
    RecordingHarness,
    TreeVcs,
    _codes,
    _dispatch,
    _drain,
    _plan_text,
    _store,
)
from test_drain_reads_the_ticket_tree import ScriptProcess
from test_drain_reads_the_ticket_tree import _plan as _drain_plan

from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.core import dispatch as dispatch_core

pytestmark = pytest.mark.live_tree

_REASON = "an earlier run stopped here"
#: A stop an earlier run left, as marshal commits it, and one in a file that also holds an older build's record.
_STOP = _plan_text("blocked", reason=_REASON)
_STOP_BELOW_A_RECORD = _STOP.replace("ticket: 1\n", f"ticket: 1\nbaseline_revision: '{'b' * 40}'\n").replace(
    "## Verification\n", "## Auto Run Result\n\nStatus: done\n\n## Verification\n"
)
_IN_PROGRESS = _plan_text("in-progress")
_NAMES = {"plan": "-plan.md", "result": "-result.md"}


class _Reused:
    """A checkout and the dispatch worktree an earlier run of steward 7.1 left, which the next dispatch reuses."""

    def __init__(self, root: Path, *, held: str | None = None) -> None:
        self.root = root
        (self.story,) = planning_store.initiative_dir(root, _STEWARD).rglob("story-ready-one.md")
        if held is not None:
            self._named(self.story, held).write_text(_plan_text("ready-for-dev"), encoding="utf-8")
        self.vcs, self.harness, self.process = TreeVcs(root), RecordingHarness(root), ScriptProcess()
        self.worktree = dispatch_core.dispatch_worktree_path(root, _STEWARD, "7.1")
        self.vcs.add_worktree(root, self.worktree, "dispatch", base="origin/main")

    @staticmethod
    def _named(story: Path, kind: str) -> Path:
        return story.with_name(f"{story.stem}{_NAMES[kind]}")

    def leave(self, **texts: str) -> dict[str, Path]:
        """Make the worktree's files for the ticket be these and no other, one text by its kind."""
        story = self.worktree / self.story.relative_to(self.root)
        files = {kind: self._named(story, kind) for kind in _NAMES}
        for kind, file in files.items():
            file.unlink(missing_ok=True)
            if kind in texts:
                file.write_text(texts[kind], encoding="utf-8")
        return files

    def rename(self) -> None:
        """Rename the Story's file in the checkout; the worktree keeps the old name."""
        self.story.rename(self.story.with_name("story-ready-one-renamed.md"))

    def dispatch(self):
        return _dispatch(self.root, "7.1", vcs=self.vcs, harness=self.harness, process=self.process)


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "checkout"
    root.mkdir()
    _init_git_repo(root)
    monkeypatch.chdir(root)
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _STEWARD)
    _store(root)
    return root


@pytest.fixture
def landing(monkeypatch: pytest.MonkeyPatch) -> FakeLanding:
    fake = FakeLanding()
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", fake)
    return fake


def _assert_refused_as_blocked(run: _Reused, landing: FakeLanding, file: Path) -> None:
    attempt = run.dispatch()
    assert _codes(attempt) == ["MRS-DISP-045"], attempt.findings
    assert run.harness.launches == [] and landing.calls == []
    assert (attempt.data["spec_path"], attempt.data["blocked_reason"]) == (str(file), _REASON)


_KINDS = pytest.mark.parametrize("kind", ["plan", "result"])


@pytest.mark.parametrize("stop", [_STOP, _STOP_BELOW_A_RECORD], ids=["stop", "stop-below-a-record"])
@pytest.mark.parametrize("held", [None, "plan", "result"], ids=["checkout-none", "checkout-plan", "checkout-result"])
@_KINDS
def test_no_session_starts_on_a_file_an_earlier_run_left_blocked(
    checkout: Path, landing: FakeLanding, held: str | None, kind: str, stop: str
) -> None:
    """A session that then wrote nothing would end on the earlier run's stop, and the supervisor would read it as its
    own."""
    run = _Reused(checkout, held=held)
    _assert_refused_as_blocked(run, landing, run.leave(**{kind: stop})[kind])


@_KINDS
def test_none_starts_when_the_story_was_renamed_since(checkout: Path, landing: FakeLanding, kind: str) -> None:
    run = _Reused(checkout)
    file = run.leave(**{kind: _STOP})[kind]
    run.rename()
    _assert_refused_as_blocked(run, landing, file)


@_KINDS
def test_the_drain_starts_none_either(checkout: Path, landing: FakeLanding, kind: str) -> None:
    run = _Reused(checkout)
    run.leave(**{kind: _STOP})
    run.rename()
    _drain(checkout, 1, vcs=run.vcs, harness=run.harness, process=run.process)
    assert run.harness.launches == [] and landing.calls == []


@pytest.mark.parametrize("renamed", [False, True], ids=["same-name", "renamed"])
@_KINDS
def test_the_drain_s_plan_announces_the_refusal(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], kind: str, renamed: bool
) -> None:
    run = _Reused(checkout)
    run.leave(**{kind: _STOP})
    if renamed:
        run.rename()
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT")

    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)

    refusals = [f["message"] for f in envelope["findings"] if "MRS-DISP-045" in f["message"]]
    assert len(refusals) == 1 and f"(blocking condition: {_REASON})" in refusals[0], envelope["findings"]


def test_the_drain_s_plan_lands_a_build_the_worktree_holds_finished(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """The land gate dates the lines of the same file."""
    run = _Reused(checkout)
    plan = run.leave(plan=_plan_text("built"))["plan"]
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT")
    dated: list[object] = []

    def _blame(_self: object, *, path: str, **_kwargs: object) -> dict[int, tuple[str, int]]:
        dated.append(path)
        return {}

    monkeypatch.setattr(FakeVcs, "line_blame_facts", _blame)

    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)

    (station,) = envelope["data"]["stations"]
    assert station["land_only"] == ["7.1"], station
    assert dated == [str(plan.relative_to(run.worktree))]


def test_another_ticket_s_blocked_file_refuses_nothing(checkout: Path, landing: FakeLanding) -> None:
    """The ticket has no file of its own, so its neighbour's is the only one the tree joins."""
    run = _Reused(checkout)
    plan = run.leave()["plan"]
    plan.with_name("story-after-the-first-plan.md").write_text(_STOP.replace("ticket: 1", "ticket: 2"), "utf-8")
    attempt = run.dispatch()
    assert (_codes(attempt), len(run.harness.launches)) == ([], 1)


# -- a worktree whose ticket tree cannot be read, where the supervisor would read no file ----------------------------


def _two_files(*, blocked: str | None, named: str = "1", rename: str | None = None) -> Callable[[_Reused], None]:
    """A plan and a result file for the one ticket, ``blocked`` the kind that reads so and names the ticket as
    ``named``; the checkout renames the Story's file or its epic's folder where ``rename`` says so."""

    def _make(run: _Reused) -> None:
        texts = {"plan": _IN_PROGRESS, "result": _IN_PROGRESS}
        if blocked is not None:
            texts[blocked] = _STOP.replace("ticket: 1", f"ticket: {named}")
        run.leave(**texts)
        if rename == "story":
            run.rename()
        elif rename == "epic":
            epic = run.story.parent.parent
            moved = epic.rename(epic.with_name(f"{epic.name}-renamed"))
            (moved / f"{epic.name}.md").rename(moved / f"{moved.name}.md")
            breakdown = moved.parent / "tickets.toml"
            text = breakdown.read_text(encoding="utf-8")
            assert text.count(f'"{epic.name}"') == 1
            breakdown.write_text(text.replace(f'"{epic.name}"', f'"{moved.name}"'), encoding="utf-8")

    return _make


def _beside(make: Callable[[Path], object], *, name: str, epic: str | None = None) -> Callable[[_Reused], None]:
    """A build in progress, and ``name`` made by ``make`` in the ticket's folder or in that of another ``epic``."""

    def _make(run: _Reused) -> None:
        folder = run.leave(plan=_IN_PROGRESS)["plan"].parent
        if epic is not None:
            other = folder.parent.parent / epic
            folder = other / "tickets"
            folder.mkdir(parents=True)
            (other / f"{epic}.md").write_text("---\ntype: epic\n---\n", encoding="utf-8")
        make(folder / name)

    return _make


def _not_utf_8(file: Path) -> None:
    file.write_bytes(b"---\nticket: 9\n---\n\xe2\x80")


_BOTH = "are both plans for ticket"
_unreadable = pytest.mark.parametrize(
    ("make", "words"),
    [
        pytest.param(_two_files(blocked=None), _BOTH, id="two-files"),
        pytest.param(_two_files(blocked="plan"), _BOTH, id="two-files-one-blocked"),
        pytest.param(_two_files(blocked="plan", named="story-ready-one"), _BOTH, id="two-files-by-the-story-s-name"),
        pytest.param(
            _two_files(blocked="result", named="story-ready-one", rename="story"), _BOTH, id="two-files-story-renamed"
        ),
        pytest.param(_two_files(blocked="plan", rename="epic"), _BOTH, id="two-files-epic-renamed"),
        pytest.param(_beside(_not_utf_8, name="story-stray.md"), "can't decode byte", id="not-utf-8"),
        pytest.param(_beside(Path.mkdir, name="story-stray.md"), "Is a directory", id="a-folder"),
        pytest.param(
            _beside(lambda file: file.symlink_to("nowhere"), name="story-stray.md"),
            "No such file or directory",
            id="a-dangling-link",
        ),
        pytest.param(
            _beside(lambda file: file.write_text("not [ toml\n", "utf-8"), name="tickets.toml"),
            "tickets.toml: ",
            id="a-broken-breakdown",
        ),
        pytest.param(
            _beside(_not_utf_8, name="story-stray.md", epic="epic-other"), "can't decode byte", id="under-another-epic"
        ),
    ],
)


@_unreadable
def test_no_session_starts_in_a_worktree_whose_ticket_tree_cannot_be_read(
    checkout: Path, landing: FakeLanding, make: Callable[[_Reused], None], words: str
) -> None:
    run = _Reused(checkout)
    make(run)

    attempt = run.dispatch()

    assert _codes(attempt) == ["MRS-DISP-005"], attempt.findings
    assert str(run.worktree) in attempt.findings[-1].message and words in attempt.findings[-1].message
    assert run.harness.launches == [] and landing.calls == []


@_unreadable
def test_the_drain_s_plan_announces_that_refusal_too(
    checkout: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    make: Callable[[_Reused], None],
    words: str,
) -> None:
    run = _Reused(checkout)
    make(run)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT")

    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)

    refusals = [f["message"] for f in envelope["findings"] if "MRS-DISP-005" in f["message"]]
    assert len(refusals) == 1 and words in refusals[0], envelope["findings"]
    assert envelope["data"]["stations"][0]["land_only"] == []


# -- what the launch reads from the file, besides `blocked` ----------------------------------------------------------


def test_the_prompt_names_the_file_the_worktree_holds(checkout: Path) -> None:
    run = _Reused(checkout)
    plan = run.leave(plan=_IN_PROGRESS)["plan"]

    attempt = run.dispatch()

    assert _codes(attempt) == []
    (launch,) = run.harness.launches
    assert launch["spec_path"] == plan and f"Plan (physical path): {plan}\n" in launch["prompt"]


def test_a_build_the_worktree_holds_finished_is_landed(checkout: Path, landing: FakeLanding) -> None:
    """Read as a ticket with no file yet, it was built a second time."""
    run = _Reused(checkout)
    run.leave(plan=_plan_text("built"))

    attempt = run.dispatch()

    assert _codes(attempt) == [] and attempt.data.get("harness_done_land_only") is True
    assert (len(landing.calls), run.harness.launches) == (1, [])


def test_its_follow_up_flag_asks_for_exactly_one_more_review(checkout: Path, landing: FakeLanding) -> None:
    run = _Reused(checkout)
    run.leave(plan=_plan_text("built", followup="true"))

    attempt = run.dispatch()

    assert (len(run.harness.launches), landing.calls) == (1, [])
    journal = dispatch_core.dispatch_run_dir(checkout, _STEWARD, str(attempt.data["run_id"])) / "journal.jsonl"
    launch = json.loads(journal.read_text(encoding="utf-8").splitlines()[0])
    assert launch["payload"][dispatch_core.TICKET_FOLLOWUP_PASS_PAYLOAD_KEY] is True

    run.dispatch()
    assert (len(run.harness.launches), len(landing.calls)) == (1, 1)
