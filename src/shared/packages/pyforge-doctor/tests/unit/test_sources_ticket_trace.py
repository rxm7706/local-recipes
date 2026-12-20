"""Doctor Stories 83.11 and 84.3 (DOCTOR-CAP-105, DOCTOR-CAP-107): ``ticket-trace`` relays v7's coverage trace and the
tree flags of ``tickets.py status`` for each initiative, the reports read together, and fails a pull request on every
gap (Story 84.3 made the source a gate and retired its baseline).

Two halves in one module. The unmarked cases build a store with the testing kit under ``tmp_path`` and put a fake in
place of ``cli_bridge.run_argv`` that answers with reports shaped as the script writes them, so they read nothing
outside the package. The cases marked ``live_tree`` run Doctor's checkout copy of the ticket tree's script over
kit-built stores, so the script itself reads each tree (the Story's Then). None of the cases reads this repository's
store, so none depends on its counts; the one test over it, that the source reads it at all, is in
``test_live_sources_ticket_trace.py``.
"""

from __future__ import annotations

import json
import subprocess
import sys
from collections.abc import Mapping
from importlib import resources
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor import cli_bridge
from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from pyforge.doctor.sources import store, ticket_trace
from pyforge.doctor.sources.__main__ import main as sources_main

_OK = "ticket-trace"
_UNDECLARED = "ticket-trace-undeclared"
_UNAVAILABLE = "ticket-trace-unavailable"
_UNEVALUABLE = "ticket-trace-unevaluable"
_ATLAS = "initiative-pyforge-atlas"
_GUILD = "initiative-pyforge-guild"

#: Every class code, one per class of gap the two reports carry.
_CLASS_CODES = (
    "ticket-trace-uncovered",
    "ticket-trace-epic-uncovered",
    "ticket-trace-dangling",
    "ticket-trace-covers-drift",
    "ticket-trace-dangling-invariant",
    "ticket-trace-unmapped-okr",
    "ticket-trace-missing-context",
    "ticket-trace-plan-missing-id",
    "ticket-trace-plan-missing-context",
    "ticket-trace-unpinned-after",
    "ticket-trace-undeclared-after",
    "ticket-trace-order-conflict",
)


def _requirements(*lines: str) -> str:
    return "## Requirements\n\n" + "".join(f"- {line}\n" for line in lines)


def _build(root: Path, atlas: kit.Initiative, guild: kit.Initiative | None = None) -> Path:
    kit.build_store(root, (atlas, guild or kit.Initiative("guild")))
    return root


def _by(findings: tuple[Finding, ...], initiative: str) -> list[Finding]:
    return [finding for finding in findings if finding.evidence.get("initiative") == initiative]


def _checks(findings: list[Finding]) -> list[str]:
    return [finding.check for finding in findings]


# -- the package half: a fake script --------------------------------------------------------------------------------


def _trace(folder: str, **lists: object) -> dict[str, object]:
    report: dict[str, object] = {
        "folder": folder,
        "container_type": "initiative",
        "declared_ids": [],
        "parked_ids": [],
        "uncovered_ids": [],
        "dangling_covers": [],
        "covers_drift": [],
        "declared_okrs": [],
        "unmapped_okrs": [],
        "okr_coverage": {},
        "declared_invariants": [],
        "epics": [],
        "clean": True,
    }
    report.update(lists)
    return report


def _epic(folder: str, **lists: object) -> dict[str, object]:
    report: dict[str, object] = {
        "folder": folder,
        "container_type": "epic",
        "declared_ids": [],
        "parked_ids": [],
        "uncovered_ids": [],
        "dangling_covers": [],
        "dangling_invariants": [],
        "covers_drift": [],
        "declared_okrs": [],
        "unmapped_okrs": [],
        "okr_coverage": {},
        "declared_invariants": [],
        "missing_context": [],
        "plan_coverage": [],
        "clean": True,
        "refined": True,
    }
    report.update(lists)
    return report


def _status(folder: str, **lists: object) -> dict[str, object]:
    report: dict[str, object] = {
        "store": "kit",
        "folder": folder,
        "tickets": [],
        "counts": {},
        "unpinned_after": [],
        "undeclared_after": [],
        "order_conflict": [],
    }
    report.update(lists)
    return report


class _Script:
    """In place of ``cli_bridge.run_argv``: the answer for each (initiative folder, command), a report or an
    ``(exit, stdout, stderr)``; every call recorded."""

    def __init__(self, answers: Mapping[tuple[str, str], object]) -> None:
        self.answers = answers
        self.calls: list[tuple[list[str], Path]] = []

    def __call__(self, argv: list[str], *, cwd: Path, timeout: float = 120.0) -> tuple[int, str, str]:
        self.calls.append((list(argv), cwd))
        answer = self.answers[(Path(argv[-1]).name, argv[-2])]
        if isinstance(answer, tuple):
            return answer
        return 0, json.dumps(answer), ""


def _clean_answers() -> dict[tuple[str, str], object]:
    return {
        (_ATLAS, "trace"): _trace(_ATLAS),
        (_ATLAS, "status"): _status(_ATLAS),
        (_GUILD, "trace"): _trace(_GUILD),
        (_GUILD, "status"): _status(_GUILD),
    }


class _Fake:
    """A fake script in Doctor's checkout: ``install`` puts in place of ``cli_bridge.run_argv`` a ``_Script`` with the
    answers given."""

    def __init__(self, script_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
        self.script_path = script_path
        self._monkeypatch = monkeypatch

    def install(self, answers: Mapping[tuple[str, str], object]) -> _Script:
        script = _Script(answers)
        self._monkeypatch.setattr(cli_bridge, "run_argv", script)
        return script


@pytest.fixture
def fake(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> _Fake:
    """A fake script in place of Doctor's checkout copy."""
    script_path = tmp_path / "checkout" / "tickets.py"
    monkeypatch.setattr(store, "checkout_tickets_script", lambda start=None: script_path)
    return _Fake(script_path, monkeypatch)


def test_a_report_that_declares_none_of_three_requirement_lines_is_undeclared_with_no_ok_row(
    tmp_path: Path, fake: _Fake
) -> None:
    root = _build(
        tmp_path,
        kit.Initiative("atlas", body=_requirements("ATLAS-CAP-1: one", "ATLAS-CAP-2: two", "ATLAS-CAP-3: three")),
    )
    fake.install(_clean_answers())  # the trace declares no id and reads clean: true

    atlas = _by(ticket_trace.gather(root), "pyforge-atlas")

    assert _checks(atlas) == [_UNDECLARED]
    assert (atlas[0].status, atlas[0].evidence["declared"], atlas[0].evidence["requirement_lines"]) == (
        DoctorStatus.FAIL,
        0,
        3,
    )
    assert atlas[0].message.startswith("pyforge-atlas: the trace declares 0 ids")


def test_a_report_that_declares_more_ids_than_the_ticket_has_lines_is_undeclared_with_no_ok_row(
    tmp_path: Path, fake: _Fake
) -> None:
    """Doctor Story 83.12 (the review of Story 83.11): a trace that declares more ids than the initiative ticket holds
    requirement lines is not the ticket's report either, whichever way the counts differ."""
    root = _build(tmp_path, kit.Initiative("atlas", body=_requirements("ATLAS-CAP-1: one")))
    answers = _clean_answers()
    answers[(_ATLAS, "trace")] = _trace(_ATLAS, declared_ids=["ATLAS-CAP-1", "ATLAS-CAP-2", "ATLAS-CAP-3"])
    fake.install(answers)

    atlas = _by(ticket_trace.gather(root), "pyforge-atlas")

    assert _checks(atlas) == [_UNDECLARED]
    assert (atlas[0].status, atlas[0].evidence["declared"], atlas[0].evidence["requirement_lines"]) == (
        DoctorStatus.FAIL,
        3,
        1,
    )
    assert atlas[0].message.startswith("pyforge-atlas: the trace declares 3 ids")


def test_each_class_of_gap_is_one_fail_led_by_the_initiative_and_its_count(tmp_path: Path, fake: _Fake) -> None:
    root = _build(tmp_path, kit.Initiative("atlas", body=_requirements("ATLAS-CAP-1: one", "ATLAS-CAP-2: two")))
    answers = _clean_answers()
    answers[(_ATLAS, "trace")] = _trace(
        _ATLAS,
        declared_ids=["ATLAS-CAP-1", "ATLAS-CAP-2"],
        uncovered_ids=["ATLAS-CAP-2"],
        dangling_covers=[{"ref": "epic-a", "missing": ["NOPE-CAP-9"]}],
        covers_drift=[{"ref": "epic-a", "file": "epic-a.md", "entry": ["ATLAS-CAP-1"], "leaf": []}],
        unmapped_okrs=["O1"],
        epics=[
            _epic(
                "epic-a",
                declared_ids=["ATLAS-REQ-1"],
                uncovered_ids=["ATLAS-REQ-1"],
                dangling_invariants=[{"ref": "1.1", "missing": ["INV-1"]}],
                missing_context=[{"ref": "1.1", "missing": ["docs/gone.md"]}],
                plan_coverage=[
                    {"ref": "1.1", "plan": "p-plan.md", "missing_ids": ["ATLAS-CAP-1"], "missing_context": ["d.md"]},
                    {
                        "ref": 2,
                        "plan": "q-plan.md",
                        "missing_ids": ["ATLAS-CAP-2"],
                        "missing_context": [],
                        "legacy_done": True,
                    },
                ],
            )
        ],
        clean=False,
    )
    answers[(_ATLAS, "status")] = _status(
        _ATLAS,
        unpinned_after=[{"epic": "epic-a", "after": "epic-b", "needs": ""}],
        undeclared_after=[{"epic": "epic-b", "after": "epic-a", "ref": "2.1", "names": 12}],
        order_conflict=[{"epic": "epic-a", "after": "epic-b"}],
    )
    fake.install(answers)

    atlas = _by(ticket_trace.gather(root), "pyforge-atlas")

    assert _checks(atlas) == list(_CLASS_CODES)
    for finding in atlas:
        assert finding.status is DoctorStatus.FAIL
        assert finding.message.startswith("pyforge-atlas: 1 "), finding.message
        assert finding.evidence["count"] == 1
        assert not {"new", "baseline"} & set(finding.evidence)
    gaps = {finding.check: finding.evidence["gaps"] for finding in atlas}
    # A plan the script marks legacy_done is clean by the script's own rule.
    assert gaps["ticket-trace-plan-missing-id"] == ["1.1 ATLAS-CAP-1"]
    assert gaps["ticket-trace-epic-uncovered"] == ["epic-a ATLAS-REQ-1"]
    assert gaps["ticket-trace-undeclared-after"] == ["2.1 12"]
    assert _checks(_by(ticket_trace.gather(root), "guild")) == [_OK]


@pytest.mark.parametrize(
    "answer",
    [
        (1, "", '{"error": "a tickets.toml that does not parse"}'),
        # Doctor Story 83.12 (the review of Story 83.11): a run that exits 1 is no report even when it printed one.
        (1, json.dumps(_trace(_ATLAS)), ""),
        (2, "", '{"error": "the store refuses"}'),
        (0, "this is not JSON", ""),
        (0, "[]", ""),
        (0, json.dumps({"folder": _ATLAS}), ""),
    ],
    ids=["exit-1", "exit-1-with-a-report", "exit-2", "not-json", "not-an-object", "not-a-trace"],
)
def test_a_run_that_gives_no_report_is_unavailable_with_no_ok_row(
    tmp_path: Path, fake: _Fake, answer: tuple[int, str, str]
) -> None:
    root = _build(tmp_path, kit.Initiative("atlas"))
    answers = _clean_answers()
    answers[(_ATLAS, "trace")] = answer
    fake.install(answers)

    findings = ticket_trace.gather(root)
    (atlas,) = _by(findings, "pyforge-atlas")

    assert (atlas.check, atlas.status, atlas.evidence[UNEVALUABLE_EVIDENCE_KEY]) == (
        _UNAVAILABLE,
        DoctorStatus.WARN,
        True,
    )
    assert _checks(_by(findings, "guild")) == [_OK]


_NO_REPORT = [
    (1, "", '{"error": "a tickets.toml that does not parse"}'),
    (2, "", '{"error": "the store refuses"}'),
    (0, "this is not JSON", ""),
    (0, "[]", ""),
]


@pytest.mark.parametrize("answer", _NO_REPORT, ids=["exit-1", "exit-2", "not-json", "not-an-object"])
def test_a_run_that_gives_no_report_is_a_fail_under_fail_unevaluable_and_keeps_its_check(
    tmp_path: Path, fake: _Fake, answer: tuple[int, str, str]
) -> None:
    """Story 84.3 (DOCTOR-CAP-107): the blocking step's option turns the cannot-read WARN into a FAIL, so a script that
    gives no report cannot pass the step on a WARN."""
    root = _build(tmp_path, kit.Initiative("atlas"))
    answers = _clean_answers()
    answers[(_ATLAS, "trace")] = answer
    fake.install(answers)

    findings = ticket_trace.gather(root, unevaluable_fails=True)
    (atlas,) = _by(findings, "pyforge-atlas")

    assert (atlas.check, atlas.status, atlas.evidence[UNEVALUABLE_EVIDENCE_KEY]) == (
        _UNAVAILABLE,
        DoctorStatus.FAIL,
        True,
    )
    assert _checks(_by(findings, "guild")) == [_OK]


def test_a_script_absent_from_doctors_checkout_is_one_fail_under_fail_unevaluable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _build(tmp_path, kit.Initiative("atlas"))

    def absent(start: Path | None = None) -> Path:
        raise FileNotFoundError("no ticket tree script in a checkout above /site-packages")

    monkeypatch.setattr(store, "checkout_tickets_script", absent)

    (finding,) = ticket_trace.gather(root, unevaluable_fails=True)

    assert (finding.check, finding.status, finding.evidence[UNEVALUABLE_EVIDENCE_KEY]) == (
        _UNAVAILABLE,
        DoctorStatus.FAIL,
        True,
    )


def test_a_tree_with_no_store_and_an_unexpected_error_are_each_one_fail_under_fail_unevaluable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    (no_store,) = ticket_trace.gather(tmp_path, unevaluable_fails=True)

    def broken(target: Path) -> tuple[Finding, ...]:
        raise RuntimeError("a bug")

    monkeypatch.setattr(ticket_trace, "_gather", broken)
    (raised,) = ticket_trace.gather(tmp_path, unevaluable_fails=True)

    assert (no_store.check, no_store.status) == (_UNEVALUABLE, DoctorStatus.FAIL)
    assert (raised.check, raised.status, raised.evidence["exception"]) == (
        _UNAVAILABLE,
        DoctorStatus.FAIL,
        "RuntimeError",
    )


def test_the_dispatcher_exits_2_on_a_gap_and_0_on_a_clean_tree_with_one_ok_row_for_each_initiative(
    tmp_path: Path, fake: _Fake, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Story 84.3 (DOCTOR-REQ-40): the exit code of ``ticket-trace --json`` follows the findings, over a fake script."""
    root = _build(tmp_path, kit.Initiative("atlas", body=_requirements("ATLAS-CAP-1: one")))
    monkeypatch.chdir(root)
    gap = _clean_answers()
    gap[(_ATLAS, "trace")] = _trace(_ATLAS, declared_ids=["ATLAS-CAP-1"], uncovered_ids=["ATLAS-CAP-1"], clean=False)
    fake.install(gap)

    assert sources_main(["ticket-trace", "--json"]) == 2
    failed = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"]) for row in failed if row["evidence"]["initiative"] == "pyforge-atlas"] == [
        ("ticket-trace-uncovered", "fail")
    ]

    clean = _clean_answers()
    clean[(_ATLAS, "trace")] = _trace(_ATLAS, declared_ids=["ATLAS-CAP-1"])
    fake.install(clean)

    assert sources_main(["ticket-trace", "--json"]) == 0
    rows = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"], row["evidence"]["initiative"]) for row in rows] == [
        (_OK, "ok", "pyforge-atlas"),
        (_OK, "ok", "guild"),
    ]


def test_a_report_that_is_not_json_exits_2_under_fail_unevaluable_and_stays_the_unavailable_warn_without_it(
    tmp_path: Path, fake: _Fake, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    root = _build(tmp_path, kit.Initiative("atlas"))
    monkeypatch.chdir(root)
    answers = _clean_answers()
    answers[(_ATLAS, "trace")] = (0, "this is not JSON", "")
    fake.install(answers)

    assert sources_main(["ticket-trace", "--json", "--fail-unevaluable"]) == 2
    flagged = [row for row in json.loads(capsys.readouterr().out) if row["check"] == _UNAVAILABLE]
    assert [(row["status"], row["evidence"]["unevaluable"]) for row in flagged] == [("fail", True)]

    assert sources_main(["ticket-trace", "--json"]) == 0
    bare = [row for row in json.loads(capsys.readouterr().out) if row["check"] == _UNAVAILABLE]
    assert [(row["status"], row["evidence"]["unevaluable"]) for row in bare] == [("warn", True)]


def test_the_source_keeps_no_baseline_and_the_package_ships_none() -> None:
    """Story 84.3 (DOCTOR-CAP-107): nothing may be baselined once the count is zero, so the mechanism is retired."""
    assert not {"load_baseline", "closed_rows", "BaselineUnreadable", "gaps", "TraceUnavailable"} & set(
        dir(ticket_trace)
    )
    assert not resources.files("pyforge.doctor").joinpath("data", "ticket-trace-baseline.json").is_file()


def test_the_script_is_doctors_checkout_copy_run_with_the_target_as_project_root(tmp_path: Path, fake: _Fake) -> None:
    root = _build(tmp_path, kit.Initiative("atlas"))
    script = fake.install(_clean_answers())

    ticket_trace.gather(root)

    expected = {
        (
            sys.executable,
            str(fake.script_path),
            "--project-root",
            str(root.resolve()),
            command,
            str(store.initiative_folder(root, name).resolve()),
        )
        for name in ("atlas", "guild")
        for command in ("trace", "status")
    }
    assert {tuple(argv) for argv, _cwd in script.calls} == expected
    assert {cwd for _argv, cwd in script.calls} == {fake.script_path.parent}


def test_a_script_absent_from_doctors_checkout_is_one_unavailable_warn(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _build(tmp_path, kit.Initiative("atlas"))

    def absent(start: Path | None = None) -> Path:
        raise FileNotFoundError("no ticket tree script in a checkout above /site-packages")

    monkeypatch.setattr(store, "checkout_tickets_script", absent)

    (finding,) = ticket_trace.gather(root)

    assert (finding.check, finding.status, finding.evidence[UNEVALUABLE_EVIDENCE_KEY]) == (
        _UNAVAILABLE,
        DoctorStatus.WARN,
        True,
    )


def test_a_tree_with_no_store_is_one_unevaluable_warn(tmp_path: Path) -> None:
    (finding,) = ticket_trace.gather(tmp_path)

    assert (finding.source, finding.check, finding.status) == (Source.TICKET_TRACE, _UNEVALUABLE, DoctorStatus.WARN)


def test_an_unexpected_error_degrades_to_one_warn(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def broken(target: Path) -> tuple[Finding, ...]:
        raise RuntimeError("a bug")

    monkeypatch.setattr(ticket_trace, "_gather", broken)

    (finding,) = ticket_trace.gather(tmp_path)

    assert (finding.check, finding.status) == (_UNAVAILABLE, DoctorStatus.WARN)


# -- the live-tree half: Doctor's checkout copy of the script reads kit-built trees ----------------------------------


def _story(entry_id: int, title: str, covers: tuple[str, ...], plan_body: str) -> kit.Entry:
    return kit.Entry(
        id=entry_id, title=title, covers=covers, story={}, plan=kit.Plan(status="in-progress", body=plan_body)
    )


def _clean_atlas() -> kit.Initiative:
    """An initiative whose one requirement an epic and an entry cover and whose plan names it: no gap of any class."""
    return kit.Initiative(
        "atlas",
        body=_requirements("ATLAS-CAP-1: The store shall list each ticket."),
        epics=(
            kit.Epic(
                1,
                "First epic",
                covers=("ATLAS-CAP-1",),
                entries=(_story(1, "One story", ("ATLAS-CAP-1",), "Builds ATLAS-CAP-1."),),
            ),
        ),
    )


@pytest.mark.live_tree
def test_a_clean_tree_is_one_ok_row_for_each_initiative(tmp_path: Path) -> None:
    atlas = kit.Initiative(
        "atlas",
        body=_requirements("ATLAS-CAP-1: The store shall list each ticket."),
        epics=(
            kit.Epic(
                1,
                "First epic",
                covers=("ATLAS-CAP-1",),
                entries=(_story(1, "One story", ("ATLAS-CAP-1",), "Builds ATLAS-CAP-1."),),
            ),
        ),
    )
    root = _build(tmp_path, atlas)

    findings = ticket_trace.gather(root)

    assert [(f.check, f.evidence["initiative"]) for f in findings] == [(_OK, "pyforge-atlas"), (_OK, "guild")]
    assert all(f.status is DoctorStatus.OK for f in findings)


@pytest.mark.live_tree
def test_one_uncovered_requirement_and_one_plan_that_covers_none_are_two_fails(tmp_path: Path) -> None:
    atlas = kit.Initiative(
        "atlas",
        body=_requirements("ATLAS-CAP-1: The store shall list each ticket.", "ATLAS-CAP-2: The store shall sort."),
        epics=(
            kit.Epic(
                1,
                "First epic",
                covers=("ATLAS-CAP-1",),
                entries=(_story(1, "One story", ("ATLAS-CAP-1",), "Nothing is named here."),),
            ),
        ),
    )
    root = _build(tmp_path, atlas)

    uncovered, plan = _by(ticket_trace.gather(root), "pyforge-atlas")

    assert (uncovered.check, uncovered.status, uncovered.evidence["gaps"]) == (
        "ticket-trace-uncovered",
        DoctorStatus.FAIL,
        ["ATLAS-CAP-2"],
    )
    assert (plan.check, plan.status, plan.evidence["gaps"]) == (
        "ticket-trace-plan-missing-id",
        DoctorStatus.FAIL,
        ["1.1 ATLAS-CAP-1"],
    )


@pytest.mark.live_tree
def test_a_cover_of_an_id_another_initiative_declares_is_a_cover_there_and_one_neither_declares_is_dangling(
    tmp_path: Path,
) -> None:
    atlas = kit.Initiative(
        "atlas",
        body=_requirements("ATLAS-CAP-1: The store shall list each ticket."),
        epics=(
            kit.Epic(
                1,
                "First epic",
                covers=("ATLAS-CAP-1", "GUILD-CAP-1", "NOPE-CAP-9"),
                entries=(_story(1, "One story", ("ATLAS-CAP-1",), "Builds ATLAS-CAP-1."),),
            ),
        ),
    )
    guild = kit.Initiative("guild", body=_requirements("GUILD-CAP-1: The guild shall keep one chain."))
    root = _build(tmp_path, atlas, guild)

    findings = ticket_trace.gather(root)

    (dangling,) = _by(findings, "pyforge-atlas")
    assert (dangling.check, dangling.status, dangling.evidence["gaps"]) == (
        "ticket-trace-dangling",
        DoctorStatus.FAIL,
        ["epic-first-epic NOPE-CAP-9"],
    )
    # The script, run for one initiative at a time, calls both covers dangling and the guild's id uncovered.
    assert (dangling.evidence["count"], dangling.evidence["script_count"]) == (1, 2)
    assert _checks(_by(findings, "guild")) == [_OK]


@pytest.mark.live_tree
def test_the_dispatcher_exits_2_on_a_fixture_with_gaps_and_0_on_a_clean_one(tmp_path: Path) -> None:
    atlas = kit.Initiative(
        "atlas",
        body=_requirements("ATLAS-CAP-1: The store shall list each ticket.", "ATLAS-CAP-2: The store shall sort."),
        epics=(
            kit.Epic(
                1,
                "First epic",
                covers=("ATLAS-CAP-1",),
                entries=(_story(1, "One story", ("ATLAS-CAP-1",), "Nothing is named here."),),
            ),
        ),
    )
    root = _build(tmp_path, atlas)

    result = subprocess.run(
        [sys.executable, "-m", "pyforge.doctor.sources", "ticket-trace", "--json"],
        cwd=root,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )

    assert result.returncode == 2, result.stderr
    rows = json.loads(result.stdout)
    assert {row["check"] for row in rows if row["status"] == "fail"} == {
        "ticket-trace-uncovered",
        "ticket-trace-plan-missing-id",
    }
    assert not [row for row in rows if row["status"] == "warn"]

    clean = _build(tmp_path / "clean", _clean_atlas())

    result = subprocess.run(
        [sys.executable, "-m", "pyforge.doctor.sources", "ticket-trace", "--json"],
        cwd=clean,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )

    assert result.returncode == 0, result.stderr
    assert [(row["check"], row["evidence"]["initiative"]) for row in json.loads(result.stdout)] == [
        (_OK, "pyforge-atlas"),
        (_OK, "guild"),
    ]
