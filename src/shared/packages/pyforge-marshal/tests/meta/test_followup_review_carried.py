"""Meta-test: every ``done`` plan with ``followup_review_recommended: true`` is carried in its own station's
deferred-work ledger (Story 66.2, MARSHL-CAP-275; on the ticket tree since steward Story 165.9)."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store

from pyforge.marshal.core.deferred_work import followup_review_orphans

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    # tests/meta -> tests -> pyforge-marshal -> packages -> shared -> src -> repo root
    return Path(__file__).resolve().parents[6]


def list_followup_review_orphans(repo_root: Path | None = None) -> list[tuple[str, str]]:
    """Every (station, plan basename) whose plan is ``done`` and flagged and that no ledger row carries.

    Steward Story 165.9: the stories live as plans on the ticket tree (``ticket_tree.read_statuses``), and each
    station's ledger sits in its initiative folder. A row carries a plan by the plan's own basename (what a landing
    since the move writes) or by its v6 spec's, ``spec-<v6 key>.md`` (what the rows written before the move name)."""
    if repo_root is None:
        repo_root = _repo_root()
    orphans: list[tuple[str, str]] = []
    for station in planning_store.initiatives():
        folder = planning_store.initiative_dir(repo_root, station)
        if station == "guild" or not folder.is_dir():
            continue
        ledger_path = folder / "deferred-work-ledger.md"
        ledger_text = ledger_path.read_text(encoding="utf-8") if ledger_path.is_file() else ""
        for row in ticket_tree.read_statuses(repo_root, station):
            if row.plan is None:
                continue
            text = row.plan.read_text(encoding="utf-8")
            names = [row.plan.name] + ([f"spec-{row.v6_key}.md"] if row.v6_key else [])
            if all(followup_review_orphans(spec_basename=n, spec_text=text, ledger_text=ledger_text) for n in names):
                orphans.append((station, row.plan.name))
    return orphans


def test_no_done_and_flagged_plan_is_uncarried_across_the_eight_stations():
    orphans = list_followup_review_orphans()
    assert orphans == [], f"uncarried follow-up recommendations: {orphans!r}"


def test_a_flagged_done_plan_is_an_orphan_until_a_row_carries_it(tmp_path: Path) -> None:
    flagged = Plan("done", {"followup_review_recommended": True})
    entries = (Entry(1, "Demo", v6_key="1-1-demo", plan=flagged), Entry(2, "New", plan=flagged))

    def build(root: Path, ledger: str) -> Path:
        build_store(root, [Initiative("marshal", deferred_work=ledger, epics=(Epic(1, "One", entries=entries),))])
        return root

    assert sorted(name for _, name in list_followup_review_orphans(build(tmp_path / "none", "# Ledger\n"))) == [
        "story-demo-plan.md",
        "story-new-plan.md",
    ]

    rows = "".join(
        f"\n### DW-FRR-1-{n}: x\n\n- source_spec: `{name}`\n  origin: dispatch-followup-review\n"
        for n, name in ((1, "spec-1-1-demo.md"), (2, "story-new-plan.md"))
    )
    assert list_followup_review_orphans(build(tmp_path / "both", "# Ledger\n" + rows)) == []
