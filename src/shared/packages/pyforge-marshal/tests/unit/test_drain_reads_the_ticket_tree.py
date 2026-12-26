"""A drain reads its stories from the ticket tree (marshal Story 139.4, MARSHL-CAP-307).

Live half: ``marshal factory drain --plan`` runs on a kit-built store into which the checkout's own
``_bmad/method/scripts/tickets.py`` is installed, so the build order, ``ready_to_start`` and ``ready_to_refine`` are
the script's own answers, never a fake's. The script runs with this environment's interpreter (it needs only PyYAML)
in place of ``uv run``, so no run reaches the network. The last case holds the tracked store: in each of the nine
initiatives every ``ledger_key`` maps to exactly one reference.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import ProcessResult
from pyforge.testing_kit import ticket_store as kit
from test_dispatch_fleet import FakeBuildHarness, FakeFs, FakeHarness, FakeProcess, FakeVcs, _init_git_repo

from pyforge.marshal.cli import dispatch as dispatch_cli
from pyforge.marshal.cli.dispatch import add_factory_drain_subparser, run_fleet_drain
from pyforge.marshal.core import dispatch_fleet

pytestmark = pytest.mark.live_tree

_REPO = Path(__file__).resolve().parents[6]
_STEWARD = "pyforge-steward"
_SURFACE = {"surface": ["src/steward/**"], "difficulty": "low"}


class ScriptProcess(FakeProcess):
    """``FakeProcess``, except that a call of ``tickets.py`` runs the installed script for real with this interpreter,
    whichever runner ``pyforge.core.ticket_tree`` chose (``<python> <tickets.py> ...`` or ``uv run <tickets.py> ...``)."""

    def __init__(self) -> None:
        super().__init__(alive=False)
        self.script_calls: list[list[str]] = []

    def run(self, argv, *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        argv = list(argv)
        script = argv[2:] if argv[:2] == ["uv", "run"] else argv[1:]
        if script and script[0].endswith("tickets.py"):
            self.script_calls.append(argv)
            done = subprocess.run(
                [sys.executable, *script], cwd=cwd, capture_output=True, text=True, timeout=120, check=False
            )
            return ProcessResult(returncode=done.returncode, stdout=done.stdout, stderr=done.stderr)
        return super().run(argv, cwd=cwd, timeout_s=timeout_s)


def _store(root: Path) -> kit.BuiltStore:
    entries = [
        kit.Entry(1, "Done first", ledger_key="7-1-done-first", story=_SURFACE, plan=kit.Plan("done")),
        kit.Entry(2, "Built not landed", ledger_key="7-2-built-not-landed", story=_SURFACE, plan=kit.Plan("built")),
        kit.Entry(3, "After the done one", after=[1], ledger_key="7-3-after-the-done-one", story=_SURFACE),
        kit.Entry(4, "After the built one", after=[2], ledger_key="7-4-after-the-built-one", story=_SURFACE),
        kit.Entry(5, "A bug to refine", type="bug", ledger_key="7-5-a-bug-to-refine", story={}),
        kit.Entry(
            6, "No surface declared", after=[1], ledger_key="7-6-no-surface-declared", story={"difficulty": "low"}
        ),
        kit.Entry(7, "Parked by a ledger key", after=[1], ledger_key="7-7-parked-by-a-ledger-key", story=_SURFACE),
        kit.Entry(8, "Free to start", ledger_key="7-8-free-to-start", story=_SURFACE),
    ]
    built = kit.build_store(
        root,
        [kit.Initiative("marshal"), kit.Initiative(_STEWARD, [kit.Epic(7, "Steward drains", entries)])],
    )
    kit.install_tickets_script(root, _REPO)
    (root / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)
    queue = planning_store.initiative_dir(root, "marshal") / dispatch_fleet.QUEUE_CONFIG_FILENAME
    queue.write_text(
        "order_overrides: {}\nskip_policies:\n"
        f"  - station: {_STEWARD}\n    story: 7-7-parked-by-a-ledger-key\n    reason: parked by hand\n",
        encoding="utf-8",
    )
    return built


@pytest.fixture
def plan_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    _init_git_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)

    def _forbidden(*_args, **_kwargs):
        raise AssertionError("the plan reached a launch/journal writer")

    monkeypatch.setattr(dispatch_cli, "dispatch_once", _forbidden)
    monkeypatch.setattr(dispatch_cli, "_journal_dispatch_wave", _forbidden)
    _store(tmp_path)
    return tmp_path


def _plan(root: Path, process: ScriptProcess, capsys: pytest.CaptureFixture[str]) -> tuple[int, dict]:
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
    code = run_fleet_drain(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(root),
        build_harness=FakeBuildHarness(),
        process=process,
        harness=FakeHarness({}),
    )
    return code, json.loads(capsys.readouterr().out)


def _script_next(root: Path) -> dict:
    return ticket_tree.next_tickets(root, _STEWARD, runner=ScriptProcess())


def test_drain_plan_lists_the_startable_tickets_in_the_scripts_build_order(
    plan_env: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    ready = [row["ref"] for row in _script_next(plan_env)["ready_to_start"]]
    # The script counts a built prerequisite as met; the drain does not.
    assert "7.4" in ready and "7.6" in ready

    process = ScriptProcess()
    _code, envelope = _plan(plan_env, process, capsys)
    (station,) = envelope["data"]["stations"]
    tickets = station["tickets"]
    assert tickets["startable"] == [ref for ref in ready if ref not in ("7.4", "7.6")]
    assert station["next_story"] == next(ref for ref in tickets["startable"] if ref != "7.7")
    assert {"story": "7.4", "waiting_on": ["7.2"]} in tickets["held"]
    assert tickets["ready_to_refine"] == ["7.5"]
    assert process.script_calls, "the feed never ran the ticket tree's script"
    assert all("--project-root" in call for call in process.script_calls)


def test_a_startable_ticket_with_no_declared_surface_is_named_and_never_started(
    plan_env: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _code, envelope = _plan(plan_env, ScriptProcess(), capsys)
    (station,) = envelope["data"]["stations"]
    assert station["tickets"]["no_surface"] == ["7.6"]
    assert "7.6" not in station["tickets"]["startable"]
    assert station["next_story"] != "7.6"
    assert all(row["story"] != "7.6" for row in station["evaluated"])


def test_a_skip_policy_written_with_a_ledger_key_still_skips_its_ticket(
    plan_env: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _code, envelope = _plan(plan_env, ScriptProcess(), capsys)
    (station,) = envelope["data"]["stations"]
    assert {"story": "7.7", "reason": "parked by hand", "basis": "declared skip policy"} in station["skipped"]
    assert station["next_story"] != "7.7"
    assert not [f for f in envelope["findings"] if f["code"] == "MRS-IDENT-001"]


def test_the_feed_s_statuses_match_the_readers_rows(plan_env: Path) -> None:
    feed = dispatch_cli.read_station_ticket_feed(plan_env, _STEWARD, process=ScriptProcess())
    reader = {row.ref: row.status for row in ticket_tree.read_statuses(plan_env, _STEWARD)}
    assert dict(feed.statuses) == reader
    assert feed.total == len(reader) == 8
    assert feed.findings == ()
    assert feed.ledger_keys["7-7-parked-by-a-ledger-key"] == "7.7"


@pytest.mark.parametrize("initiative", planning_store.initiatives())
def test_every_ledger_key_of_the_tracked_store_maps_to_exactly_one_reference(initiative: str) -> None:
    if not planning_store.initiative_dir(_REPO, initiative).is_dir():
        pytest.fail(f"initiative {initiative!r} is not in the tracked store")
    keys = ticket_tree.ledger_keys(_REPO, initiative)
    refs = [row.ref for row in ticket_tree.read_statuses(_REPO, initiative)]
    assert len(refs) == len(set(refs)), f"{initiative}: a reference names two tickets"
    assert len(set(keys.values())) == len(keys), f"{initiative}: two ledger keys name one reference"
    assert set(keys.values()) <= set(refs)


def test_drain_plan_stories_plans_a_ticket_with_no_ledger_key_and_refuses_a_reference_that_names_none(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Marshal Story 139.28 (DW-steward-165-12): the ``--stories`` preflight reads the ticket where the tree keeps
    it, so a kit-built ticket with no ``ledger_key`` is planned, never ``MRS-DISP-004``; a
    reference no ticket answers still refuses with ``MRS-DISP-032``."""
    _init_git_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)

    def _forbidden(*_args, **_kwargs):
        raise AssertionError("the plan reached a launch/journal writer")

    monkeypatch.setattr(dispatch_cli, "dispatch_once", _forbidden)
    monkeypatch.setattr(dispatch_cli, "_journal_dispatch_wave", _forbidden)
    entry = kit.Entry(1, "No ledger key", story=_SURFACE)
    kit.build_store(tmp_path, [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward drains", [entry])])])
    kit.install_tickets_script(tmp_path, _REPO)
    (tmp_path / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)
    parser = argparse.ArgumentParser(prog="marshal-factory")
    add_factory_drain_subparser(parser.add_subparsers(dest="verb"))

    def _stories(stories: str) -> tuple[int, dict]:
        args = parser.parse_args(
            ["drain", "--plan", "--format", "json", "--max-in-flight", "1", "--mode", "drain_to_zero",
             "--station", _STEWARD, "--stories", stories]
        )  # fmt: skip
        code = run_fleet_drain(
            args,
            fs=FakeFs(),
            vcs=FakeVcs(tmp_path),
            build_harness=FakeBuildHarness(),
            process=ScriptProcess(),
            harness=FakeHarness({}),
        )
        return code, json.loads(capsys.readouterr().out)

    _code, envelope = _stories("7.1")
    assert not [f for f in envelope["findings"] if f["code"] == "MRS-DISP-004"]
    (station,) = envelope["data"]["stations"]
    assert station["backlog"] == ["7.1"]

    code, envelope = _stories("7.9")
    assert [f for f in envelope["findings"] if f["code"] == "MRS-DISP-032"]
    assert code == 4


@pytest.mark.parametrize(
    ("stories", "reason"),
    [
        ("7.2", "it waits on 7.1, and a prerequisite counts only when it is done"),
        ("7.3", "its story file declares no `surface` (operator ruling 2026-12-07 (ag)), so its scope is unknown"),
    ],
)
def test_drain_plan_stories_refuses_a_ticket_the_launch_would_not_start_as_the_launch_does(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], stories: str, reason: str
) -> None:
    """Marshal Story 139.28, review round 1 (D1): ``drain --plan --stories`` refuses a ticket the feed does not list
    as startable with the launch's own code and reason (``MRS-DISP-070``, ``_not_startable_reason``): one whose
    prerequisite is not done, and one whose story file declares no surface. The plan read both as ``dispatch``."""
    _init_git_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)

    def _forbidden(*_args, **_kwargs):
        raise AssertionError("the plan reached a launch/journal writer")

    monkeypatch.setattr(dispatch_cli, "dispatch_once", _forbidden)
    monkeypatch.setattr(dispatch_cli, "_journal_dispatch_wave", _forbidden)
    entries = [
        kit.Entry(1, "Open first", story=_SURFACE),
        kit.Entry(2, "After the open one", after=[1], story=_SURFACE),
        kit.Entry(3, "No surface declared", story={"difficulty": "low"}),
    ]
    kit.build_store(tmp_path, [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward drains", entries)])])
    kit.install_tickets_script(tmp_path, _REPO)
    (tmp_path / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)
    parser = argparse.ArgumentParser(prog="marshal-factory")
    add_factory_drain_subparser(parser.add_subparsers(dest="verb"))
    args = parser.parse_args(
        ["drain", "--plan", "--format", "json", "--max-in-flight", "1", "--mode", "drain_to_zero",
         "--station", _STEWARD, "--stories", stories]
    )  # fmt: skip

    code = run_fleet_drain(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=ScriptProcess(),
        harness=FakeHarness({}),
    )
    envelope = json.loads(capsys.readouterr().out)

    (station,) = envelope["data"]["stations"]
    assert station["next_story"] == stories and station["would_dispatch"] is False
    (refusal,) = [r for r in station["refusals"] if r["code"] == dispatch_cli.TICKET_NOT_STARTABLE_CODE]
    assert refusal["reason"] == f"ticket {_STEWARD}:{stories} is not startable: {reason}"
    (finding,) = [f for f in envelope["findings"] if f["code"] == "MRS-DRAINPLAN-001"]
    assert dispatch_cli.TICKET_NOT_STARTABLE_CODE in finding["message"] and reason in finding["message"]
    assert not [f for f in envelope["findings"] if "dispatches it anyway" in f["message"]]
    assert code == 4


def _plan_stories_on_ledger_keyed_tickets(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], stories: str
) -> tuple[int, dict]:
    """``drain --plan --stories <stories>`` on three kit-built steward tickets that carry a ``ledger_key``: 7.1 startable,
    7.2 after the open 7.1, 7.3 with no declared surface. The installed ``tickets.py`` answers the feed."""
    _init_git_repo(tmp_path)
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("BMAD_ACTIVE_PROJECT", raising=False)

    def _forbidden(*_args, **_kwargs):
        raise AssertionError("the plan reached a launch/journal writer")

    monkeypatch.setattr(dispatch_cli, "dispatch_once", _forbidden)
    monkeypatch.setattr(dispatch_cli, "_journal_dispatch_wave", _forbidden)
    if not planning_store.store_root(tmp_path).exists():
        entries = [
            kit.Entry(1, "Open one", ledger_key="7-1-open-one", story=_SURFACE),
            kit.Entry(2, "After", after=[1], ledger_key="7-2-after", story=_SURFACE),
            kit.Entry(3, "No surface", ledger_key="7-3-no-surface", story={"difficulty": "low"}),
        ]
        kit.build_store(tmp_path, [kit.Initiative(_STEWARD, [kit.Epic(7, "Steward drains", entries)])])
        kit.install_tickets_script(tmp_path, _REPO)
        (tmp_path / "_bmad-output" / "projects" / _STEWARD).mkdir(parents=True, exist_ok=True)
    parser = argparse.ArgumentParser(prog="marshal-factory")
    add_factory_drain_subparser(parser.add_subparsers(dest="verb"))
    args = parser.parse_args(
        ["drain", "--plan", "--format", "json", "--max-in-flight", "1", "--mode", "drain_to_zero",
         "--station", _STEWARD, "--stories", stories]
    )  # fmt: skip
    code = run_fleet_drain(
        args,
        fs=FakeFs(),
        vcs=FakeVcs(tmp_path),
        build_harness=FakeBuildHarness(),
        process=ScriptProcess(),
        harness=FakeHarness({}),
    )
    return code, json.loads(capsys.readouterr().out)


@pytest.mark.parametrize(
    ("ledger_key", "ref", "outcome", "codes"),
    [
        ("7-1-open-one", "7.1", (True, 0), []),
        ("7-2-after", "7.2", (False, 4), ["MRS-DISP-070"]),
        ("7-3-no-surface", "7.3", (False, 4), ["MRS-DISP-070"]),
    ],
)
def test_drain_plan_stories_reads_a_ticket_named_by_its_ledger_key_as_it_reads_its_reference(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    ledger_key: str,
    ref: str,
    outcome: tuple[bool, int],
    codes: list[str],
) -> None:
    """Marshal Story 139.28, review round 2 (E1): ``drain --plan`` resolves a ``--stories`` ledger key
    through the initiative's ``ledger_key`` before ``tickets.py find``, as the launch does: the ledger key of a ticket
    plans exactly as its reference does."""
    planned: dict[str, tuple[bool, int, list[str]]] = {}
    for stories in (ledger_key, ref):
        code, envelope = _plan_stories_on_ledger_keyed_tickets(tmp_path, monkeypatch, capsys, stories)
        (station,) = envelope["data"]["stations"]
        planned[stories] = (station["would_dispatch"], code, sorted(r["code"] for r in station["refusals"]))
    assert planned[ledger_key] == planned[ref] == (*outcome, codes)
