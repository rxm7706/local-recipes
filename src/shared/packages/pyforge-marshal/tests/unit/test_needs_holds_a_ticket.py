"""A dependency on another station's story holds a ticket back (marshal Story 139.5, MARSHL-CAP-308).

Live half: ``marshal factory drain --plan`` and ``marshal factory dispatch`` run on a kit-built store of two
initiatives into which the checkout's own ``_bmad/method/scripts/tickets.py`` is installed (run with this
environment's interpreter, as ``test_drain_reads_the_ticket_tree.py`` runs it), so ``ready_to_start`` is the script's
own answer: the script never reads a ``needs:`` line, and marshal holds the ticket. The last case holds the tracked
store: every ``needs:`` line in every initiative of the program resolves.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import FakeBuildHarness, FakeFs, FakeHarness, _init_git_repo
from test_dispatch_runs_one_ticket import FakeLanding, RecordingHarness, TreeVcs, _plan_text
from test_dispatch_runs_one_ticket import _codes as _error_codes
from test_dispatch_runs_one_ticket import _dispatch as _dispatch_one
from test_drain_reads_the_ticket_tree import ScriptProcess
from test_drain_reads_the_ticket_tree import _plan as _drain_plan

from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.cli.dispatch import add_factory_drain_subparser, run_fleet_drain
from pyforge.marshal.cli.drain_plan import render_plan_text
from pyforge.marshal.core import spec_deps
from pyforge.marshal.core.findings import REGISTERED_CODES

pytestmark = pytest.mark.live_tree

_REPO = Path(__file__).resolve().parents[6]
_STEWARD = "pyforge-steward"
_SURFACE = {"surface": ["src/steward/**"], "difficulty": "low"}


def _store(root: Path, target_status: str) -> None:
    """Marshal's initiative holds the target ``5.1`` at ``target_status``; steward's ``7.1`` needs it, ``7.2`` names
    a station no initiative answers, ``7.3`` a reference marshal's initiative lacks, ``7.4`` writes a line that names
    no ticket, and ``7.5`` needs nothing."""
    marshal = [
        kit.Entry(1, "Marshal target", ledger_key="5-1-marshal-target", story=_SURFACE, plan=kit.Plan(target_status))
    ]
    steward = [
        kit.Entry(1, "Held by marshal", notes=["needs: marshal:5.1"], ledger_key="7-1-held", story=_SURFACE),
        kit.Entry(2, "Unknown station", notes=["needs: nowhere:5.1"], ledger_key="7-2-unknown-station", story=_SURFACE),
        kit.Entry(3, "Unknown reference", notes=["needs: marshal:5.9"], ledger_key="7-3-unknown-ref", story=_SURFACE),
        kit.Entry(4, "No ticket named", notes=["needs: marshal 5.1"], ledger_key="7-4-no-ticket", story=_SURFACE),
        kit.Entry(5, "Free to start", notes=["a note that is no needs line"], ledger_key="7-5-free", story=_SURFACE),
    ]
    kit.build_store(
        root,
        [
            kit.Initiative("marshal", [kit.Epic(5, "Marshal epic", marshal)]),
            kit.Initiative(_STEWARD, [kit.Epic(7, "Steward epic", steward)]),
        ],
    )
    kit.install_tickets_script(root, _REPO)
    (root / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "checkout"
    root.mkdir()
    _init_git_repo(root)
    monkeypatch.chdir(root)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)
    return root


def _forbid_launches(monkeypatch: pytest.MonkeyPatch) -> None:
    def _forbidden(*_args, **_kwargs):
        raise AssertionError("the plan reached a launch/journal writer")

    monkeypatch.setattr(dispatch_cli, "dispatch_once", _forbidden)
    monkeypatch.setattr(dispatch_cli, "_journal_dispatch_wave", _forbidden)


def _target_plan(root: Path) -> Path:
    (row,) = [row for row in ticket_tree.read_statuses(root, "marshal") if row.ref == "5.1"]
    assert row.plan is not None
    return row.plan


@pytest.mark.parametrize("target_status", ["in-review", "built"])
def test_a_ticket_whose_target_is_not_done_is_held_and_named_with_the_target_and_its_status_then_starts_once_done(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], target_status: str
) -> None:
    _store(checkout, target_status)
    _forbid_launches(monkeypatch)

    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)
    (station,) = envelope["data"]["stations"]
    held = {row["story"]: row for row in station["tickets"]["held"]}
    assert held["7.1"] == {
        "story": "7.1",
        "waiting_on": [f"marshal:5.1 ({target_status})"],
        "needs": [{"target": "marshal:5.1", "status": target_status}],
    }
    assert "7.1" not in station["tickets"]["startable"] and station["next_story"] == "7.5"

    plan = _target_plan(checkout)
    plan.write_text(re.sub(r"^status: .*$", "status: done", plan.read_text(encoding="utf-8"), flags=re.M), "utf-8")
    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)
    (station,) = envelope["data"]["stations"]
    assert "7.1" not in {row["story"] for row in station["tickets"]["held"]}
    assert station["tickets"]["startable"][:1] == ["7.1"] and station["next_story"] == "7.1"


def test_the_text_plan_names_each_held_ticket_with_its_target_and_status(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _store(checkout, "in-review")
    _forbid_launches(monkeypatch)
    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)
    text = render_plan_text(envelope["verdict"], envelope["data"], [])
    assert "held 7.1: waits on marshal:5.1 (in-review)" in text


def test_a_dispatch_of_a_held_ticket_refuses_with_a_registered_code_before_any_worktree(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _store(checkout, "in-review")
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _STEWARD)
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()

    attempt = _dispatch_one(checkout, "7.1", vcs=vcs, harness=harness, process=process)

    assert _error_codes(attempt) == [dispatch_cli.TICKET_NOT_STARTABLE_CODE]
    assert dispatch_cli.TICKET_NOT_STARTABLE_CODE in REGISTERED_CODES
    message = attempt.findings[-1].message
    assert "marshal:5.1 (in-review)" in message and "needs:" in message
    assert vcs.added == [] and harness.launches == []


@pytest.mark.parametrize(
    ("story", "named"),
    [("7.2", "nowhere:5.1"), ("7.3", "marshal:5.9"), ("7.4", "needs: marshal 5.1")],
)
def test_a_line_naming_an_unknown_station_or_reference_is_a_registered_finding_never_a_pass(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], story: str, named: str
) -> None:
    _store(checkout, "done")
    _forbid_launches(monkeypatch)
    _code, envelope = _drain_plan(checkout, ScriptProcess(), capsys)
    (station,) = envelope["data"]["stations"]

    assert story not in station["tickets"]["startable"]
    held = {row["story"]: row for row in station["tickets"]["held"]}
    assert held[story]["needs"] == [{"target": named, "status": spec_deps.UNRESOLVED_STATUS}]
    naming = [f for f in envelope["findings"] if f["code"] == "MRS-IDENT-001" and named in f["message"]]
    assert naming and f"steward:{story}" in naming[0]["message"]
    assert "MRS-IDENT-001" in REGISTERED_CODES


# -- Story 139.9's deferral 2, carried here: the drain plan reads whether the follow-up review ran ----------------


def _plan_on(root: Path, vcs: TreeVcs, capsys: pytest.CaptureFixture[str]) -> dict:
    parser = argparse.ArgumentParser(prog="marshal-factory")
    add_factory_drain_subparser(parser.add_subparsers(dest="verb"))
    args = parser.parse_args(
        [
            "drain",
            "--plan",
            "--format",
            "json",
            "--max-in-flight",
            "1",
            "--mode",
            "drain_to_zero",
            "--station",
            _STEWARD,
        ]
    )
    run_fleet_drain(
        args, fs=FakeFs(), vcs=vcs, build_harness=FakeBuildHarness(), process=ScriptProcess(), harness=FakeHarness({})
    )
    (station,) = json.loads(capsys.readouterr().out)["data"]["stations"]
    return station


def test_the_drain_plan_lands_a_built_plan_only_once_its_follow_up_review_ran(
    checkout: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A ``built`` plan whose ``followup_review_recommended`` is ``true`` goes back for one review; the drain plan says
    so until the ticket's latest journal entry records that review, and then says the ticket lands (land-only), as a
    dispatch does (``cli/drain_plan.py``'s ``followup_pass_ran``; Story 139.9's second deferral)."""
    _store(checkout, "done")
    monkeypatch.setenv("BMAD_ACTIVE_PROJECT", _STEWARD)
    monkeypatch.setattr(dispatch_cli, "_attempt_harness_done_cap4", FakeLanding())
    vcs, harness, process = TreeVcs(checkout), RecordingHarness(checkout), ScriptProcess()
    attempt = _dispatch_one(checkout, "7.1", vcs=vcs, harness=harness, process=process)
    assert _error_codes(attempt) == [], attempt.findings
    plan = Path(str(attempt.data["spec_path"]))
    plan.write_text(_plan_text("built", followup="true"), encoding="utf-8")
    # The session built the ticket and committed: its run did not fail.
    vcs.progressed_worktrees.add(str(harness.launches[-1]["worktree"]))

    before = _plan_on(checkout, vcs, capsys)
    assert before["next_story"] == "7.1" and "7.1" not in before["land_only"], before

    _dispatch_one(checkout, "7.1", vcs=vcs, harness=harness, process=process)
    assert len(harness.launches) == 2, "the follow-up review did not run"

    after = _plan_on(checkout, vcs, capsys)
    assert "7.1" in after["land_only"], after


@pytest.mark.parametrize("initiative", planning_store.initiatives())
def test_every_needs_line_of_the_tracked_store_resolves(initiative: str) -> None:
    statuses = {
        name: {row.ref: row.status for row in ticket_tree.read_statuses(_REPO, name)}
        for name in planning_store.initiatives()
    }
    notes = dispatch_cli.ticket_notes(_REPO, initiative)
    assert set(notes) <= set(statuses[initiative]), f"{initiative}: a note names no ticket of the reader's rows"
    unresolved = []
    for ref, lines in notes.items():
        needs, unreadable = spec_deps.ticket_needs(lines)
        unresolved += [f"{initiative}:{ref}: {line}" for line in unreadable]
        unresolved += [
            f"{initiative}:{ref}: needs {need.target}"
            for need in needs
            if spec_deps.need_status(need, statuses) == spec_deps.UNRESOLVED_STATUS
        ]
    assert unresolved == []


def test_the_tracked_store_holds_needs_lines_to_judge() -> None:
    total = sum(
        len(spec_deps.ticket_needs(lines)[0])
        for initiative in planning_store.initiatives()
        for lines in dispatch_cli.ticket_notes(_REPO, initiative).values()
    )
    assert total >= 250, f"only {total} `needs:` lines read; the reader is hollow"
