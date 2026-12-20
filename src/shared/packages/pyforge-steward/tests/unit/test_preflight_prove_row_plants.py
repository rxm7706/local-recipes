"""Prove-rows after the fold moved the ledgers: the station scope, a move commit that also fixes a row, and a moved row that gains a second fixed line (the green-g2 review's plants, kept as tests)."""

from __future__ import annotations

from pathlib import Path

import test_preflight_prove_row as T

from pyforge.steward import prove_row

_BETA_LEDGER = "/".join(
    ("_bmad-output", "program-pyforge", "tickets", "initiative-pyforge-beta", "deferred-work-ledger.md")
)
_BETA_V6 = "/".join(("_bmad-output", "projects", "pyforge-beta", "planning-artifacts", "deferred-work-ledger.md"))
_FIXED_LINE = f"2026-12-01 — fixed: `{T._ALPHA}/core.py:3`; `tests/test_core.py::test_answer`"


def _beta_ledger(ident: str) -> str:
    return (
        "# Deferred work\n\n"
        f"## {ident}: a finding\n- location: `{T._ALPHA}/core.py`\n  status: resolved\n"
        f"  resolution: {_FIXED_LINE}\n"
    )


class _Cross(T._Fix):
    """Base holds another station's ledger (at ``beta_path``) with ``DW-x-shared`` fixed with the very same line."""

    beta_path = _BETA_LEDGER

    def __init__(self, tmp_path: Path, rows: tuple[str, ...]) -> None:
        self.extra = True
        super().__init__(tmp_path, {T._CORE_PY: T._CORE_FIXED, T._TESTS_PY: T._TEST_ANSWER}, rows)

    def commit(self, message: str) -> str:
        if getattr(self, "extra", False):
            T._write(self.path, self.beta_path, _beta_ledger("DW-x-shared"))
        return super().commit(message)


class _CrossV6(_Cross):
    beta_path = _BETA_V6


def test_plant_row_new_in_this_station_but_fixed_in_another_stations_base_ledger_is_judged(tmp_path: Path) -> None:
    for cls, sub in ((_Cross, "a"), (_CrossV6, "b")):
        d = tmp_path / sub
        d.mkdir()
        fix = cls(d, ("DW-x-shared",))
        fix.close("DW-x-shared", "test_answer")
        # make the alpha fixed line byte-identical to beta's
        fix.rows["DW-x-shared"] = [_FIXED_LINE]
        fix.commit("fix it in alpha")
        report, rows = T._lane(fix)
        assert sorted(rows) == ["DW-x-shared"], (cls, report["message"])


def test_plant_move_commit_that_also_fixes_a_new_row_is_judged(tmp_path: Path) -> None:
    fix = T._Moved(tmp_path, ("DW-v-held", "DW-v-new"), fixed_at_base=("DW-v-held",))
    fix.put({T._CORE_PY: T._OTHER_FIXED, T._TESTS_PY: T._TEST_OTHER})
    fix.close("DW-v-new", "test_other")
    moved = fix.move()  # moves the ledger and writes the new fixed line in one commit
    report, rows = T._lane(fix)
    assert sorted(rows) == ["DW-v-new"], report["message"]
    assert rows["DW-v-new"]["exit_code"] == prove_row.EXIT_PROVED, rows["DW-v-new"]["message"]
    assert rows["DW-v-new"]["fix_commits"] == [moved]


def test_plant_move_commit_that_rewrites_a_fixed_line_is_judged(tmp_path: Path) -> None:
    fix = T._Moved(tmp_path, ("DW-v-held", "DW-v-refixed"), fixed_at_base=("DW-v-held", "DW-v-refixed"))
    fix.put({T._CORE_PY: T._OTHER_FIXED, T._TESTS_PY: T._TEST_OTHER})
    fix.rows["DW-v-refixed"] = []
    fix.close("DW-v-refixed", "test_other")
    moved = fix.move()
    report, rows = T._lane(fix)
    assert sorted(rows) == ["DW-v-refixed"], report["message"]
    row = rows["DW-v-refixed"]
    assert row["exit_code"] == prove_row.EXIT_PROVED, row["message"]
    assert row["nodes"] == ["tests/test_core.py::test_other"] and row["fix_commits"] == [moved], row


def test_plant_row_fixed_inside_range_on_store_ledger_no_move(tmp_path: Path) -> None:
    fix = T._Fix(tmp_path, {T._CORE_PY: T._CORE_BASE, T._TESTS_PY: T._TEST_ANSWER}, ("DW-s-new", "DW-s-open"))
    fix.put({T._CORE_PY: T._CORE_FIXED})
    fix.close("DW-s-new", "test_answer")
    fix.commit("fix")
    report, rows = T._lane(fix)
    assert sorted(rows) == ["DW-s-new"], report["message"]
    assert report["exit_code"] == prove_row.EXIT_PROVED


def test_plant_second_fixed_line_added_to_a_moved_held_row_is_judged(tmp_path: Path) -> None:
    fix = T._Moved(tmp_path, ("DW-v-held",), fixed_at_base=("DW-v-held",))
    fix.move()
    fix.put({T._CORE_PY: T._OTHER_FIXED, T._TESTS_PY: T._TEST_OTHER})
    fix.close("DW-v-held", "test_other")  # appends a second fixed value, old one kept
    fix.commit("re-cite with a new line")
    report, rows = T._lane(fix)
    assert sorted(rows) == ["DW-v-held"], report["message"]


def test_plant_row_fixed_on_v6_ledger_inside_range_then_moved(tmp_path: Path) -> None:
    """decision 2: the known limit. Record what the lane says (must not be a silent exit 0 with the row skipped)."""
    fix = T._Moved(tmp_path, ("DW-v-held", "DW-v-late"), fixed_at_base=("DW-v-held",))
    fix.put({T._CORE_PY: T._OTHER_FIXED, T._TESTS_PY: T._TEST_OTHER})
    fix.close("DW-v-late", "test_other")
    fix.commit("fix on the v6 ledger")  # still at the v6 path
    fix.move()
    report, rows = T._lane(fix)
    print(
        "LIMIT", report["exit_code"], sorted(rows), {k: (v["exit_code"], v["message"][:160]) for k, v in rows.items()}
    )
    assert report["exit_code"] != prove_row.EXIT_PROVED or sorted(rows) == ["DW-v-late"]
