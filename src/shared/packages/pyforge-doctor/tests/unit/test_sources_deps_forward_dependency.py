"""``gather_forward_dependency`` on the ticket tree (doctor Story 83.2; Story 6.7's port of forward_dependency_check).

Every tree here is a BMAD v7 program built under ``tmp_path`` by the testing kit's builder
(``pyforge.testing_kit.ticket_store``). The source reads each entry's ``after`` in build order (epics as
``tickets.toml`` lists them, entries as written) through the store adapter, and counts a prerequisite as met only when
its plan reads ``done``: a ``built`` one is not, whatever ``tickets.py`` makes of it (Epic 83's HARD boundaries, as
marshal's Epic 139 holds). It pins what the v6 port established, on the new store:

  * only a forward wait is judged (an entry waiting on one later in build order), and only while it is unmet;
  * coverage is keyed on an ``after`` that resolves to an entry or an epic, never on its presence alone;
  * NO-DISPATCH is decided first and is REPORTED, not merely counted;
  * the coverage line is always emitted, including on a red run.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Source
from pyforge.doctor.sources.deps import ACTIONABLE_STATUSES, gather_forward_dependency


def _store(root: Path, *epics: kit.Epic) -> kit.BuiltStore:
    return kit.build_store(root, (kit.Initiative(name="doctor", epics=epics), kit.Initiative(name="guild")))


def _epic(number: int, *entries: kit.Entry) -> kit.Epic:
    return kit.Epic(id=number, title=f"Epic {number}", entries=entries)


def _entry(number: int, title: str, *, after: tuple[object, ...] = (), status: str | None = None) -> kit.Entry:
    """An entry with no plan (``planned``) when ``status`` is ``None``, else with a plan at ``status``."""
    plan = kit.Plan(status=status) if status is not None else None
    return kit.Entry(
        id=number, title=title, after=after, v6_key=f"1-{number}-{title.lower().replace(' ', '-')}", plan=plan
    )


def _by_check(findings, check):
    return [f for f in findings if f.check == check]


def _coverage(findings):
    (coverage,) = _by_check(findings, "coverage")
    assert findings[-1] is coverage
    return coverage


# --- the Then of Story 83.2 -------------------------------------------------------------------------------------------


def test_a_tree_in_build_order_passes(tmp_path: Path) -> None:
    """Each entry waits only on one before it: nothing is forward, whatever the earlier entry's status."""
    _store(tmp_path, _epic(1, _entry(1, "First", status="built"), _entry(2, "Second", after=(1,))))
    findings = gather_forward_dependency(tmp_path)
    assert not _by_check(findings, "forward-dep")
    assert _coverage(findings).evidence["measured"] == 1


def _waiting_tree(root: Path, later_status: str | None) -> list:
    """Entry 1.1 waits on entry 1.2, which comes after it in build order."""
    _store(root, _epic(1, _entry(1, "Waiting", after=("1.2",)), _entry(2, "Later", status=later_status)))
    return list(gather_forward_dependency(root))


def test_an_entry_waiting_on_a_later_entry_with_no_plan_is_reported(tmp_path: Path) -> None:
    findings = _waiting_tree(tmp_path, None)
    (fail,) = _by_check(findings, "forward-dep")
    assert fail.status is DoctorStatus.FAIL
    assert fail.source is Source.FORWARD_DEPENDENCY
    assert fail.evidence["station"] == "pyforge-doctor"
    assert fail.evidence["story"] == "1.1"
    assert fail.evidence["v6_key"] == "1-1-waiting"
    assert fail.evidence["forward"] == ["1.2"]
    assert fail.evidence["ledger_status"] == "planned"
    assert _coverage(findings).evidence["measured"] == 1


def test_the_same_wait_on_a_later_entry_whose_plan_reads_built_is_reported(tmp_path: Path) -> None:
    (fail,) = _by_check(_waiting_tree(tmp_path, "built"), "forward-dep")
    assert fail.evidence["forward"] == ["1.2"]
    assert "built" in fail.message


def test_the_same_wait_passes_once_the_later_entrys_plan_reads_done(tmp_path: Path) -> None:
    findings = _waiting_tree(tmp_path, "done")
    assert not _by_check(findings, "forward-dep")
    assert _coverage(findings).evidence["measured"] == 1


# --- the defect it exists to catch, on the ticket tree -------------------------------------------------------------


def test_a_wait_on_an_entry_of_a_later_epic_is_forward(tmp_path: Path) -> None:
    _store(tmp_path, _epic(1, _entry(1, "Waiting", after=("2.1",))), _epic(2, _entry(1, "Later", status="in-review")))
    (fail,) = _by_check(gather_forward_dependency(tmp_path), "forward-dep")
    assert (fail.evidence["story"], fail.evidence["forward"], fail.evidence["forward_epics"]) == ("1.1", ["2.1"], ["2"])


@pytest.mark.parametrize("status", ["in-progress", "in-review", "built", "blocked", "done"])
def test_a_forward_wait_of_an_entry_that_is_not_actionable_is_not_reported(tmp_path: Path, status: str) -> None:
    """The fix the v6 check named: an entry set ``blocked`` (or already started) cannot be dispatched early."""
    _store(tmp_path, _epic(1, _entry(1, "Waiting", after=("1.2",), status=status), _entry(2, "Later")))
    assert not _by_check(gather_forward_dependency(tmp_path), "forward-dep")


def test_a_forward_wait_of_an_actionable_entry_is_reported(tmp_path: Path) -> None:
    """``backlog`` (a story file, no plan) and ``ready-for-dev`` (a plan) are actionable, as ``planned`` is."""
    backlog = kit.Entry(id=1, title="Backlog", after=("1.3",), story={})
    ready = kit.Entry(id=2, title="Ready", after=("1.3",), plan=kit.Plan(status="ready-for-dev"))
    _store(tmp_path, _epic(1, backlog, ready, _entry(3, "Later")))
    fails = _by_check(gather_forward_dependency(tmp_path), "forward-dep")
    assert [(f.evidence["story"], f.evidence["ledger_status"]) for f in fails] == [
        ("1.1", "backlog"),
        ("1.2", "ready-for-dev"),
    ]


def test_a_wait_on_a_whole_later_epic_is_met_only_when_each_of_its_entries_is_done(tmp_path: Path) -> None:
    def run(*later: kit.Entry) -> list:
        root = tmp_path / str(len(list(tmp_path.iterdir())))
        _store(root, _epic(1, _entry(1, "Waiting", after=("epic-epic-2",))), _epic(2, *later))
        return _by_check(gather_forward_dependency(root), "forward-dep")

    assert run(_entry(1, "A", status="done"), _entry(2, "B", status="built"))
    assert not run(_entry(1, "A", status="done"), _entry(2, "B", status="done"))
    assert run()  # an epic with no entry is never met: that shape would make an unreadable tree look green


# --- coverage classes ------------------------------------------------------------------------------------------------


def test_an_after_that_names_nothing_reports_partial_not_measured(tmp_path: Path) -> None:
    _store(tmp_path, _epic(1, _entry(1, "Waiting", after=("9.9",)), _entry(2, "Second", after=(1,))))
    findings = gather_forward_dependency(tmp_path)
    (partial,) = _by_check(findings, "partial")
    assert partial.status is DoctorStatus.WARN
    assert (partial.evidence["readable"], partial.evidence["total"]) == (1, 2)
    assert partial.evidence["examples"] == ["1.1: 9.9"]
    assert _coverage(findings).evidence["measured"] == 0


def test_no_dispatch_is_reported_and_wins_over_partial(tmp_path: Path) -> None:
    _store(tmp_path, _epic(1, _entry(1, "Done", after=("9.9",), status="done"), _entry(2, "Built", status="built")))
    findings = gather_forward_dependency(tmp_path)
    (nd,) = _by_check(findings, "no-dispatch")
    assert nd.status is DoctorStatus.OK
    assert nd.evidence["ledger_stories"] == 2
    assert not _by_check(findings, "partial")
    assert not _by_check(findings, "unmeasured")


def test_entries_with_no_after_and_work_remaining_report_unmeasured(tmp_path: Path) -> None:
    _store(tmp_path, _epic(1, _entry(1, "One"), _entry(2, "Two")))
    findings = gather_forward_dependency(tmp_path)
    (un,) = _by_check(findings, "unmeasured")
    assert un.status is DoctorStatus.WARN
    assert _coverage(findings).evidence["unmeasured"] == 1


def test_an_initiative_that_cannot_be_read_is_unmeasured_and_hides_no_other(tmp_path: Path) -> None:
    built = kit.build_store(
        tmp_path,
        (
            kit.Initiative(name="doctor", epics=(_epic(1, _entry(1, "Waiting", after=("1.2",)), _entry(2, "Later")),)),
            kit.Initiative(name="marshal", epics=(_epic(1, _entry(1, "Any")),)),
        ),
    )
    (built.epics["marshal:1"] / "tickets" / "tickets.toml").write_text("[[entry]\nid = 1\n", encoding="utf-8")
    findings = gather_forward_dependency(tmp_path)
    assert [f.evidence["station"] for f in _by_check(findings, "forward-dep")] == ["pyforge-doctor"]
    (un,) = _by_check(findings, "unmeasured")
    assert un.evidence["station"] == "pyforge-marshal"
    assert "cannot be read" in un.message


# --- envelope / degradation ------------------------------------------------------------------------------------------


def test_coverage_finding_is_emitted_even_on_a_red_run(tmp_path: Path) -> None:
    findings = _waiting_tree(tmp_path, None)
    assert _by_check(findings, "forward-dep")
    assert _coverage(findings).status is DoctorStatus.OK


def test_a_tree_with_no_store_warns_rather_than_raising(tmp_path: Path) -> None:
    findings = gather_forward_dependency(tmp_path)
    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.WARN
    assert findings[0].check == "coverage"
    assert findings[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True  # Story 56.4: a cannot-evaluate WARN carries it


def test_every_finding_carries_the_source_tag(tmp_path: Path) -> None:
    assert all(f.source is Source.FORWARD_DEPENDENCY for f in _waiting_tree(tmp_path, None))


# --- the restated constant -------------------------------------------------------------------------------------------


def test_actionable_statuses_is_the_expected_literal() -> None:
    """Guards the value locally. Equality with the INSTALLED harness is asserted
    by the meta-suite's test_actionable_statuses_conformance.py (AD-13) — that
    one needs bmad_loop, which Doctor's lean env deliberately does not carry."""
    assert ACTIONABLE_STATUSES == frozenset({"backlog", "ready-for-dev"})
