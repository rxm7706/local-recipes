"""Factory dispatch and drain run one ticket on v7's build contract (marshal Story 139.2, MARSHL-CAP-159).

Live half: a kit-built store into which the checkout's own ``_bmad/method/scripts/tickets.py`` is installed, so
``find``, ``status`` and ``next`` are the script's own answers, run with this environment's interpreter in place of
``uv run`` (``ScriptProcess``). Every launch goes through a recording fake harness, every landing through a fake
landing seam, and the supervisor is never spawned for real: no session, no network, no loop home.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import FakeBuildHarness, FakeFs, FakeHarness, FakeVcs, _init_git_repo
from test_drain_reads_the_ticket_tree import ScriptProcess
from test_drain_reads_the_ticket_tree import _plan as _drain_plan

from pyforge.marshal.adapters import harness_bmadbuild
from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core.dispatch_completion import DispatchGitFacts
from pyforge.marshal.core.dispatch_fleet import FleetCampaignMode
from pyforge.marshal.core.dispatch_landing import DispatchLandingVerdict
from pyforge.marshal.core.findings import REGISTERED_CODES
from pyforge.marshal.dispatch_supervisor import __main__ as supervisor_main

pytestmark = pytest.mark.live_tree

_REPO = Path(__file__).resolve().parents[6]
_STEWARD = "pyforge-steward"
_SURFACE = {"surface": ["src/steward/**"], "difficulty": "low"}
_POLICY = {"dispatch": {"max_parallel": 1}}


class TreeVcs(FakeVcs):
    """``FakeVcs``, except that a new dispatch worktree is a copy of the checkout's tracked ``_bmad/`` and program
    folder (what ``git worktree add`` from ``origin/main`` would give it), and each one added is recorded."""

    def __init__(self, repo_root: Path) -> None:
        super().__init__(repo_root)
        self.added: list[Path] = []

    def add_worktree(self, repo_root: Path, home: Path, branch: str, *, base: str) -> None:
        self.added.append(home)
        home.mkdir(parents=True, exist_ok=True)
        shutil.copytree(repo_root / "_bmad", home / "_bmad", dirs_exist_ok=True)
        shutil.copytree(planning_store.store_root(repo_root), planning_store.store_root(home), dirs_exist_ok=True)

    def changed_files(self, repo_root: Path, worktree_path: Path, *, base: str):
        # A worktree whose session committed shows its commits against the launch's baseline, and no uncommitted
        # work against its own head.
        if base == self.worktree_head_sha(worktree_path) != self.head_sha:
            return ()
        return super().changed_files(repo_root, worktree_path, base=base)


class RecordingHarness(FakeBuildHarness):
    """Records each launch's keyword arguments and the prompt the real adapter renders from them."""

    def __init__(self, checkout: Path) -> None:
        super().__init__()
        self.checkout = checkout
        self.launches: list[dict] = []
        self.first_status_at_second: list[str] = []

    def dispatch(self, worktree: Path, **kwargs):
        ticket = kwargs.get("ticket")
        prompt = (
            harness_bmadbuild._ticket_prompt(worktree, kwargs["project_slug"], ticket, kwargs["spec_path"])
            if ticket is not None
            else None
        )
        self.launches.append({**kwargs, "worktree": worktree, "prompt": prompt})
        if ticket == "7.2":
            rows = {row.ref: row.status for row in ticket_tree.read_statuses(self.checkout, _STEWARD)}
            self.first_status_at_second.append(rows["7.1"])
        return super().dispatch(worktree, **kwargs)


def _store(root: Path, *, second_after_first: bool = True) -> kit.BuiltStore:
    entries = [
        kit.Entry(1, "Ready one", v6_key="7-1-ready-one", story=_SURFACE),
        kit.Entry(2, "After the first", after=[1] if second_after_first else [], v6_key="7-2-after", story=_SURFACE),
        kit.Entry(3, "No surface declared", v6_key="7-3-no-surface", story={"difficulty": "low"}),
    ]
    built = kit.build_store(
        root, [kit.Initiative("marshal"), kit.Initiative(_STEWARD, [kit.Epic(7, "Steward", entries)])]
    )
    kit.install_tickets_script(root, _REPO)
    # The drain finds a live station by its folder under `_bmad-output/projects/` (its Tier-3 folder's parent); the
    # Tier-3 folder itself is not made.
    (root / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)
    return built


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "checkout"
    root.mkdir()
    _init_git_repo(root)
    monkeypatch.chdir(root)
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _STEWARD)
    _store(root)
    return root


class FakeLanding:
    """The verification and landing seam (``_attempt_harness_done_cap4``): records each call; ``marks_done`` writes
    the landed plan into the checkout at ``done``, as Story 139.6's landing will; ``fails`` refuses the landing."""

    def __init__(self, *, marks_done: bool = False, fails: bool = False) -> None:
        self.calls: list[dict] = []
        self.marks_done = marks_done
        self.fails = fails

    def __call__(self, **kwargs):
        self.calls.append(kwargs)
        if self.fails:
            return DispatchLandingVerdict.REFUSED, None, None
        if self.marks_done:
            ref = str(kwargs["story_key"])
            plan = dispatch_core.ticket_plan_path(kwargs["worktree"], _STEWARD, ref)
            assert plan is not None
            landed = kwargs["repo_root"] / plan.relative_to(kwargs["worktree"])
            landed.write_text(plan.read_text(encoding="utf-8").replace("status: built", "status: done"), "utf-8")
        return DispatchLandingVerdict.LANDED, "origin/main", None


def _dispatch(root: Path, story: str, *, vcs: TreeVcs, harness: RecordingHarness, process: ScriptProcess):
    return dispatch_cli.dispatch_once(
        slug=_STEWARD,
        story=story,
        fs=FakeFs(),
        vcs=vcs,
        build_harness=harness,
        process=process,
        policy_flags=_POLICY,
    )


def _codes(attempt) -> list[str]:
    return [f.code for f in attempt.findings if f.severity.value == "error"]


def _plan_text(status: str, *, followup: str = "false", reason: str | None = None) -> str:
    lines = ["---", "title: 'Ready one'", "type: chore", "ticket: 1", f"status: {status}"]
    lines.append(f"followup_review_recommended: {followup}")
    if reason is not None:
        lines.append(f'blocked_reason: "{reason}"')
    lines += ["---", "", "## Verification", "", "**Commands:**", "", "**Manual checks:**", "- none", ""]
    return "\n".join(lines)


def _no_mark(process: ScriptProcess) -> None:
    assert [call for call in process.script_calls if "mark" in call] == []


def _launched(root: Path, vcs: TreeVcs, harness: RecordingHarness, process: ScriptProcess) -> Path:
    attempt = _dispatch(root, "7.1", vcs=vcs, harness=harness, process=process)
    assert _codes(attempt) == [], attempt.findings
    return Path(str(attempt.data["spec_path"]))


# -- before any worktree -------------------------------------------------------------------------------------------


def test_a_reference_find_cannot_resolve_refuses_before_any_worktree(checkout: Path) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch(checkout, "7.9", vcs=vcs, harness=harness, process=process)
    assert _codes(attempt) == ["MRS-DISP-005"]
    assert "MRS-DISP-005" in REGISTERED_CODES
    assert "tickets.py find could not resolve it" in attempt.findings[-1].message
    assert vcs.added == [] and harness.launches == []


def test_a_ticket_whose_story_file_declares_no_surface_refuses_before_any_worktree(checkout: Path) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch(checkout, "7.3", vcs=vcs, harness=harness, process=process)
    assert _codes(attempt) == [dispatch_cli.TICKET_NOT_STARTABLE_CODE]
    assert dispatch_cli.TICKET_NOT_STARTABLE_CODE in REGISTERED_CODES
    assert "declares no `surface`" in attempt.findings[-1].message
    assert vcs.added == [] and harness.launches == []


def test_a_ticket_whose_prerequisite_is_not_done_refuses_before_any_worktree(checkout: Path) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch(checkout, "7.2", vcs=vcs, harness=harness, process=process)
    assert _codes(attempt) == [dispatch_cli.TICKET_NOT_STARTABLE_CODE]
    assert "waits on 7.1" in attempt.findings[-1].message
    assert vcs.added == [] and harness.launches == []


# -- the launch ------------------------------------------------------------------------------------------------


def test_the_prompt_names_the_initiative_folder_and_the_reference(checkout: Path) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    plan = _launched(checkout, vcs, harness, process)
    (launch,) = harness.launches
    assert launch["ticket"] == "7.1"
    folder = planning_store.initiative_dir(launch["worktree"], _STEWARD)
    assert "ticket 7.1" in launch["prompt"] and f"tickets.py find {folder} 7.1" in launch["prompt"]
    assert "planning-artifacts" not in launch["prompt"]
    assert plan.is_relative_to(launch["worktree"]) and not plan.exists()
    _no_mark(process)


def test_a_key_written_before_the_move_dispatches_its_ticket(checkout: Path) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch(checkout, "7-1-ready-one", vcs=vcs, harness=harness, process=process)
    assert _codes(attempt) == [], attempt.findings
    assert [launch["ticket"] for launch in harness.launches] == ["7.1"]


def test_the_journal_names_the_station_and_the_reference(checkout: Path) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)
    run_dir = dispatch_core.dispatch_run_dir(checkout, _STEWARD, str(attempt.data["run_id"]))
    entries = [json.loads(line) for line in (run_dir / "journal.jsonl").read_text().splitlines()]
    intent = next(e for e in entries if e["kind"] == dispatch_core.KIND_DISPATCH_LAUNCH and e["phase"] == "intent")
    assert intent["payload"]["station"] == _STEWARD
    assert intent["payload"]["ticket"] == "7.1"
    assert attempt.data["station"] == _STEWARD and attempt.data["ticket"] == "7.1"


def test_a_missing_tier3_folder_is_created_where_the_dispatch_writes_and_refuses_nothing(checkout: Path) -> None:
    tier3 = planning_store.execution_dir(checkout, _STEWARD)
    assert not tier3.exists()
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)
    assert _codes(attempt) == [], attempt.findings
    assert (tier3 / "dispatch-runs" / str(attempt.data["run_id"]) / "journal.jsonl").is_file()


# -- the result read from the plan -----------------------------------------------------------------------------


def test_a_built_plan_is_handed_to_the_landing_seam_and_still_reads_built(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    landing = FakeLanding()
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", landing)
    plan = _launched(checkout, vcs, harness, process)
    plan.write_text(_plan_text("built"), encoding="utf-8")

    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)

    assert len(landing.calls) == 1 and attempt.data.get("harness_done_land_only") is True
    assert len(harness.launches) == 1
    assert "status: built" in plan.read_text(encoding="utf-8")
    _no_mark(process)


def test_a_built_plan_whose_flag_is_true_goes_back_for_exactly_one_more_review(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    landing = FakeLanding()
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", landing)
    plan = _launched(checkout, vcs, harness, process)
    plan.write_text(_plan_text("built", followup="true"), encoding="utf-8")

    _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)
    assert len(harness.launches) == 2 and landing.calls == []
    assert "Plan (physical path): " in harness.launches[-1]["prompt"]

    # The review left the flag at `true` again: the ticket is not handed back a second time.
    _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)
    assert len(harness.launches) == 2 and len(landing.calls) == 1
    _no_mark(process)


def test_a_blocked_plan_reports_its_reason_and_is_never_landed_or_marked(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    landing = FakeLanding()
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", landing)
    plan = _launched(checkout, vcs, harness, process)
    plan.write_text(_plan_text("blocked", reason="the fixture blocks it"), encoding="utf-8")

    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)

    assert _codes(attempt) == ["MRS-DISP-045"]
    assert attempt.data["blocked_reason"] == "the fixture blocks it"
    assert "the fixture blocks it" in attempt.findings[-1].message
    assert landing.calls == [] and len(harness.launches) == 1
    _no_mark(process)


class BlameTreeVcs(TreeVcs):
    """``TreeVcs`` whose blame dates every line of a file by one commit."""

    def line_blame_facts(self, **_kwargs: object) -> dict[int, tuple[str, int]]:
        return dict.fromkeys(range(1, 100), ("c" * 40, 100))


@pytest.mark.parametrize(
    ("review", "code"),
    [
        ("- Level: medium\n- Verdict: PASS", None),
        ("- Two confirmed defects are open.\n- Verdict: FAIL", "MRS-DISP-063"),
        ("- Verdict: FAIL\n- Both are fixed.\n- Verdict: PASS", None),
        ("- Verdict: PASS\n\n## Re-review\n\n- Verdict: FAIL", "MRS-DISP-063"),
        ("- Verdict: PASS\n\n## Reviews\n\n- Verdict: FAIL", "MRS-DISP-063"),
        ("- Verdict: PASS\n- Verdict: FAIL, two confirmed defects are open", "MRS-DISP-074"),
        ("- Verdict: PASS\n- verdict: FAIL", "MRS-DISP-074"),
        ("- Verdict: PASS\n- Failed: two confirmed defects are open", "MRS-DISP-074"),
        ("- Failed: two confirmed defects are open\n- Tests: PASS", "MRS-DISP-074"),
        ("", "MRS-DISP-074"),
    ],
    ids=[
        "passed",
        "failed",
        "passed-again",
        "re-review",
        "reviews",
        "malformed",
        "lower-case",
        "prose-below-a-pass",
        "prose",
        "empty",
    ],
)
def test_a_built_result_file_is_landed_only_when_the_review_it_records_passed(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, review: str, code: str | None
) -> None:
    """Marshal Story 142.1 (MARSHL-CAP-314): the land gate reads the review from the review sections of the file a
    v7.3.0 build writes, ``<stem>-result.md``, and the refusal is journaled under the code the operator is shown."""
    vcs, harness, process = BlameTreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    landing = FakeLanding()
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", landing)
    result = _launched(checkout, vcs, harness, process)
    assert result.name.endswith("-result.md")
    result.write_text(
        '---\ntitle: "Ready one"\nticket: 1\nstatus: built\ninteractive: false\nreview: "medium"\n---\n\n'
        f"## Verification & AC Proof\n\n## Review\n\n{review}\n",
        encoding="utf-8",
    )

    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)

    assert _codes(attempt) == ([] if code is None else [code])
    assert len(landing.calls) == (1 if code is None else 0)
    assert len(harness.launches) == 1
    (journal,) = dispatch_core.dispatch_runs_dir(checkout, _STEWARD).glob("*/journal.jsonl")
    entries = [json.loads(line) for line in journal.read_text(encoding="utf-8").splitlines()]
    blocked = [entry["payload"]["code"] for entry in entries if entry["kind"] == dispatch_core.KIND_DISPATCH_BLOCKED]
    assert blocked == ([] if code is None else [code, code])


def _earlier_result(root: Path, body: str) -> Path:
    """The result file an earlier v7.3.0 build of steward 7.1 left in the checkout, at ``draft``."""
    (story,) = planning_store.initiative_dir(root, _STEWARD).glob("tickets/*/tickets/story-ready-one.md")
    result = story.with_name("story-ready-one-result.md")
    keys = 'title: "Ready one"\nticket: 1\nstatus: draft\ninteractive: false\nreview: "medium"\n'
    result.write_text(f"---\n{keys}---\n\n{body}", encoding="utf-8")
    return result


@pytest.mark.parametrize("commands", ["", "## Verification\n\n**Commands:**\n\n- `no-policy-runs-this-command`\n"])
def test_a_result_file_an_earlier_build_left_keeps_no_ticket_from_launching(checkout: Path, commands: str) -> None:
    """Marshal Story 142.4 (MARSHL-REQ-270): a ``-result.md`` binds to nothing before a launch, whatever it holds. The
    session to come writes the proof table again."""
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    result = _earlier_result(checkout, commands)

    attempt = _dispatch(checkout, "7.1", vcs=vcs, harness=harness, process=process)

    assert _codes(attempt) == []
    assert [Path(launch["spec_path"]).name for launch in harness.launches] == [result.name]


def test_the_stop_tickets_py_records_is_read_as_blocked(checkout: Path) -> None:
    """Marshal Story 142.1: a v7.3.0 build that stops before it recorded a baseline leaves what ``tickets.py mark
    --blocked`` writes into a new result file, and nothing else."""
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    result = _launched(checkout, vcs, harness, process)
    worktree = harness.launches[0]["worktree"]
    reason = 'the ticket says "A: B" and the code says C -- which is right?'
    ticket_tree.mark(worktree, _STEWARD, "7.1", "blocked", blocked_reason=reason, runner=process)
    text = result.read_text(encoding="utf-8")
    assert "baseline_revision" not in text and "## " not in text

    halt = supervisor_main._blocked_halt_reason(
        fs=FakeFs(),
        repo_root=checkout,
        slug=_STEWARD,
        story_key="7.1",
        worktree=worktree,
        git_facts=DispatchGitFacts("a" * 40, "a" * 40, (), branch_merged=False, story_merged_on_main=False),
    )
    assert halt == (reason, False)


# -- the drain -------------------------------------------------------------------------------------------------


def _drain(root: Path, cycles: int, *, vcs: TreeVcs, harness: RecordingHarness, process: ScriptProcess) -> None:
    built_plans: dict[str, Path] = {}
    for _ in range(cycles):
        dispatch_cli.execute_fleet_cycle(
            repo_root=root,
            mode=FleetCampaignMode.DRAIN_TO_ZERO,
            leave_remaining=0,
            campaign_blocked={},
            fs=FakeFs(),
            vcs=vcs,
            build_harness=harness,
            process=process,
            harness=FakeHarness({}),
            station=_STEWARD,
            explicit_stories=None,
            policy_flags=_POLICY,
            retry_environment_blocks=False,
        )
        # The session each launch started builds its ticket: the build leaves its plan at `built` and commits.
        for launch in harness.launches:
            plan = Path(launch["spec_path"])
            if launch["ticket"] not in built_plans and not plan.exists():
                plan.parent.mkdir(parents=True, exist_ok=True)
                plan.write_text(_plan_text("built").replace("ticket: 1", f"ticket: {launch['ticket'][2:]}"), "utf-8")
                built_plans[launch["ticket"]] = plan
                vcs.progressed_worktrees.add(str(launch["worktree"]))


def test_a_drain_runs_two_tickets_in_the_feed_s_order_the_second_after_the_first_reads_done(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    landing = FakeLanding(marks_done=True)
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", landing)

    _drain(checkout, 4, vcs=vcs, harness=harness, process=process)

    assert [launch["ticket"] for launch in harness.launches] == ["7.1", "7.2"]
    assert harness.first_status_at_second == ["done"]
    assert [str(call["story_key"]) for call in landing.calls][:1] == ["7.1"]
    _no_mark(process)


def test_a_drain_whose_landing_fails_never_starts_the_second_ticket(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    landing = FakeLanding(fails=True)
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", landing)

    _drain(checkout, 4, vcs=vcs, harness=harness, process=process)

    assert [launch["ticket"] for launch in harness.launches] == ["7.1"]
    assert landing.calls and all(str(call["story_key"]) == "7.1" for call in landing.calls)
    _no_mark(process)


def test_the_drain_plan_reads_a_ticket_as_dispatch_does_and_binds_its_verification_to_its_plan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """The 139.4 review's surviving mutant M18: the drain's binding reads the ticket's plan. A plan declaring a command
    the station's policy does not run is refused (``MRS-GATE-011``), which a binding read from anywhere else misses."""
    root = tmp_path / "checkout"
    root.mkdir()
    _init_git_repo(root)
    monkeypatch.chdir(root)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)

    def _forbidden(*_args, **_kwargs):
        raise AssertionError("the plan reached a launch/journal writer")

    monkeypatch.setattr(dispatch_cli, "dispatch_once", _forbidden)
    monkeypatch.setattr(dispatch_cli, "_journal_dispatch_wave", _forbidden)
    verification = "## Verification\n\n**Commands:**\n\n- `no-policy-runs-this-command`\n"
    entry = kit.Entry(1, "Planned one", v6_key="7-1-planned-one", story=_SURFACE, plan=kit.Plan(body=verification))
    kit.build_store(root, [kit.Initiative("marshal"), kit.Initiative(_STEWARD, [kit.Epic(7, "Steward", [entry])])])
    kit.install_tickets_script(root, _REPO)
    (root / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)

    _code, envelope = _drain_plan(root, ScriptProcess(), capsys)

    (station,) = envelope["data"]["stations"]
    assert station["next_story"] == "7.1", station
    # The ticket is resolved as dispatch resolves it: no refusal for a tracked story spec it has no use for.
    assert dispatch_cli.TICKET_NOT_FOUND_CODE not in json.dumps(envelope)
    assert "planning-artifacts" not in json.dumps(envelope)
    assert "MRS-GATE-011" in json.dumps(envelope)
    assert "no-policy-runs-this-command" in json.dumps(envelope)


def test_the_drain_plan_refuses_no_ticket_for_a_result_file_an_earlier_build_left(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Marshal Story 142.4 (MARSHL-REQ-270): the plan of a drain binds a ``-result.md`` to nothing, as the launch does."""
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    _earlier_result(checkout, "## Verification\n\n**Commands:**\n\n- `no-policy-runs-this-command`\n")

    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)

    (station,) = envelope["data"]["stations"]
    assert station["next_story"] == "7.1", station
    assert (station["would_dispatch"], station["refusals"]) == (True, [])
