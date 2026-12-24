"""Marshal reads how a build ended from the file a BMAD v7.3.0 build writes (marshal Story 142.1, MARSHL-CAP-314).

``bmad-agent-dev`` writes neither ``## Auto Run Result`` nor ``## Review Triage Log``. Its result file says a build
stopped with ``status: blocked`` and ``blocked_reason``, names the review level that ran in ``review``, and records
the review under ``## Review``. Two readings follow: the supervisor's of a session that exited blocked with nothing
committed, and the land gate's of a failed review. The tests that hold the reading of a plan an earlier build wrote
are ``test_dispatch_supervisor_blocked_halt.py`` and ``test_dispatch_land_only_spec_gate_89_1.py``.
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
    run.result.write_text(text.replace("status: blocked", f"status: blocked\nblocking_condition: '{_REASON}'"), "utf-8")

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


def _halt_reason(tmp_path: Path, text: str, *, run_baseline: str = "a" * 40) -> tuple[str | None, bool]:
    entry = kit.Entry(1, "One", story={"surface": ["src/**"], "difficulty": "low"})
    store = [kit.Initiative("marshal", [kit.Epic(7, "Epic", [entry])])]
    kit.build_store(tmp_path / "checkout", store)
    worktree = tmp_path / "worktree"
    (story_file,) = kit.build_store(worktree, store).story_files.values()
    story_file.with_name(f"{story_file.stem}-result.md").write_text(text.replace("ticket: 11", "ticket: 1"), "utf-8")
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


def test_a_reason_a_session_wrote_unquoted_is_read(tmp_path: Path) -> None:
    text = _result_file("blocked", reason="x").replace(
        'blocked_reason: "x"', "blocked_reason: needs a ruling on X # now"
    )
    assert parse_blocking_condition(text) == "needs a ruling on X"
    assert _halt_reason(tmp_path, text) == ("needs a ruling on X", False)


@pytest.mark.parametrize("line", ["", "blocked_reason:\n", 'blocked_reason: ""\n'])
def test_a_blocked_status_with_no_reason_is_no_signal(tmp_path: Path, line: str) -> None:
    """The rule Story 51.11 set for a bare ``status: blocked``: it does not say that a build wrote it."""
    text = _result_file("blocked").replace("interactive: false\n", f"{line}interactive: false\n")
    assert _halt_reason(tmp_path, text) == (None, False)


# -- a review that failed ------------------------------------------------------------------------------------------


def _gate(text: str, *, status: str = "built") -> LandOnlySpecGateVerdict:
    """The gate's verdict on ``text`` with every line written by one commit."""
    fact = LineBlameFact(commit="c" * 40, committer_time=100)
    return evaluate_land_only_spec_gate(
        spec_text=text, spec_status=status, blame=dict.fromkeys(range(1, text.count("\n") + 2), fact)
    )


def _reviewed(*lines: str) -> str:
    return _result_file("built", body=_PROOF + "\n".join(["## Review", "", *lines, ""]))


@pytest.mark.parametrize(
    "line",
    [
        # The word v7.3.0 names for the field, with the words a build may give it.
        "- Verdict: FAIL, two confirmed defects are open",
        "- **Verdict:** failed",
        "- Verdict: the review failed on its second pass",
        "- Verdict: `incomplete`, one reviewer never answered",
        "- Verdict: changes requested",
        "- Verdict: not clean",
        "| Verdict | rejected |",
        # The forms the estate's reviewers write (steward Stories 171.1 and 172.2).
        "- FAIL, on two statements the last commit added.",
        "- The code review: FAIL, on one statement.",
        "- The merge: PASS. This Story: FAIL, on one statement the last commit added.",
        "2026-12-23, second round, an independent reviewer on `b1fd974c..e933ae2e`: FAIL. Eight findings closed.",
        "The independent review of `6741848367` returned **FAIL**, with two blockers.",
        "### 2026-12-24 - Independent review: FAIL (3 high)",
        "### Landing review - sent back (1 major)",
    ],
)
def test_a_failed_review_under_the_review_heading_stops_the_land_gate(line: str) -> None:
    verdict = _gate(_reviewed("- Level: medium, two reviewers", line, "- Coverage gaps: none"))
    assert not verdict.permitted
    assert not verdict.unevaluable
    assert verdict.failed_heading is not None
    assert verdict.failed_heading in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


@pytest.mark.parametrize(
    "line",
    [
        "- Verdict: PASS",
        "- **Verdict:** clean, two findings confirmed and fixed",
        "- Verdict: no confirmed defects; one failed check was rerun",
        "- PASS for this Story.",
        "- PASS. What the second pass sent back is fixed, and its FAIL is answered.",
        "The review (2026-10-14) returned **PASS**, with one should-fix and five nits.",
        "Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes.",
        "- Rejected: `test_x` prints `FAILED tests/test_x.py::test_y` by design",
        "- The mutant now fails four tests: `4 failed, 47 passed`.",
    ],
)
def test_a_review_that_did_not_fail_passes_the_land_gate(line: str) -> None:
    verdict = _gate(_reviewed("- Level: medium, two reviewers", line))
    assert verdict.permitted, verdict


def test_the_gate_reads_the_review_section_and_no_other() -> None:
    """The proof table and a later section may hold the word; a heading inside a code fence ends no section."""
    after = "## Notes\n\n- FAIL, quoted from another Story\n"
    assert _gate(_reviewed("- Verdict: PASS", "", after)).permitted
    fence = ["```text", "## Not a heading", "FAILED tests/test_x.py::test_y", "```"]
    assert _gate(_reviewed("- Verdict: PASS", "", *fence)).permitted
    assert not _gate(_reviewed(*fence, "", "- Verdict: FAIL")).permitted
    # A fence that never closes hides nothing.
    assert not _gate(_reviewed("```text", "- Verdict: FAIL")).permitted


def _commit(repo: Path, spec: Path, text: str, day: int) -> None:
    spec.write_text(text, encoding="utf-8")
    _git_run(repo, "add", "spec.md")
    _git_commit_at(repo, f"2026-12-{day:02d}T00:00:00", f"day {day}")


def _gate_in_git(repo: Path, spec: Path) -> LandOnlySpecGateVerdict:
    return evaluate_land_only_spec_gate(
        spec_text=spec.read_text(encoding="utf-8"), spec_status="built", blame=_blame_facts(GitVcs(), repo, spec)
    )


def test_the_newest_review_decides_and_an_answer_is_no_review(tmp_path: Path) -> None:
    repo, spec = _init_spec_repo(tmp_path)
    failed = "2026-12-23, an independent reviewer:\n\n- FAIL, on one statement."
    _commit(repo, spec, _reviewed(failed), 1)
    assert not _gate_in_git(repo, spec).permitted

    answered = f"{failed}\n- In answer, in this commit: the statement is reworded, and all lanes PASS now."
    _commit(repo, spec, _reviewed(answered), 2)
    assert not _gate_in_git(repo, spec).permitted, "a builder's answer clears no failed review"

    passed = f"{answered}\n\n2026-12-24, a second independent reviewer:\n\n- PASS."
    _commit(repo, spec, _reviewed(passed), 3)
    assert _gate_in_git(repo, spec).permitted

    _commit(repo, spec, _reviewed(f"{passed}\n\n2026-12-25, a third:\n\n- FAIL."), 4)
    assert not _gate_in_git(repo, spec).permitted


def test_two_reviewers_of_one_commit_pass_only_together() -> None:
    assert not _gate(_reviewed("- The code review: FAIL.", "- The records review: PASS.")).permitted
    assert not _gate(_reviewed("- The code review: PASS.", "- The records review: FAIL.")).permitted
    assert _gate(_reviewed("- The code review: PASS.", "- The records review: PASS.")).permitted


def test_a_plan_v7_3_0_updates_is_read_from_both_headings(tmp_path: Path) -> None:
    """v7.3.0 updates a plan an earlier build left, so its ``## Review`` can stand beside a ``## Review Triage Log``.
    The newest entry of the two decides."""
    repo, spec = _init_spec_repo(tmp_path)
    log = "---\nstatus: built\n---\n\n## Review Triage Log\n\n### 2026-10-11: Independent review: {word}\n"
    _commit(repo, spec, log.format(word="PASS"), 1)
    assert _gate_in_git(repo, spec).permitted
    _commit(repo, spec, log.format(word="PASS") + "\n## Review\n\n- Verdict: FAIL\n", 2)
    assert not _gate_in_git(repo, spec).permitted
    _commit(repo, spec, log.format(word="FAIL (1 high)") + "\n## Review\n\n- Verdict: PASS\n", 3)
    assert not _gate_in_git(repo, spec).permitted
    _commit(repo, spec, log.format(word="FAIL (1 high)") + "\n## Review\n\n- Verdict: PASS, on the fix\n", 4)
    assert _gate_in_git(repo, spec).permitted


@pytest.mark.parametrize(("heading", "entry"), [("## Review", "- "), ("## Review Triage Log", "### ")])
def test_a_review_below_a_provenance_banner_is_dated_by_its_own_line(tmp_path: Path, heading: str, entry: str) -> None:
    """Git numbers a file's lines from its first one, banner included."""
    repo, spec = _init_spec_repo(tmp_path)
    text = f"<!-- minted\nfrom the\nledger -->\n---\nstatus: built\n---\n\n{heading}\n\n{entry}FAIL\n"
    _commit(repo, spec, text, 1)
    _commit(repo, spec, f"{text}\n{entry}PASS\n", 2)
    assert _gate_in_git(repo, spec).permitted
    _commit(repo, spec, f"{text}\n{entry}PASS\n\n{entry}FAIL again\n", 3)
    assert not _gate_in_git(repo, spec).permitted


def test_a_verdict_line_git_cannot_date_makes_the_gate_unevaluable() -> None:
    verdict = evaluate_land_only_spec_gate(
        spec_text=_reviewed("- Verdict: PASS"), spec_status="built", blame={1: LineBlameFact("c" * 40, 100)}
    )
    assert not verdict.permitted and verdict.unevaluable
    assert "could not be read from git" in land_only_spec_refusal_message(story_key="51.11", verdict=verdict)


def test_a_review_the_file_names_and_does_not_record_stops_the_land_gate() -> None:
    """``review`` holds the level that ran, and v7.3.0 records every level but ``none`` under ``## Review``."""
    unrecorded = _gate(_result_file("built", review="medium", body=_PROOF))
    assert not unrecorded.permitted and not unrecorded.unevaluable
    message = land_only_spec_refusal_message(story_key="51.11", verdict=unrecorded)
    assert "'medium'" in message and "`## Review`" in message
    assert _gate(_result_file("built", review="none", body=_PROOF)).permitted
    # `tickets.py mark` writes no `review` key: the file names no review, as an earlier build's plan names none.
    assert _gate(_result_file("built", review=None, body=_PROOF)).permitted
