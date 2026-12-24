"""Marshal reads how a build ended from the file a BMAD v7.3.0 build writes (marshal Story 142.1, MARSHL-CAP-314).

``bmad-agent-dev`` writes neither ``## Auto Run Result`` nor ``## Review Triage Log``. Its result file says a build
stopped with ``status: blocked`` and ``blocked_reason``, names the review level that ran in ``review``, and records
the review under ``## Review``. Two readings follow: the supervisor's of a session that exited blocked with nothing
committed, and the land gate's of a review. v7.3.0 defines no verdict words, so a verdict is one exact line, ``Verdict:
PASS`` or ``Verdict: FAIL``, which ``_bmad/custom/bmad-agent-dev.toml`` tells a build to write; a line that begins as
one and is not exact refuses the file. The tests that hold the reading of a plan an earlier build wrote are
``test_dispatch_supervisor_blocked_halt.py`` and ``test_dispatch_land_only_spec_gate_89_1.py``.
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
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core.dispatch_completion import DispatchGitFacts, DispatchSessionVerdict
from pyforge.marshal.core.dispatch_harness_done import (
    LandOnlySpecGateVerdict,
    LineBlameFact,
    evaluate_land_only_spec_gate,
    land_only_spec_refusal_message,
    parse_blocking_condition,
)
from pyforge.marshal.dispatch_supervisor import __main__ as supervisor_main

_REASON = "the ticket contradicts the code: which of the two is right?"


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


@pytest.mark.parametrize("finalize", [True, False], ids=["finalize-on", "finalize-off"])
@pytest.mark.parametrize("edits", [True, False], ids=["edits-kept", "no-edits"])
def test_a_v7_3_0_build_that_stops_blocked_with_no_commit_is_read_as_blocked(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    clock: _FakeClock,  # noqa: F811
    edits: bool,
    finalize: bool,
) -> None:
    """The build keeps its edits on a blocked stop (v7.3.0's ``references/review-gate.md``) or stops before it made
    any. With the finalize switch on, as shipped, the supervisor commits the leftover before it reads the stop."""
    monkeypatch.setattr(supervisor_main, "supervisor_shell_finalize_enabled", lambda: finalize)
    run = _BlockedRun(tmp_path)
    run.result.write_text(_result_file("blocked", reason=_REASON, baseline=run.baseline, body=_PROOF), "utf-8")
    if edits:
        (run.worktree / "src/x.py").write_text("half a change\n", encoding="utf-8")

    assert run.supervise() == DispatchSessionVerdict.BLOCKED.value

    (blocked,) = run.journaled(dispatch_core.KIND_DISPATCH_BLOCKED)
    assert blocked["reason"] == _REASON
    (completion,) = run.journaled(dispatch_core.KIND_DISPATCH_COMPLETION)
    assert (completion["verdict"], completion["stop_reason"]) == (DispatchSessionVerdict.BLOCKED.value, None)
    committed = _git_out(run.worktree, "show", f"HEAD:{run.result.relative_to(run.worktree).as_posix()}")
    assert "status: blocked" in committed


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
def test_a_blocked_result_file_is_this_run_s_whatever_baseline_it_names(tmp_path: Path, baseline: str | None) -> None:
    """v7.3.0 keeps the first run's ``baseline_revision`` when a build resumes (``references/build.md``, section 2),
    and a build that stops before it records one writes none. Marshal starts no session on a result file that reads
    ``blocked`` (``MRS-DISP-045``), so a blocked one was written during the run that ends on it."""
    text = _result_file("blocked", reason=_REASON, baseline=baseline)
    assert _halt_reason(tmp_path, text) == (_REASON, False)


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
    assert parse_blocking_condition(text) == read
    assert _halt_reason(tmp_path, text) == (read, False)


@pytest.mark.parametrize("line", ["", "blocked_reason:\n", 'blocked_reason: ""\n'])
def test_a_blocked_status_with_no_reason_is_no_signal(tmp_path: Path, line: str) -> None:
    """The rule Story 51.11 set for a bare ``status: blocked``: it does not say that a build wrote it."""
    text = _result_file("blocked").replace("interactive: false\n", f"{line}interactive: false\n")
    assert _halt_reason(tmp_path, text) == (None, False)


@pytest.mark.parametrize("null", ["null", "Null", "NULL", "~", "null # not stated"])
def test_yaml_s_null_is_no_reason(tmp_path: Path, null: str) -> None:
    text = _result_file("blocked", reason="x").replace('blocked_reason: "x"', f"blocked_reason: {null}")
    assert parse_blocking_condition(text) is None
    assert _halt_reason(tmp_path, text) == (None, False)


@pytest.mark.parametrize(
    ("body", "run_baseline", "read"),
    [
        ("## Auto Run Result\n\nStatus: blocked\n", "b" * 40, (None, True)),
        ("## Auto Run Result\n\nStatus: blocked\n", "a" * 40, (_REASON, False)),
        ("", "a" * 40, (None, False)),
    ],
    ids=["another-run-s-block", "this-run-s-block", "no-auto-run-result"],
)
def test_a_plan_with_a_blocked_reason_is_read_by_its_auto_run_result(
    tmp_path: Path, body: str, run_baseline: str, read: tuple[str | None, bool]
) -> None:
    """The reading by ``blocked_reason`` alone is for a ``-result.md``. A plan's block is this run's only when its
    ``## Auto Run Result`` names this run's baseline, as Story 51.11 set it."""
    text = _result_file("blocked", reason=_REASON, baseline="a" * 40, review=None, body=body)
    assert _halt_reason(tmp_path, text, run_baseline=run_baseline, kind="plan") == read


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


def _assert_no_verdict(verdict: LandOnlySpecGateVerdict) -> None:
    """The gate refused the file because the review it owes states no verdict, and says which line is missing."""
    assert not verdict.permitted
    assert (verdict.failed_heading, verdict.unevaluable) == (None, False)
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert "'medium'" in message and "`Verdict: PASS`" in message and "`Verdict: FAIL`" in message
    assert verdict.refusal_code == "MRS-DISP-074"


def _assert_malformed(verdict: LandOnlySpecGateVerdict, line: str) -> None:
    """The gate refused the file because ``line`` begins as a verdict and is neither form, and quotes it."""
    assert not verdict.permitted
    assert (verdict.failed_heading, verdict.unevaluable) == (None, False)
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert repr(line.strip()) in message and "`Verdict: PASS`" in message and "`Verdict: FAIL`" in message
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
def test_prose_is_no_verdict_and_changes_none(line: str) -> None:
    after_pass = _rounds(f"## Review\n\n{_PASS}", line)
    assert after_pass.permitted, after_pass
    _assert_no_verdict(_rounds(f"## Review\n\n{line}"))
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", line))


@pytest.mark.parametrize(
    "line",
    [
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
    ],
)
def test_a_malformed_verdict_line_refuses_whatever_the_file_holds_beside_it(line: str) -> None:
    """A line that begins ``Verdict:``, after an optional list marker and optional bold, and is neither exact form."""
    for exact in (_PASS, _FAIL):
        _assert_malformed(_rounds(f"## Review\n\n{exact}", line), line)
        _assert_malformed(_rounds(f"## Review\n\n{line}", exact), line)
    _assert_malformed(_rounds(f"## Review\n\n{line}"), line)


def test_the_last_malformed_line_is_the_one_quoted() -> None:
    _assert_malformed(
        _rounds("## Review\n\n- Verdict: pass\n- Verdict: FAIL, one defect"), "- Verdict: FAIL, one defect"
    )


@pytest.mark.parametrize(
    "line",
    [
        "- verdict: PASS",
        "- VERDICT: PASS",
        "- `Verdict: PASS`",
        "- **Verdict**: PASS",
        "+ Verdict: PASS",
        "1. Verdict: PASS",
        "-  Verdict: PASS",
        "  - Verdict: PASS",
        "> Verdict: PASS",
        "### Verdict: PASS",
        "| Verdict: PASS |",
        "- Second reviewer, Verdict: PASS",
    ],
)
def test_a_line_that_does_not_begin_as_a_verdict_is_not_read(line: str) -> None:
    """Neither a verdict nor a malformed one, in either word: such a FAIL after a passing line still lands."""
    _assert_no_verdict(_rounds(f"## Review\n\n{line}"))
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", line))
    assert _rounds(f"## Review\n\n{_PASS}", line.replace("PASS", "FAIL")).permitted


_STATED = "- Verdict: FAIL, two confirmed defects are open"
_STATED_FAIL = f"## Review\n\n{_STATED}"


@pytest.mark.parametrize(
    "rounds",
    [
        ("## Review",),
        ("## Review\n\n- Level: medium\n- Coverage gaps: the second reviewer never answered",),
        ("## Review\n\n| Level | Verdict | Rejected findings |\n| --- | --- | --- |\n| medium | PASS | none |",),
        ("## Review\n\n### Verdict\n\nfailed",),
    ],
    ids=["D", "D2", "G", "K"],
)
def test_a_review_that_states_no_verdict_is_refused(rounds: tuple[str, ...]) -> None:
    """The cases of the review's ``gate.py`` that hold no verdict line, under the letters it gives them."""
    _assert_no_verdict(_rounds(*rounds))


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
        ("## Review\n\n- Verdict: PASS\n- Rejected: `FAILED` is a log line, not a status",),
        ("## Review\n\n- Verdict: PASS\n- Note: the earlier round's\n  FAIL is answered.",),
        (
            f"## Review\n\n| Level | Verdict | Rejected findings |\n| --- | --- | --- |\n| medium | PASS | none |\n\n{_PASS}",
        ),
    ],
    ids=["I", "J", "G-with-the-line"],
)
def test_a_review_that_ends_with_the_passing_line_lands(rounds: tuple[str, ...]) -> None:
    verdict = _rounds(*rounds)
    assert verdict.permitted, verdict


def test_the_last_verdict_line_of_the_file_decides() -> None:
    """Case E of ``gate.py`` is the first one: a later round under a longer heading."""
    second = "## Review (round 2)\n\n"
    _assert_failed(_rounds(f"## Review\n\n{_PASS}", second + _FAIL), "## Review (round 2): Verdict: FAIL")
    assert _rounds(f"## Review\n\n{_FAIL}", second + _PASS).permitted
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", second + "- Level: medium"))
    _assert_failed(_rounds(f"## Review\n\n{_PASS}\n{_FAIL}"))
    assert _rounds(f"## Review\n\n{_FAIL}\n{_PASS}").permitted
    between = "\n\n## Notes\n\nNone.\n\n"
    _assert_failed(_rounds(f"## Review\n\n{_PASS}{between}{second}{_FAIL}"), "## Review (round 2): Verdict: FAIL")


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
        "## Reviews",
        "## Preview",
        "## Rereview",
        "## Review2",
        "## Notes",
        "## Verification & AC Proof",
    ],
)
def test_a_verdict_line_in_another_section_is_not_read(heading: str) -> None:
    """No heading here holds the whole word ``review``. A malformed line under one is not read either."""
    _assert_no_verdict(_rounds(f"{heading}\n\n{_PASS}"))
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", f"{heading}\n\n{_PASS}"))
    assert _rounds(f"## Review\n\n{_PASS}", f"{heading}\n\n{_FAIL}\n{_STATED}").permitted


_REVIEW_HEADINGS = pytest.mark.parametrize(
    "heading",
    [
        "## Review",
        "## Review record (2026-11-22)",
        "## Review (loop 2, verification)",
        "## Re-review",
        "## Second review",
        "## Code Review",
        "## REVIEW",
        "## 3. Independent re-review: round 2",
        "## _Review_",
        "## Review ##",
        "   ## Re-review",
        "## Review Triage Log, second round",
        "## review triage log",
    ],
)


@_REVIEW_HEADINGS
def test_each_review_section_is_read(heading: str) -> None:
    """A review section's heading holds the whole word ``review``, in any case and anywhere in it. ``## Re-review``
    after a passing ``## Review`` is case E2 of ``gate.py``."""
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
def test_a_verdict_line_inside_a_code_fence_is_not_read(fence: str) -> None:
    """A fence that never closes runs to the end of the file, as Markdown renders it."""
    _assert_no_verdict(_rounds(f"## Review\n\n{fence.format(_PASS)}"))
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}\n\n{fence.format(_PASS)}"))
    assert _rounds(f"## Review\n\n{_PASS}\n\n{fence.format(_FAIL)}").permitted
    assert _rounds(f"## Review\n\n{_PASS}\n\n{fence.format(_STATED)}").permitted


@pytest.mark.parametrize("fence", ["```text\n## Notes\n```", "~~~\n```\n~~~", "- ```text\n  ls\n  ```"])
def test_a_verdict_line_after_a_code_fence_is_read(fence: str) -> None:
    assert _rounds(f"## Review\n\n{fence}\n\n{_PASS}").permitted
    _assert_failed(_rounds(f"## Review\n\n{fence}\n\n{_FAIL}"))
    _assert_malformed(_rounds(f"## Review\n\n{_PASS}\n\n{fence}\n\n{_STATED}"), _STATED)


def test_a_file_with_the_proof_table_alone_is_refused() -> None:
    """``review`` holds the level that ran, and v7.3.0 records every level but ``none`` under ``## Review``."""
    _assert_no_verdict(_rounds(_PROOF))


@pytest.mark.parametrize(
    "written", ['"high"', "xhigh", "medium, raised to high", ">-\n  high", "medium # by the lead", "'the team''s own'"]
)
def test_any_level_but_none_owes_a_verdict(written: str) -> None:
    head = _result_file("built", review="x").replace('review: "x"', f"review: {written}")
    unstated = _rounds("## Review", head=head)
    assert not unstated.permitted
    assert unstated.refusal_code == "MRS-DISP-074"
    assert _rounds(f"## Review\n\n{_PASS}", head=head).permitted


@pytest.mark.parametrize("written", [None, '"none"', "none", "None # no review ran", '""', "", "null"])
def test_a_file_that_names_no_level_owes_none(written: str | None) -> None:
    """``tickets.py mark`` writes no ``review`` key, and an earlier build's plan has none. A FAIL refuses there too,
    and so does a malformed line."""
    head = _result_file("built", review=None if written is None else "x").replace('review: "x"', f"review: {written}")
    assert _rounds(_PROOF, head=head).permitted
    assert _rounds("## Review\n\n- Level: none", head=head).permitted
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", head=head))
    _assert_malformed(_rounds(f"## Review\n\n{_STATED}\n{_PASS}", head=head), _STATED)


def test_a_malformed_verdict_is_quoted_beside_a_status_that_does_not_land() -> None:
    verdict = _rounds(f"## Review\n\n{_STATED}", status="in-progress")
    _assert_malformed(verdict, _STATED)
    assert "worktree spec status is 'in-progress'" in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


def test_a_status_that_does_not_land_is_the_refusal_named() -> None:
    verdict = _rounds(_PROOF, status="in-progress")
    assert (verdict.permitted, verdict.refusal_code) == (False, "MRS-DISP-063")
    message = land_only_spec_refusal_message(story_key="51.11", verdict=verdict)
    assert "worktree spec status is 'in-progress'" in message and "Verdict" not in message


# -- a plan an earlier build wrote ---------------------------------------------------------------------------------


def _log(*entries: str, head: str = "---\nstatus: built\n---\n\n") -> str:
    return head + "\n".join(["## Review Triage Log", "", *(f"### {entry}\n" for entry in entries)])


@pytest.mark.parametrize("answer", ["- Tests: PASS", _PASS, f"{_PASS}, on the fix"])
def test_a_failed_triage_log_is_cleared_by_no_line_under_review(answer: str) -> None:
    """The case of the review's ``reg.py``, which the code before this Story refused."""
    failed = _log("2026-12-01 - Independent review: FAIL (3 high)")
    _assert_failed(_rounds(f"## Review\n\n{answer}", head=failed), "2026-12-01 - Independent review: FAIL (3 high)")


def test_a_failed_triage_log_and_a_malformed_verdict_are_both_named() -> None:
    """The log's failure stays the refusal, under its own code, and the message quotes the line beside it."""
    verdict = _rounds(f"## Review\n\n{_STATED}", head=_log("Independent review: FAIL"))
    _assert_failed(verdict, "Independent review: FAIL")
    assert repr(_STATED) in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


def test_a_passed_triage_log_and_a_review_section_must_both_permit() -> None:
    passed = _log("2026-10-11: Independent review: PASS")
    assert _rounds(head=passed).permitted
    assert _rounds(f"## Review\n\n{_PASS}", head=passed).permitted
    assert _rounds("## Review\n\n- FAIL, in prose", head=passed).permitted
    _assert_failed(_rounds(f"## Review\n\n{_FAIL}", head=passed))
    _assert_malformed(_rounds(f"## Review\n\n{_STATED}\n{_PASS}", head=passed), _STATED)
    _assert_no_verdict(_rounds("## Review", head=passed.replace("status: built", "status: built\nreview: medium")))


def test_a_verdict_line_inside_the_triage_log_is_not_read() -> None:
    """The log's ``###`` headings are its record, as before this Story, though its own heading holds the word."""
    assert _rounds(head=_log(f"Independent review: PASS\n\n{_FAIL}")).permitted
    assert _rounds(head=_log(f"Independent review: PASS\n\n{_STATED}")).permitted
    assert _rounds(head=_log(f"Independent review: PASS\n\n{_FAIL}").replace("## Review T", " ## Review T")).permitted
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
