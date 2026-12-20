"""The cutover parity test of doctor Story 83.4 (Epic 83's HARD boundaries): the union of files the 14 v6
``spec-surface`` keys governed at the cutover commit against the union the converted tree governs.

Both reports are recorded once in ``tests/fixtures/spec_surface_cutover/``: ``v6-governed.json.gz``, the governed files
of each v6 key as that commit's own reader collected them on the v6 tree at ``0ecb71b28e`` (the parent of the
conversion ``fa49527c64``), and ``v7-governed.json.gz``, the governed files of each key as this Story's reader collects
them from the nine initiative tickets at ``48424758c1``. Both are recordings, not reads of today's tree: a later change
to a surface does not move either, and the test compares the two as they were (doctor Story 84.5). Each is gzipped
JSON, each union some 8,400 paths. A v6 path
the conversion moved is joined by its home (``join.json``, taken from steward Story 164.3's homes record, the one its
verifier reads). A difference between the two unions is accepted only as a row of ``expected-differences.toml`` with
its reason: the test fails on a difference no row lists, on a listed one that does not occur, on a row with no reason,
and on a row whose key does not govern its path on its side.
"""

from __future__ import annotations

import gzip
import json
import tomllib
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

import pytest

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "spec_surface_cutover"
SIDES = ("v6-only", "v7-only")

#: A report: each key and the paths it governs.
Report = Mapping[str, list[str]]


def _union(report: Report) -> set[str]:
    return {path for paths in report.values() for path in paths}


def judge(v6: Report, v7: Report, join: Mapping[str, str], rows: Iterable[Mapping[str, Any]]) -> list[str]:
    """One line per finding of the parity test, empty when the two unions agree up to the accepted differences."""
    joined = {join.get(path, path) for path in _union(v6)}
    current = _union(v7)
    found = {("v6-only", path) for path in joined - current} | {("v7-only", path) for path in current - joined}
    # a joined v6 path's key is the key that governed the v6 path it came from
    v6_keys = {join.get(path, path): key for key, paths in v6.items() for path in paths}
    problems: list[str] = []
    accepted: set[tuple[str, str]] = set()
    for number, row in enumerate(rows, start=1):
        if not str(row.get("reason", "")).strip():
            problems.append(f"row {number}: no reason")
        side, key = row.get("side"), row.get("key")
        if side not in SIDES:
            problems.append(f"row {number}: side must be one of {SIDES}")
            continue
        for path in row.get("subjects", []):
            if (side, path) in accepted:
                problems.append(f"row {number}: {side} {path} is listed twice")
            accepted.add((side, path))
            governs = path in v7.get(key, []) if side == "v7-only" else v6_keys.get(path) == key
            if (side, path) in found and not governs:
                problems.append(f"row {number}: {key} does not govern {path} on its side")
    problems += [f"a difference no row lists: {side} {path}" for side, path in sorted(found - accepted)]
    problems += [f"a listed difference that does not occur: {side} {path}" for side, path in sorted(accepted - found)]
    return problems


def _report(name: str) -> dict[str, Any]:
    return json.loads(gzip.decompress((FIXTURES / name).read_bytes()))


def _recorded() -> tuple[dict[str, Any], dict[str, Any], dict[str, str], list[dict[str, Any]]]:
    join = json.loads((FIXTURES / "join.json").read_text(encoding="utf-8"))["moved"]
    rows = tomllib.loads((FIXTURES / "expected-differences.toml").read_text(encoding="utf-8"))["row"]
    return _report("v6-governed.json.gz"), _report("v7-governed.json.gz"), join, rows


# -- the recorded reports -------------------------------------------------------------------------------------------


def test_the_converted_tree_governs_what_the_v6_keys_did_up_to_the_listed_differences() -> None:
    v6, v7, join, rows = _recorded()
    problems = judge(v6["governed"], v7["governed"], join, rows)
    assert not problems, "\n".join(problems)


def test_the_recorded_reports_and_the_expected_differences_hold_the_sizes_the_plan_gives() -> None:
    """The plan gives both union sizes and the file's row count; this pins them, so a change is seen in review."""
    v6, v7, join, rows = _recorded()
    assert (v6["commit"], len(v6["keys"]), len(_union(v6["governed"]))) == ("0ecb71b28e", 14, 8369)
    assert (v7["commit"], len(v7["keys"]), len(_union(v7["governed"]))) == ("48424758c1", 18, 8402)
    assert len(join) == 12
    assert len(rows) == 12
    assert sum(len(row["subjects"]) for row in rows) == 69


# -- the judge, on planted reports ----------------------------------------------------------------------------------


_V6 = {"pyforge-x/spec-a": ["src/a.py", "old-store/x/policy.toml"]}
_V7 = {"x/a": ["src/a.py", "new-store/x/policy.toml"]}
_JOIN = {"old-store/x/policy.toml": "new-store/x/policy.toml"}


def test_a_moved_path_joined_by_its_home_is_no_difference() -> None:
    assert judge(_V6, _V7, _JOIN, []) == []
    assert judge(_V6, _V7, {}, []) == [
        "a difference no row lists: v6-only old-store/x/policy.toml",
        "a difference no row lists: v7-only new-store/x/policy.toml",
    ]


def test_a_difference_no_row_lists_fails() -> None:
    v7 = {"x/a": [*_V7["x/a"], "src/new.py"]}
    assert judge(_V6, v7, _JOIN, []) == ["a difference no row lists: v7-only src/new.py"]


def test_a_listed_difference_that_does_not_occur_fails() -> None:
    row = {"side": "v7-only", "key": "x/a", "subjects": ["src/new.py"], "reason": "planted"}
    v7 = {"x/a": [*_V7["x/a"], "src/new.py"]}
    assert judge(_V6, v7, _JOIN, [row]) == []
    assert judge(_V6, _V7, _JOIN, [row]) == ["a listed difference that does not occur: v7-only src/new.py"]


@pytest.mark.parametrize("reason", [None, "", "   "])
def test_a_row_with_no_reason_fails(reason: str | None) -> None:
    row: dict[str, Any] = {"side": "v7-only", "key": "x/a", "subjects": ["src/new.py"]}
    if reason is not None:
        row["reason"] = reason
    v7 = {"x/a": [*_V7["x/a"], "src/new.py"]}
    assert judge(_V6, v7, _JOIN, [row]) == ["row 1: no reason"]


def test_a_row_whose_key_does_not_govern_its_path_fails() -> None:
    v6 = {**_V6, "pyforge-x/spec-b": ["src/gone.py"]}
    rows = [
        {"side": "v6-only", "key": "pyforge-x/spec-a", "subjects": ["src/gone.py"], "reason": "planted"},
        {"side": "v7-only", "key": "x/b", "subjects": ["src/new.py"], "reason": "planted"},
    ]
    v7 = {"x/a": [*_V7["x/a"], "src/new.py"]}
    assert judge(v6, v7, _JOIN, rows) == [
        "row 1: pyforge-x/spec-a does not govern src/gone.py on its side",
        "row 2: x/b does not govern src/new.py on its side",
    ]
