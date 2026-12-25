"""Marshal reads how a build ended from the file a BMAD v7.3.0 build writes (marshal Story 142.1, MARSHL-CAP-314).

``bmad-agent-dev`` writes neither ``## Auto Run Result`` nor ``## Review Triage Log``. Its result file says a build
stopped with ``status: blocked`` and ``blocked_reason``, names the review level that ran in ``review``, and records
the review under ``## Review``. Where a Story has an earlier build's ``-plan.md``, the build writes the same keys into
that plan (marshal Story 142.6). Two readings follow: the supervisor's of a session that exited blocked with nothing
committed, and the land gate's of a review. v7.3.0 defines no verdict words, so a verdict is one exact line, ``Verdict:
PASS`` or ``Verdict: FAIL``, which ``_bmad/custom/bmad-agent-dev.toml`` tells a build to end its review section with.
The line that ends the last review section decides, and a line that only looks like a verdict refuses the file. Both
hold for a file with the ``review`` key. The tests that hold the reading of a plan an earlier build wrote are
``test_dispatch_supervisor_blocked_halt.py``, ``test_dispatch_land_only_spec_gate_89_1.py`` and, on five plans of the
store, ``test_land_gate_reads_earlier_plans_live_tree.py``.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_land_only_spec_gate_89_1 import _blame_facts, _git_commit_at, _git_run, _init_spec_repo
from test_dispatch_supervisor_main_loop import (
    _RUN_ID,
    _SESSION_PID,
    _SLUG,
    _STORY_KEY,
    _TEMPLATE,
    FakeProcess,
    FakePublisher,
    _FakeClock,
    _launch_line,
    _real_git_dispatch_worktree,
    _run_dir,
    _seed_journal,
    clock,  # noqa: F401
)

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.adapters.vcs_git import GitVcs, VcsCommandError
from pyforge.marshal.core import deferred_work
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core.dispatch_completion import DispatchGitFacts, DispatchSessionVerdict
from pyforge.marshal.core.dispatch_harness_done import (
    LandOnlySpecGateVerdict,
    LineBlameFact,
    evaluate_land_only_spec_gate,
    land_only_spec_refusal_message,
    parse_blocking_condition,
    plan_followup_review_requested,
)
from pyforge.marshal.core.identity import normalize
from pyforge.marshal.dispatch_supervisor import __main__ as supervisor_main

_REASON = "the ticket contradicts the code: which of the two is right?"
#: A path named as a result file is, for the reader of a blocked reason.
_RESULT_PATH = Path("story-halt-result.md")


def _result_file(
    status: str,
    *,
    body: str = "",
    baseline: str | None = "a" * 40,
    reason: str | None = None,
    review: str | None = "medium",
) -> str:
    """A result file with the keys v7.3.0 writes (``.agents/skills/bmad-agent-dev/references/finalize.md``, its
    frontmatter block) and, on a blocked stop, the two ``tickets.py mark --blocked`` adds."""
    lines = ["---", 'title: "Halt"', "ticket: 11", f"status: {status}"]
    if reason is not None:
        lines += ['blocked_at: "2026-12-24"', f"blocked_reason: {json.dumps(reason)}"]
    lines.append("interactive: false")
    if review is not None:
        lines.append(f'review: "{review}"')
    if baseline is not None:
        lines.append(f'baseline_revision: "{baseline}"')
    return "\n".join([*lines, "---", "", body])


_PROOF = (
    "## Verification & AC Proof\n\n"
    "| ID | Implementation (file:line) | Executed Test / Command | Observed Result |\n"
    "| --- | --- | --- | --- |\n"
    "| REQ-1 | `src/x.py:1` | `pytest` | FAIL before the change, PASS after |\n\n"
)


# -- a build that stopped blocked ----------------------------------------------------------------------------------


def _git_out(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


class _BlockedRun:
    """A dispatched ticket's worktree in real git, at the moment its session has exited: the session left a v7.3.0
    result file and committed nothing."""

    def __init__(self, tmp_path: Path) -> None:
        self.repo_root, self.worktree, self.branch = _real_git_dispatch_worktree(tmp_path, "src/x.py")
        entry = kit.Entry(11, "Halt", story={"surface": ["src/**"], "difficulty": "low"})
        store = [kit.Initiative("marshal", [kit.Epic(51, "Epic", [entry])])]
        kit.build_store(self.repo_root, store)
        (story_file,) = kit.build_store(self.worktree, store).story_files.values()
        self.result = story_file.with_name(f"{story_file.stem}-result.md")
        self.plan = story_file.with_name(f"{story_file.stem}-plan.md")
        _git_run(self.worktree, "add", "-A")
        _git_run(self.worktree, "commit", "-qm", "the ticket store")
        self.baseline = _git_out(self.worktree, "rev-parse", "HEAD")
        self.run_dir = _run_dir(self.repo_root)
        _seed_journal(self.run_dir, (_launch_line(),))

    def supervise(self, vcs: GitVcs | None = None) -> str:
        """Run the supervisor over the exited session; the verdict the run completes with."""
        publisher = FakePublisher()
        code = supervisor_main.run_dispatch_supervisor(
            repo_root=self.repo_root,
            slug=_SLUG,
            run_id=_RUN_ID,
            session_pid=_SESSION_PID,
            worktree=self.worktree,
            story_key=_STORY_KEY,
            baseline_head_sha=self.baseline,
            merge_subject_template=_TEMPLATE,
            fs=LocalFs(),
            vcs=vcs if vcs is not None else GitVcs(),
            process=FakeProcess(alive=False),
            publisher=publisher,
        )
        assert code == 0
        ((_handle, verdict, _payload),) = publisher.completions
        return verdict

    def journaled(self, kind: str) -> list[dict]:
        """The outcome payloads of ``kind`` in the run's journal."""
        entries = [json.loads(line) for line in (self.run_dir / "journal.jsonl").read_text("utf-8").splitlines()]
        return [entry["payload"] for entry in entries if entry["kind"] == kind and entry["phase"] == "outcome"]


#: What an earlier build's file holds, which v7.3.0 does not write.
_RECORD = "## Auto Run Result\n\nStatus: done\n\nAn earlier build wrote this.\n"
_KINDS = pytest.mark.parametrize("kind", ["result", "plan"])
_FINALIZE = pytest.mark.parametrize("finalize", [True, False], ids=["finalize-on", "finalize-off"])


@_KINDS
@_FINALIZE
@pytest.mark.parametrize("edits", [True, False], ids=["edits-kept", "no-edits"])
def test_a_v7_3_0_build_that_stops_blocked_with_no_commit_is_read_as_blocked(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    clock: _FakeClock,  # noqa: F811
    edits: bool,
    finalize: bool,
    kind: str,
) -> None:
    """The build keeps its edits on a blocked stop (v7.3.0's ``references/review-gate.md``) or stops before it made
    any. With the finalize switch on, as shipped, the supervisor commits the leftover before it reads the stop. The
    build writes the stop into the Story's plan where it has one (marshal Story 142.6)."""
    monkeypatch.setattr(supervisor_main, "supervisor_shell_finalize_enabled", lambda: finalize)
    run = _BlockedRun(tmp_path)
    file = {"result": run.result, "plan": run.plan}[kind]
    file.write_text(_result_file("blocked", reason=_REASON, baseline=run.baseline, body=_PROOF), "utf-8")
    if edits:
        (run.worktree / "src/x.py").write_text("half a change\n", encoding="utf-8")

    assert run.supervise() == DispatchSessionVerdict.BLOCKED.value

    (blocked,) = run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED)
    assert blocked["reason"] == _REASON
    (completion,) = run.journaled(dispatch_core.KIND_DISPATCH_COMPLETION)
    assert (completion["verdict"], completion["stop_reason"]) == (DispatchSessionVerdict.BLOCKED.value, None)
    committed = _git_out(run.worktree, "show", f"HEAD:{file.relative_to(run.worktree).as_posix()}")
    assert "status: blocked" in committed


@_KINDS
@_FINALIZE
@pytest.mark.parametrize("baseline", ["b" * 40, None], ids=["the-earlier-build-s-baseline", "no-baseline"])
def test_a_stop_written_into_a_file_that_holds_an_earlier_build_s_record_is_read_as_blocked(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    clock: _FakeClock,  # noqa: F811
    baseline: str | None,
    finalize: bool,
    kind: str,
) -> None:
    """A follow-up review of a Story an earlier build finished writes its stop below that build's ``## Auto Run
    Result``, and keeps its ``baseline_revision``."""
    monkeypatch.setattr(supervisor_main, "supervisor_shell_finalize_enabled", lambda: finalize)
    run = _BlockedRun(tmp_path)
    text = _result_file("blocked", reason=_REASON, baseline=baseline, body=_RECORD)
    {"result": run.result, "plan": run.plan}[kind].write_text(text, "utf-8")

    assert run.supervise() == DispatchSessionVerdict.BLOCKED.value
    assert [blocked["reason"] for blocked in run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED)] == [_REASON]


@_KINDS
@_FINALIZE
@pytest.mark.parametrize(
    "written",
    ["waits on a ruling", "|\n  waits on\n  a ruling", ">-\n  waits on\n  a ruling"],
    ids=["sentence", "literal-block", "folded-block"],
)
def test_the_journal_gives_the_reason_of_either_file_in_each_form_without_quotes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    clock: _FakeClock,  # noqa: F811
    written: str,
    finalize: bool,
    kind: str,
) -> None:
    monkeypatch.setattr(supervisor_main, "supervisor_shell_finalize_enabled", lambda: finalize)
    run = _BlockedRun(tmp_path)
    text = _result_file("blocked", reason="x", baseline=run.baseline)
    text = text.replace('blocked_reason: "x"', f"blocked_reason: {written}")
    {"result": run.result, "plan": run.plan}[kind].write_text(text, "utf-8")

    assert run.supervise() == DispatchSessionVerdict.BLOCKED.value
    journaled = [blocked["reason"] for blocked in run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED)]
    assert journaled == ["waits on a ruling"]


def test_the_plan_of_an_earlier_build_that_stopped_blocked_is_read_as_blocked_too(
    tmp_path: Path,
    clock: _FakeClock,  # noqa: F811
) -> None:
    """MARSHL-CAP-258's own case, a plan with ``## Auto Run Result`` and this run's baseline, against real git: the
    finalize sequence commits the plan first, and the run completed as stopped from outside."""
    run = _BlockedRun(tmp_path)
    text = _result_file("blocked", baseline=run.baseline, review=None, body="## Auto Run Result\n\nStatus: blocked\n")
    run.plan.write_text(text.replace("status: blocked", f"status: blocked\nblocking_condition: '{_REASON}'"), "utf-8")

    assert run.supervise() == DispatchSessionVerdict.BLOCKED.value
    (blocked,) = run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED)
    assert blocked["reason"] == _REASON


def test_a_blocked_stop_whose_push_failed_is_still_read_as_blocked(
    tmp_path: Path,
    clock: _FakeClock,  # noqa: F811
) -> None:
    """The finalize sequence committed the result file and stopped at the push, before its own reading of the stop."""

    class _NoPush(GitVcs):
        def push(self, repo_root: Path, branch: str) -> None:
            raise VcsCommandError("git push failed (test double)")

    run = _BlockedRun(tmp_path)
    run.result.write_text(_result_file("blocked", reason=_REASON, baseline=run.baseline), "utf-8")

    assert run.supervise(_NoPush()) == DispatchSessionVerdict.BLOCKED.value

    (blocked,) = run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED)
    assert blocked["reason"] == _REASON


def test_a_blocked_stop_marshal_cannot_commit_is_no_blocked_run(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    clock: _FakeClock,  # noqa: F811
) -> None:
    """The worktree's state cannot be read, so nothing shows that the branch holds the blocked file. The run is not
    journaled as blocked on a file that would be lost with the worktree."""

    class _NoStatus(GitVcs):
        def status_porcelain_z_records(self, worktree_path: Path) -> object:
            raise VcsCommandError("git status failed (test double)")

    monkeypatch.setattr(supervisor_main, "supervisor_shell_finalize_enabled", lambda: False)
    run = _BlockedRun(tmp_path)
    run.result.write_text(_result_file("blocked", reason=_REASON, baseline=run.baseline), "utf-8")

    assert run.supervise(_NoStatus()) == DispatchSessionVerdict.STOPPED_EXTERNALLY.value
    assert run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED) == []


def test_a_session_ended_from_outside_leaves_an_unblocked_result_and_reads_so(
    tmp_path: Path,
    clock: _FakeClock,  # noqa: F811
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(supervisor_main, "supervisor_shell_finalize_enabled", lambda: False)
    run = _BlockedRun(tmp_path)
    run.result.write_text(_result_file("in-progress", baseline=run.baseline), "utf-8")

    assert run.supervise() == DispatchSessionVerdict.STOPPED_EXTERNALLY.value
    assert run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED) == []


def _halt_reason(
    tmp_path: Path, text: str, *, run_baseline: str = "a" * 40, kind: str = "result"
) -> tuple[str | None, bool]:
    """The supervisor's reading of ``text`` as the ticket's ``-result.md``, or as its ``-plan.md``."""
    entry = kit.Entry(1, "One", story={"surface": ["src/**"], "difficulty": "low"})
    store = [kit.Initiative("marshal", [kit.Epic(7, "Epic", [entry])])]
    kit.build_store(tmp_path / "checkout", store)
    worktree = tmp_path / "worktree"
    (story_file,) = kit.build_store(worktree, store).story_files.values()
    story_file.with_name(f"{story_file.stem}-{kind}.md").write_text(text.replace("ticket: 11", "ticket: 1"), "utf-8")
    return supervisor_main._blocked_halt_reason(
        fs=LocalFs(),
        repo_root=tmp_path / "checkout",
        slug=_SLUG,
        story_key="7.1",
        worktree=worktree,
        git_facts=DispatchGitFacts(
            baseline_head_sha=run_baseline,
            current_head_sha=run_baseline,
            changed_paths=(),
            branch_merged=False,
            story_merged_on_main=False,
        ),
    )


@pytest.mark.parametrize(
    "baseline",
    ["a" * 40, "b" * 40, None],
    ids=["this-run-s-baseline", "the-first-run-s-baseline", "no-baseline-yet"],
)
@pytest.mark.parametrize("body", ["", _RECORD], ids=["no-record", "an-earlier-build-s-record"])
@_KINDS
def test_a_blocked_reason_is_this_run_s_whatever_baseline_its_file_names(
    tmp_path: Path, baseline: str | None, kind: str, body: str
) -> None:
    """v7.3.0 keeps the first run's ``baseline_revision`` when a build resumes (``references/build.md``, section 2),
    and a build that stops before it records one writes none. The launch reads the same file and starts no session
    while it reads ``blocked`` (``test_dispatch_judges_the_file_the_supervisor_reads_live_tree.py``), so a blocked one
    was written during the run that ends on it."""
    text = _result_file("blocked", reason=_REASON, baseline=baseline, body=body)
    assert _halt_reason(tmp_path, text, kind=kind) == (_REASON, False)


@pytest.mark.parametrize(
    ("written", "read"),
    [
        ("needs a ruling on X # now", "needs a ruling on X"),
        ("the ticket contradicts the code: which is right?", "the ticket contradicts the code: which is right?"),
        (
            "|\n  the ticket contradicts the code:\n  which is right?",
            "the ticket contradicts the code: which is right?",
        ),
        (">-\n  the ticket contradicts\n  the code\n\n  twice", "the ticket contradicts the code twice"),
        ("\n  the ticket contradicts the code", "the ticket contradicts the code"),
        ("the ticket contradicts\n  the code", "the ticket contradicts the code"),
        ("42", "42"),
    ],
    ids=["comment", "colon", "literal-block", "folded-block", "next-line", "two-lines", "number"],
)
def test_a_reason_is_read_in_each_form_a_session_may_write_it(tmp_path: Path, written: str, read: str) -> None:
    text = _result_file("blocked", reason="x").replace('blocked_reason: "x"', f"blocked_reason: {written}")
    assert parse_blocking_condition(text, path=_RESULT_PATH) == read
    assert _halt_reason(tmp_path, text) == (read, False)


@pytest.mark.parametrize("line", ["", "blocked_reason:\n", 'blocked_reason: ""\n'])
def test_a_blocked_status_with_no_reason_is_no_signal(tmp_path: Path, line: str) -> None:
    """The rule Story 51.11 set for a bare ``status: blocked``: it does not say that a build wrote it."""
    text = _result_file("blocked").replace("interactive: false\n", f"{line}interactive: false\n")
    assert _halt_reason(tmp_path, text) == (None, False)


@pytest.mark.parametrize("null", ["null", "Null", "NULL", "~", "null # not stated"])
def test_yaml_s_null_is_no_reason(tmp_path: Path, null: str) -> None:
    text = _result_file("blocked", reason="x").replace('blocked_reason: "x"', f"blocked_reason: {null}")
    assert parse_blocking_condition(text, path=_RESULT_PATH) is None
    assert _halt_reason(tmp_path, text) == (None, False)


@pytest.mark.parametrize(
    ("baseline", "read"),
    [
        ("a" * 40, ("harness halted on its own tracked spec's status: blocked", False)),
        ("b" * 40, (None, True)),
        (None, (None, False)),
    ],
    ids=["this-run-s-baseline", "another-run-s-baseline", "no-baseline"],
)
@pytest.mark.parametrize("line", ["", "blocked_reason:\n", "blocked_reason: null\n"], ids=["no-key", "empty", "null"])
@_KINDS
def test_a_file_with_auto_run_result_and_no_blocked_reason_is_read_by_its_baseline(
    tmp_path: Path, kind: str, line: str, baseline: str | None, read: tuple[str | None, bool]
) -> None:
    """The rule Story 51.11 set for the record of an earlier build, in either file."""
    text = _result_file("blocked", baseline=baseline, review=None, body="## Auto Run Result\n\nStatus: blocked\n")
    text = text.replace("interactive: false\n", f"{line}interactive: false\n")
    assert _halt_reason(tmp_path, text, kind=kind) == read


@pytest.mark.parametrize(
    "keys",
    [
        "",
        'review: "medium"\n',
        'blocking_condition: "an earlier key"\n',
        'x:\n  blocked_reason: "nested"\n',
        "blocked_reason:\n",
    ],
    ids=["no-key", "review-and-no-reason", "blocking-condition", "nested", "empty"],
)
def test_a_blocked_plan_with_no_blocked_reason_and_no_auto_run_result_is_no_signal(tmp_path: Path, keys: str) -> None:
    """Such a plan read so before marshal Story 142.6 too: nothing in it says that a build wrote the status."""
    text = _result_file("blocked", review=None).replace("interactive: false\n", f"{keys}interactive: false\n")
    assert _halt_reason(tmp_path, text, kind="plan") == (None, False)


# -- a review's verdict --------------------------------------------------------------------------------------------

_PASS = "- Verdict: PASS"
_FAIL = "- Verdict: FAIL"
_FAILED = "## Review: Verdict: FAIL"


def _rounds(*rounds: str, head: str | None = None, status: str = "built") -> LandOnlySpecGateVerdict:
    """The gate's verdict on a file whose body is ``rounds``, each appended by a later commit than the one before."""
    text = _result_file("built") if head is None else head
    fact = LineBlameFact(commit="0a" * 20, committer_time=0)
    blame = dict.fromkeys(range(1, text.count("\n") + 2), fact)
    for number, added in enumerate(rounds, start=1):
        first = text.count("\n") + 1
        text += added + "\n"
        fact = LineBlameFact(commit=str(number) * 40, committer_time=number * 100)
        blame.update(dict.fromkeys(range(first, text.count("\n") + 2), fact))
    return evaluate_land_only_spec_gate(spec_text=text, spec_status=status, blame=blame)


def _assert_no_verdict(verdict: LandOnlySpecGateVerdict, stands: str | None = None) -> None:
    """The gate refused the file because no verdict line ends its last review section, and says which line is missing
    and what ``stands`` in its place."""
    assert not verdict.permitted, verdict
    assert (verdict.failed_heading, verdict.malformed_verdict, verdict.unevaluable) == (None, None, False)
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert "`Verdict: PASS`" in message and "`Verdict: FAIL`" in message
    assert stands is None or stands in message, message
    assert verdict.refusal_code == "MRS-DISP-074"


def _assert_malformed(verdict: LandOnlySpecGateVerdict, line: str) -> None:
    """The gate refused the file because ``line`` begins as a verdict and is neither form, and quotes it."""
    assert not verdict.permitted
    assert (verdict.failed_heading, verdict.unevaluable) == (None, False)
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert repr(line.strip()) in message and "`Verdict: PASS`" in message and "`Verdict: FAIL`" in message
    assert verdict.refusal_code == "MRS-DISP-074"


def _assert_stray(verdict: LandOnlySpecGateVerdict, line: str) -> None:
    """The gate refused the file because ``line``, a verdict or one that looks like it, stands below the last review
    section (marshal Story 142.5)."""
    assert not verdict.permitted, verdict
    assert (verdict.failed_heading, verdict.malformed_verdict, verdict.unevaluable) == (None, None, False)
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert f"the line {line.strip()!r} stands below the last review section, in no review section" in message, message
    assert "take the line below the last review section away" in message
    assert verdict.refusal_code == "MRS-DISP-074"


def _assert_failed(verdict: LandOnlySpecGateVerdict, entry: str = _FAILED) -> None:
    assert not verdict.permitted
    assert verdict.failed_heading == entry
    assert entry in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert verdict.refusal_code == "MRS-DISP-063"


@pytest.mark.parametrize(
    "line",
    [
        "Verdict: PASS",
        "- Verdict: PASS",
        "* Verdict: PASS",
        "**Verdict: PASS**",
        "- **Verdict: PASS**",
        "* **Verdict: PASS**",
        "- Verdict: PASS  ",
        "- Verdict: PASS\t",
        "- Verdict: PASS\r",
    ],
)
def test_the_exact_line_is_a_verdict(line: str) -> None:
    """The line, an optional list marker and optional bold around it. Blanks after it show in no rendering."""
    assert _rounds(f"## Review\n\n- Level: medium, two reviewers\n{line}").permitted
    _assert_failed(_rounds(f"## Review\n\n- Level: medium, two reviewers\n{line.replace('PASS', 'FAIL')}"))


#: The lines the Story's review probed the first build with (``probe_lines.py``). That build read a verdict out of the
#: prose, wrong in both directions; no line here is one. Those that begin as a verdict line does refuse the file.
_PROBED = (
    # A failing review in other words.
    "- Verdict: CHANGES_REQUESTED",
    "- Verdict: REQUEST_CHANGES",
    "- Verdict: request-changes",
    "- Verdict: NEEDS_WORK",
    "- Verdict: changes-requested",
    "- Verdict: NO-GO",
    "- Verdict: no-go",
    "- Verdict: No, do not land this",
    "- Verdict: No. Two blockers stand.",
    "- Verdict: none of the two confirmed defects is fixed",
    "- Verdict: zero of three acceptance criteria are met",
    "- Verdict: BLOCK",
    "- Verdict: block, one blocker",
    "- Verdict: declined",
    "- Verdict: unapproved",
    "- Verdict: unresolved, two blockers",
    "- Verdict: must fix two defects before landing",
    "- Verdict: requires changes",
    "- Verdict: 2 blockers, 1 major",
    "- Verdict: one blocker open",
    "- Verdict - failed",
    "- Verdict = failed",
    "- **Verdict** failed",
    "- The verdict is that it fails",
    "- Verdict: approve with changes required before merge",
    "- Verdict: approved? no",
    "- Verdict: cannot pass",
    "- Verdict: does not pass",
    "- Verdict: unsatisfactory",
    "- Failed: two confirmed defects are open",
    "- Result: failed",
    "- Review failed: two defects open",
    "- Fail",
    "- Fail: two defects open",
    # A passing review in other words, and a record that only names one of the two words.
    "- Verdict: PASS (the first round said FAIL)",
    "- Verdict: PASS. Round 1: FAIL, all fixed.",
    "- Verdict: 3 findings fixed, 1 rejected; pass",
    "- Verdict: clean; 1 finding rejected",
    "- Verdict: defects not found; pass",
    "- Verdict: pass, nothing blocked",
    "- Verdict: passed; no test is failing",
    "- Verdict: all confirmed defects fixed, none failed",
    "| Level | Verdict | Coverage gaps | Rejected findings |",
    "| Reviewer | Verdict | Findings not fixed |",
    "- Rejected: the `FAIL` constant is unused, it is the enum member",
    "- Rejected: the reviewer read `FAILED` as a status, it is a log line",
    "- Rejected: `test_x` asserts the FAIL path by design",
    "- Verdict: PASS; the FAIL branch of the gate is covered",
    "- Rejected finding (not a bug): PASS/FAIL words are case sensitive by design",
    # A builder's answer, which clears no failed review.
    "- Tests: PASS",
    "- pytest: PASS",
    "- Lint and types: PASS.",
    "- Both suites (PASS) after the edits.",
    "- In answer: fixed. PASS is expected on the next review.",
    "| pytest | PASS |",
    "- PASS criteria are not yet met",
    "- Re-run of the suite — PASS",
    "- Fixed the two findings - PASS on the new test",
    "- Verdict disputed: none of the findings reproduce",
    "- Response to the verdict: no change made",
    "- Note on the verdict: clear misreading",
)
_MALFORMED = [line for line in _PROBED if line.startswith("- Verdict:")]
_PROSE = [line for line in _PROBED if line not in _MALFORMED]


@pytest.mark.parametrize("line", _PROSE)
def test_prose_is_no_verdict_and_takes_away_the_one_above_it(line: str) -> None:
    """The line that ends the section decides. Prose above the verdict line changes nothing."""
    for above in ("", _PASS, _FAIL):
        _assert_no_verdict(_rounds(f"## Review\n\n{above}", line), f"ends with the line {line!r}")
    assert _rounds(f"## Review\n\n{line}\n{_PASS}").permitted
    _assert_failed(_rounds(f"## Review\n\n{line}\n{_FAIL}"))


@pytest.mark.parametrize(
    ("added", "code"),
    [
        ("- verdict: FAIL", "MRS-DISP-074"),
        ("- **Verdict**: FAIL", "MRS-DISP-074"),
        ("- Verdict : FAIL", "MRS-DISP-074"),
        ("  - Verdict: FAIL", "MRS-DISP-074"),
        ("1. Verdict: FAIL", "MRS-DISP-063"),
        ("> Verdict: FAIL", "MRS-DISP-074"),
        ("- Failed: two defects are open", "MRS-DISP-074"),
        ("## Reviews\n\n- Verdict: FAIL", "MRS-DISP-063"),
        ("## Rereview\n\n- Verdict: FAIL", "MRS-DISP-063"),
    ],
    ids=["lower-case", "bold-word", "blank-colon", "indented", "numbered", "quoted", "prose", "Reviews", "Rereview"],
)
def test_a_failed_review_written_after_a_passing_one_does_not_land(added: str, code: str) -> None:
    """The nine forms the gate still let through when any later line but an exact ``FAIL`` left a pass standing."""
    verdict = _rounds(f"## Review\n\n{_PASS}", added)
    assert (verdict.permitted, verdict.refusal_code) == (False, code)


_LOOKS_LIKE_A_VERDICT = (
    *_MALFORMED,
    "- Verdict: FAIL, two defects",
    "Verdict: PASS, on the second round",
    "* Verdict: PASS | FAIL",
    "- Verdict: pass",
    "- Verdict: Fail",
    "- Verdict:PASS",
    "- Verdict:  PASS",
    "- Verdict: PASS.",
    "- Verdict: PASSED",
    "- **Verdict:** PASS",
    "- **Verdict: PASS",
    "**Verdict: PASS** on both rounds",
    "- Verdict: PASS**",
    "- Verdict: `PASS`",
    "Verdict:",
    "- Verdict:",
    "- **Verdict:**",
    "- Verdict: ",
    # The word in another case, with other marks around it, or away from the start of the line.
    "- verdict: PASS",
    "- VERDICT: PASS",
    "- Verdict : PASS",
    "- **Verdict**: PASS",
    "- **Verdict** : PASS",
    "- *Verdict*: PASS",
    "_Verdict: PASS_",
    "- __Verdict: PASS__",
    "-  Verdict: PASS",
    "-\tVerdict: PASS",
    "  - Verdict: PASS",
    "> Verdict: PASS",
    "> - **Verdict:** PASS",
    "- > Verdict: PASS",
)


@pytest.mark.parametrize("line", _LOOKS_LIKE_A_VERDICT)
def test_a_line_that_only_looks_like_a_verdict_refuses_wherever_it_stands(line: str) -> None:
    """Its first word is ``verdict``, in any case, and a colon follows. An exact line below it clears nothing."""
    for exact in (_PASS, _FAIL):
        _assert_malformed(_rounds(f"## Review\n\n{exact}", line), line)
        _assert_malformed(_rounds(f"## Review\n\n{line}", exact), line)
        _assert_malformed(_rounds(f"## Review\n\n{line}", f"## Re-review\n\n{exact}"), line)
    _assert_malformed(_rounds(f"## Review\n\n{line}"), line)


def test_the_last_malformed_line_is_the_one_quoted() -> None:
    _assert_malformed(
        _rounds("## Review\n\n- Verdict: pass\n- Verdict: FAIL, one defect"), "- Verdict: FAIL, one defect"
    )


@pytest.mark.parametrize(
    "line",
    [
        "- `Verdict: PASS`",
        "| Verdict: PASS |",
        "- Second reviewer, Verdict: PASS",
        "- Verdicts: PASS and PASS",
        "- The verdict: PASS",
        "- 2 of 2 say Verdict: PASS",
    ],
)
def test_a_verdict_in_the_middle_of_other_text_is_prose(line: str) -> None:
    """``verdict`` is not the first word, so the line is neither a verdict nor one that looks like it."""
    for above in ("", _PASS, _FAIL):
        _assert_no_verdict(_rounds(f"## Review\n\n{above}", line), f"ends with the line {line!r}")
    assert _rounds(f"## Review\n\n{line}\n{_PASS}").permitted


_STATED = "- Verdict: FAIL, two confirmed defects are open"
_STATED_FAIL = f"## Review\n\n{_STATED}"


@pytest.mark.parametrize(
    ("rounds", "stands"),
    [
        (("## Review",), "'## Review', holds no line"),
        (
            ("## Review\n\n- Level: medium\n- Coverage gaps: the second reviewer never answered",),
            "ends with the line '- Coverage gaps: the second reviewer never answered'",
        ),
        (
            ("## Review\n\n| Level | Verdict | Rejected findings |\n| --- | --- | --- |\n| medium | PASS | none |",),
            "ends with the line '| medium | PASS | none |'",
        ),
        (
            ("## Review\n\n- Verdict: PASS\n- Rejected: `FAILED` is a log line, not a status",),
            "ends with the line '- Rejected: `FAILED` is a log line, not a status'",
        ),
        (
            ("## Review\n\n- Verdict: PASS\n- Note: the earlier round's\n  FAIL is answered.",),
            "ends with the indented line 'FAIL is answered.'",
        ),
        (("## Review\n\n### Verdict\n\nfailed",), "ends with the line 'failed'"),
    ],
    ids=["D", "D2", "G", "I", "J", "K"],
)
def test_a_review_section_that_no_verdict_line_ends_is_refused(rounds: tuple[str, ...], stands: str) -> None:
    """The cases of the review's ``gate.py`` whose last line is no verdict, under the letters it gives them."""
    _assert_no_verdict(_rounds(*rounds), stands)


@pytest.mark.parametrize(
    ("rounds", "line"),
    [
        ((_STATED_FAIL, "- Tests: PASS"), _STATED),
        ((_STATED_FAIL, "- Fixed both. Suite (PASS)."), _STATED),
        (
            (_STATED_FAIL, "- In answer, the statement is reworded and the suite that was red reads\n  PASS now."),
            _STATED,
        ),
        (("## Review\n\n- Level: medium\n- Verdict: CHANGES_REQUESTED",), "- Verdict: CHANGES_REQUESTED"),
        (("## Review\n\n- Verdict: No, do not land this",), "- Verdict: No, do not land this"),
        ((_STATED_FAIL, "- Verdict: NO-GO"), "- Verdict: NO-GO"),
        (
            ("## Review\n\n- Verdict: 3 findings fixed, 1 rejected; pass",),
            "- Verdict: 3 findings fixed, 1 rejected; pass",
        ),
        ((_STATED_FAIL, f"- Fixed both. Suite (PASS).\n{_PASS}"), _STATED),
    ],
    ids=["A", "A2", "A3", "B", "C", "C2", "H", "A2-with-the-line"],
)
def test_a_review_with_a_malformed_verdict_is_refused(rounds: tuple[str, ...], line: str) -> None:
    """The cases of ``gate.py`` whose verdict line is malformed. No later line clears one, a passing verdict neither."""
    _assert_malformed(_rounds(*rounds), line)


@pytest.mark.parametrize(
    "rounds",
    [
        (f"## Review\n\n- Rejected: `FAILED` is a log line, not a status\n{_PASS}",),
        (f"## Review\n\n- Note: the earlier round's\n  FAIL is answered.\n{_PASS}\n\n  \n",),
        (
            f"## Review\n\n| Level | Verdict | Rejected findings |\n| --- | --- | --- |\n| medium | PASS | none |\n\n{_PASS}",
        ),
        (f"## Review\n\n{_FAIL}\n- Two defects are open.", f"- Both are fixed.\n{_PASS}"),
        (f"## Review\n\n{_FAIL}\n\n### Round 2\n\n- Both are fixed.\n{_PASS}",),
        (f"## Review\n\n- Failed: two defects are open.\n\n## Re-review\n\n{_PASS}",),
        (f"## Review\n\n{_PASS}\n\n## Follow-ups\n\n- Failed runs of the nightly job are listed here.",),
    ],
    ids=[
        "I-with-the-line",
        "J-with-the-line",
        "G-with-the-line",
        "fixed",
        "fixed-in-a-sub-heading",
        "re-review",
        "notes",
    ],
)
def test_a_review_that_ends_with_the_passing_line_lands(rounds: tuple[str, ...]) -> None:
    verdict = _rounds(*rounds)
    assert verdict.permitted, verdict


def test_the_line_that_ends_the_last_review_section_decides() -> None:
    """Case E of ``gate.py`` is the first one: a later round under a longer heading."""
    second = "## Review (round 2)\n\n"
    _assert_failed(_rounds(f"## Review\n\n{_PASS}", second + _FAIL), "## Review (round 2): Verdict: FAIL")
    assert _rounds(f"## Review\n\n{_FAIL}", second + _PASS).permitted
    for first in (_PASS, _FAIL):
        _assert_no_verdict(_rounds(f"## Review\n\n{first}", second + "- Level: medium"), "'## Review (round 2)', ends")
        _assert_no_verdict(_rounds(f"## Review\n\n{first}", second), "'## Review (round 2)', holds no line")
        _assert_no_verdict(_rounds(f"## Review\n\n{first}", "### Round 2"), "ends with the line '### Round 2'")
    _assert_failed(_rounds(f"## Review\n\n{_PASS}\n{_FAIL}"))
    assert _rounds(f"## Review\n\n{_FAIL}\n{_PASS}").permitted
    between = "\n\n## Notes\n\nNone.\n\n"
    _assert_failed(_rounds(f"## Review\n\n{_PASS}{between}{second}{_FAIL}"), "## Review (round 2): Verdict: FAIL")
    _assert_no_verdict(_rounds(f"## Review\n\n{_PASS}{between}## Review"), "'## Review', holds no line")


def test_git_blame_dates_no_verdict_line(tmp_path: Path) -> None:
    """The last line of the file decides, though a later commit wrote the one above it."""
    repo, spec = _init_spec_repo(tmp_path)
    _commit(repo, spec, _reviewed("## Review (round 2)", "", _FAIL), 1)
    _commit(repo, spec, _reviewed(_PASS, "", "## Review (round 2)", "", _FAIL), 2)
    _assert_failed(_gate_in_git(repo, spec), "## Review (round 2): Verdict: FAIL")
    _commit(repo, spec, _reviewed(_FAIL, "", "## Review (round 2)", "", _FAIL, _PASS), 3)
    assert _gate_in_git(repo, spec).permitted


@pytest.mark.parametrize(
    "heading",
    [
        "## Reviewers",
        "## Reviewer files",
        "## Reviewed",
        "## Preview",
        "## Previews",
        "## Rereviewer",
        "## Review2",
        "## Notes",
        "## Verification & AC Proof",
    ],
)
def test_a_verdict_line_in_another_section_is_not_read(heading: str) -> None:
    """No heading here holds one of the words. A line under one that looks like a verdict is not read either, but below
    the last review section each of the two refuses the file (marshal Story 142.5)."""
    _assert_no_verdict(_rounds(f"{heading}\n\n{_PASS}"), "names a 'medium' review and it has no review section")
    assert _rounds(f"{heading}\n\n{_FAIL}\n{_STATED}", f"## Review\n\n{_PASS}").permitted
    _assert_failed(_rounds(f"{heading}\n\n{_PASS}", f"## Review\n\n{_FAIL}"))
    for line in (_PASS, _FAIL, _STATED):
        _assert_stray(_rounds(f"## Review\n\n{_PASS}", f"{heading}\n\n{line}"), line)


_REVIEW_HEADINGS = pytest.mark.parametrize(
    "heading",
    [
        "## Review",
        "## Reviews",
        "## Re-review",
        "## Re-reviews",
        "## Rereview",
        "## Rereviews",
        "## Review record (2026-11-22)",
        "## Review (loop 2, verification)",
        "## Second review",
        "## Code Review",
        "## Both reviews, 2026-12-24",
        "## REVIEW",
        "## RE-REVIEWS",
        "## 3. Independent re-review: round 2",
        "## _Review_",
        "## Review ##",
        " ## Re-review",
        "## Review Triage Log, second round",
        "## review triage log",
    ],
)


@_REVIEW_HEADINGS
def test_each_review_section_is_read(heading: str) -> None:
    """A review section's heading holds one of the six words, ``review``, ``re-review``, ``rereview`` and the plural of
    each, in any case and anywhere in it. ``## Re-review`` after a passing ``## Review`` is case E2 of ``gate.py``."""
    failed = f"{heading.strip()}: Verdict: FAIL"
    _assert_failed(_rounds(f"## Review\n\n{_PASS}", f"{heading}\n\n{_FAIL}"), failed)
    _assert_failed(_rounds(f"{heading}\n\n{_FAIL}"), failed)
    assert _rounds(f"{heading}\n\n{_PASS}").permitted
    assert _rounds(f"## Review\n\n{_FAIL}", f"{heading}\n\n{_PASS}").permitted


@_REVIEW_HEADINGS
def test_a_malformed_verdict_refuses_in_each_review_section(heading: str) -> None:
    _assert_malformed(_rounds(f"{heading}\n\n{_STATED}", f"## Review\n\n{_PASS}"), _STATED)


@pytest.mark.parametrize(
    "fence",
    ["```\n{}\n```", "```text\n## Notes\n{}\n```", "~~~\n{}\n```\n~~~", "````\n```\n{}\n````", "```\n{}"],
    ids=["plain", "with-a-heading", "tildes", "longer", "never-closed"],
)
def test_a_line_inside_a_code_fence_is_not_read(fence: str) -> None:
    """A fence that never closes runs to the end of the file, as Markdown renders it. The verdict line above a fence no
    longer ends the section (marshal Story 142.5)."""
    for quoted in (_PASS, _FAIL, _STATED):
        ends = f"ends with the line {fence.format(quoted).splitlines()[-1]!r}"
        for above in ("", _PASS, _FAIL):
            _assert_no_verdict(_rounds(f"## Review\n\n{above}\n\n{fence.format(quoted)}"), ends)


@pytest.mark.parametrize("fence", ["```text\n## Notes\n```", "~~~\n```\n~~~", "- ```text\n  ls\n  ```"])
def test_a_line_after_a_code_fence_is_read(fence: str) -> None:
    assert _rounds(f"## Review\n\n{fence}\n\n{_PASS}").permitted
    _assert_failed(_rounds(f"## Review\n\n{fence}\n\n{_FAIL}"))
    _assert_malformed(_rounds(f"## Review\n\n{_PASS}\n\n{fence}\n\n{_STATED}"), _STATED)
    _assert_no_verdict(_rounds(f"## Review\n\n{_PASS}\n\n{fence}\n\nFailed."), "ends with the line 'Failed.'")


def test_a_file_with_the_proof_table_alone_is_refused() -> None:
    """``review`` holds the level that ran, and v7.3.0 records every level but ``none`` under ``## Review``."""
    _assert_no_verdict(_rounds(_PROOF), "names a 'medium' review and it has no review section")


@pytest.mark.parametrize(
    "written",
    [
        'review: "high"',
        "review: xhigh",
        "review: medium, raised to high",
        "review: >-\n  high",
        "review: medium # by the lead",
        "review: 'the team''s own'",
        "review : high",
        '"review": high',
        "'review': high",
    ],
)
def test_any_level_but_none_owes_a_verdict(written: str) -> None:
    head = _result_file("built", review="x").replace('review: "x"', written)
    _assert_no_verdict(_rounds("## Review", head=head), "'## Review', holds no line")
    _assert_no_verdict(_rounds(_PROOF, head=head), "it has no review section")
    assert _rounds(f"## Review\n\n{_PASS}", head=head).permitted


@pytest.mark.parametrize("written", ['"none"', "none", "None # no review ran", '""', "", "null"])
def test_a_review_key_that_names_no_level_owes_no_verdict(written: str) -> None:
    """A review section that states none is no refusal there. One that states a verdict is read as any other."""
    head = _result_file("built", review="x").replace('review: "x"', f"review: {written}")
    assert _rounds(head=head).permitted
    assert _rounds(_PROOF, head=head).permitted
    assert _rounds("## Review\n\n- Level: none", head=head).permitted
    assert _rounds(f"## Review\n\n{_PASS}", head=head).permitted
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", head=head))
    _assert_malformed(_rounds(f"## Review\n\n{_STATED}\n{_PASS}", head=head), _STATED)
    for exact in (_PASS, _FAIL):
        _assert_no_verdict(_rounds(f"## Review\n\n{exact}\n- One defect is open.", head=head), "One defect is open.")
        _assert_no_verdict(_rounds(f"## Review\n\n{exact}\n\n## Re-review", head=head), "'## Re-review', holds no line")


def test_a_malformed_verdict_is_quoted_beside_a_status_that_does_not_land() -> None:
    verdict = _rounds(f"## Review\n\n{_STATED}", status="in-progress")
    _assert_malformed(verdict, _STATED)
    assert "worktree spec status is 'in-progress'" in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


def test_a_status_that_does_not_land_is_the_refusal_named() -> None:
    verdict = _rounds(_PROOF, status="in-progress")
    assert (verdict.permitted, verdict.refusal_code) == (False, "MRS-DISP-063")
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert "worktree spec status is 'in-progress'" in message and "Verdict" not in message


# -- a file an earlier build wrote ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "review",
    ["", _PASS, _FAIL, _STATED, "Verdict: failed. Two defects are open.", "- Failed: two defects are open"],
    ids=["empty", "pass", "fail", "malformed", "prose-verdict", "prose"],
)
def test_a_file_with_no_review_key_is_not_read_for_a_verdict(review: str) -> None:
    """A v7.3.0 build writes the ``review`` key. A file without it is an earlier build's, or one ``tickets.py mark``
    began, and the gate reads its ``## Review Triage Log`` and nothing else, as it did before this Story."""
    head = _result_file("built", review=None)
    assert _rounds(f"## Review\n\n{review}", head=head).permitted
    refused = _rounds(f"## Review\n\n{review}", head=head, status="in-progress")
    assert (refused.permitted, refused.refusal_code) == (False, "MRS-DISP-063")
    logged = _log("Independent review: PASS", review=None)
    assert _rounds(f"## Review\n\n{review}", head=logged).permitted
    failed = _log("Independent review: FAIL", review=None)
    _assert_failed(_rounds(f"## Review\n\n{review}", head=failed), "Independent review: FAIL")


@pytest.mark.parametrize("line", ["  review: medium", "review_model: medium", "# review: medium", "reviewed: medium"])
def test_a_line_that_is_not_the_top_level_review_key_is_none(line: str) -> None:
    head = _result_file("built", review="x").replace('review: "x"', f"landing:\n{line}")
    assert _rounds(f"## Review\n\n{_FAIL}", head=head).permitted


def _log(*entries: str, review: str | None = "medium") -> str:
    key = "" if review is None else f"review: {review}\n"
    return "\n".join(
        [f"---\nstatus: built\n{key}---\n", "## Review Triage Log", "", *(f"### {entry}\n" for entry in entries)]
    )


@pytest.mark.parametrize("review", ["medium", "none", None])
@pytest.mark.parametrize("answer", ["- Tests: PASS", _PASS, f"{_PASS}, on the fix"])
def test_a_failed_triage_log_is_cleared_by_no_line_under_review(answer: str, review: str | None) -> None:
    """The case of the review's ``reg.py``, which the code before this Story refused."""
    failed = _log("2026-12-01 - Independent review: FAIL (3 high)", review=review)
    _assert_failed(_rounds(f"## Review\n\n{answer}", head=failed), "2026-12-01 - Independent review: FAIL (3 high)")


def test_a_failed_triage_log_and_a_malformed_verdict_are_both_named() -> None:
    """The log's failure stays the refusal, under its own code, and the message quotes the line beside it."""
    verdict = _rounds(f"## Review\n\n{_STATED}", head=_log("Independent review: FAIL"))
    _assert_failed(verdict, "Independent review: FAIL")
    assert repr(_STATED) in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


def test_a_passed_triage_log_and_a_review_section_must_both_permit() -> None:
    passed = _log("2026-10-11: Independent review: PASS")
    assert _rounds(f"## Review\n\n{_PASS}", head=passed).permitted
    _assert_no_verdict(_rounds("## Review\n\n- FAIL, in prose", head=passed), "ends with the line '- FAIL, in prose'")
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", head=passed))
    _assert_malformed(_rounds(f"## Review\n\n{_STATED}\n{_PASS}", head=passed), _STATED)
    _assert_no_verdict(_rounds("## Review", head=passed), "'## Review', holds no line")
    _assert_no_verdict(_rounds(head=passed), "it has no review section")


def test_a_verdict_line_inside_the_triage_log_is_not_read() -> None:
    """The log's ``###`` headings are its record, as before this Story, though its own heading holds the word."""
    for line in (_PASS, _FAIL, _STATED):
        text = _log(f"Independent review: PASS\n\n{line}")
        for logged in (text, text.replace("## Review T", " ## Review T")):
            _assert_no_verdict(_rounds(head=logged), "it has no review section")
            assert _rounds(f"## Review\n\n{_PASS}", head=logged).permitted
    _assert_failed(_rounds(head=_log(f"Independent review: FAIL\n\n{_PASS}")), "Independent review: FAIL")


def _reviewed(*lines: str) -> str:
    return _result_file("built", body=_PROOF + "\n".join(["## Review", "", *lines, ""]))


def _commit(repo: Path, spec: Path, text: str, day: int) -> None:
    spec.write_text(text, encoding="utf-8")
    _git_run(repo, "add", "spec.md")
    _git_commit_at(repo, f"2026-12-{day:02d}T00:00:00", f"day {day}")


def _gate_in_git(repo: Path, spec: Path) -> LandOnlySpecGateVerdict:
    return evaluate_land_only_spec_gate(
        spec_text=spec.read_text(encoding="utf-8"), spec_status="built", blame=_blame_facts(GitVcs(), repo, spec)
    )


def test_a_file_git_cannot_date_is_refused_whatever_its_verdict() -> None:
    """The gate dates a ``## Review Triage Log`` by git, and refused a file git could not read before this Story."""
    verdict = evaluate_land_only_spec_gate(spec_text=_reviewed(_PASS), spec_status="built", blame=None)
    assert not verdict.permitted and verdict.unevaluable
    assert verdict.refusal_code == "MRS-DISP-063"
    assert "could not be read from git" in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


# -- a result file with no follow-up key (marshal Story 142.2, MARSHL-REQ-268) -------------------------------------


@pytest.mark.parametrize(("key", "asked"), [("", False), ("followup_review_recommended: true\n", True)])
def test_a_result_file_with_no_follow_up_key_asks_for_no_follow_up_review(key: str, asked: bool) -> None:
    """v7.3.0 writes no ``followup_review_recommended``: the relaunch of a built ticket starts no second review, and a
    done one leaves no follow-up row. With the key the same file asks for both, so each reader reads the file."""
    built, done = (
        _result_file(status, body=_PROOF).replace("interactive: false\n", f"interactive: false\n{key}")
        for status in ("built", "done")
    )
    assert plan_followup_review_requested(built, followup_pass_ran=False) is asked
    candidate = deferred_work.followup_review_candidate(done, normalize("51.11"), "story-halt-result.md")
    assert (candidate is not None) is asked
