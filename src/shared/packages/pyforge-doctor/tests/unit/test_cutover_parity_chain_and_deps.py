"""The cutover parity test of doctor Story 83.2 (Epic 83's HARD boundaries): what ``chain-completeness`` and
``forward-dependency`` report on the v6 tree at the cutover commit against what they report on the converted tree.

Both reports of each source are recorded once in ``tests/fixtures/cutover_parity/`` (``python -m
pyforge.doctor.sources <source> --json``): the v6 source on the v6 tree at the cutover commit ``0ecb71b28e`` (the
parent of the conversion ``fa49527c64``), and this Story's source on the converted tree. Each report is read as the
set of things it names: a story by its ``v6_key``, a capability by its prefixed id, an initiative by its project, each
with the check that names it. A v6 report names a story by its ``<epic>-<story>`` id and a capability by its Spec and
number; ``join.json`` maps each it names to its ``v6_key`` or its prefixed id (the conversion's ``v6_key`` and
``docs/foundry/capability-id-map.yaml``), and a v6 name with no join fails the test. A difference between the two sets
is accepted only as a row of ``expected-differences.toml``, with its reason: the test fails on a difference no row
lists, on a listed one that does not occur, and on a row with no reason.
"""

from __future__ import annotations

import json
import re
import tomllib
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

import pytest

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "cutover_parity"
SOURCES = ("chain-completeness", "forward-dependency")
SIDES = ("v6-only", "v7-only")

#: What a report names: ``(source, check, project, subject)``; ``subject`` is ``""`` for an initiative-wide finding.
Item = tuple[str, str, str, str]

#: A v6 INV-A finding names its missing ids as ``_format_cap_ids`` writes them (``CAP-3, CAP-5..7``).
_V6_CAPS = re.compile(r"\bCAP-(\d+)(?:\.\.(\d+))?\b")


def _v6_capabilities(finding: Mapping[str, Any], join: Mapping[str, Any]) -> list[str]:
    slug = finding["evidence"]["subject"]
    numbers: list[int] = []
    for first, last in _V6_CAPS.findall(finding["message"]):
        numbers.extend(range(int(first), int(last or first) + 1))
    if not numbers:  # a Spec v6 judged by its slug alone names the Spec, not a capability
        return [_join(join, "specs", slug)]
    return [_join(join, "capabilities", f"{slug} CAP-{n}") for n in numbers]


def _join(join: Mapping[str, Any], kind: str, name: str) -> str:
    joined = join.get(kind, {}).get(name)
    if not isinstance(joined, str) or not joined:
        raise AssertionError(f"join.json has no {kind} entry for the v6 name {name!r}")
    return joined


def _v6_stories(project: str, ids: Iterable[str], join: Mapping[str, Any]) -> list[str]:
    return [_join(join, "stories", f"{project} {story}") for story in ids]


def items(source: str, side: str, report: Iterable[Mapping[str, Any]], join: Mapping[str, Any]) -> set[Item]:
    """The set of things one recorded report names (``side`` is ``v6`` or ``v7``); the summary lines
    (``chain-completeness``'s OK and ``forward-dependency``'s ``coverage``) name nothing."""
    out: set[Item] = set()
    for finding in report:
        check, evidence = finding["check"], finding["evidence"]
        if check in ("chain-completeness", "coverage"):
            continue
        if source == "forward-dependency":
            station = evidence["station"]
            if check != "forward-dep":
                out.add((source, check, station, ""))
            elif side == "v7":
                out.add((source, check, station, evidence["v6_key"]))
            else:
                out.update((source, check, station, key) for key in _v6_stories(station, [evidence["story"]], join))
            continue
        project = evidence["project"]
        if side == "v7":
            names = evidence.get("ids") or [evidence["subject"]]
        elif check == "spec-not-decomposed":
            names = _v6_capabilities(finding, join)
        elif check == "story-without-ledger-key":
            names = _v6_stories(project, evidence["status"].split(", "), join)
        else:
            names = [evidence["subject"]]
        out.update((source, check, project, name) for name in names)
    return out


def expected(rows: Iterable[Mapping[str, Any]]) -> tuple[set[tuple[str, Item]], list[str]]:
    """The differences the rows accept, and one problem line for each row that is not well formed."""
    accepted: set[tuple[str, Item]] = set()
    problems: list[str] = []
    for number, row in enumerate(rows, start=1):
        if not str(row.get("reason", "")).strip():
            problems.append(f"row {number}: no reason")
        if row.get("source") not in SOURCES or row.get("side") not in SIDES:
            problems.append(f"row {number}: source must be one of {SOURCES} and side one of {SIDES}")
            continue
        for subject in row.get("subjects", [""]):
            key = (row["side"], (row["source"], row["check"], row["project"], subject))
            if key in accepted:
                problems.append(f"row {number}: {key} is listed twice")
            accepted.add(key)
    return accepted, problems


def judge(
    reports: Mapping[str, Mapping[str, list[Mapping[str, Any]]]],
    join: Mapping[str, Any],
    rows: Iterable[Mapping[str, Any]],
) -> list[str]:
    """One line per finding of the parity test, empty when the two trees agree up to the accepted differences."""
    found: set[tuple[str, Item]] = set()
    for source in SOURCES:
        v6 = items(source, "v6", reports[source]["v6"], join)
        v7 = items(source, "v7", reports[source]["v7"], join)
        found |= {("v6-only", item) for item in v6 - v7} | {("v7-only", item) for item in v7 - v6}
    accepted, problems = expected(rows)
    problems += [f"a difference no row lists: {side} {item}" for side, item in sorted(found - accepted)]
    problems += [f"a listed difference that does not occur: {side} {item}" for side, item in sorted(accepted - found)]
    return problems


def _recorded() -> tuple[dict[str, dict[str, list[Mapping[str, Any]]]], dict[str, Any], list[dict[str, Any]]]:
    reports = {
        source: {
            side: json.loads((FIXTURES / f"{side}-{source}.json").read_text(encoding="utf-8")) for side in ("v6", "v7")
        }
        for source in SOURCES
    }
    join = json.loads((FIXTURES / "join.json").read_text(encoding="utf-8"))
    rows = tomllib.loads((FIXTURES / "expected-differences.toml").read_text(encoding="utf-8"))["row"]
    return reports, join, rows


# -- the recorded reports -------------------------------------------------------------------------------------------


def test_the_converted_tree_reports_what_the_v6_tree_did_up_to_the_listed_differences() -> None:
    reports, join, rows = _recorded()
    problems = judge(reports, join, rows)
    assert not problems, "\n".join(problems)


def test_the_expected_differences_file_holds_the_rows_the_plan_counts() -> None:
    """The plan gives the file's row count; this pins it, so a row added or dropped is seen in review."""
    _, _, rows = _recorded()
    assert len(rows) == 29
    assert sum(len(row.get("subjects", [""])) for row in rows) == 440


# -- the judge, on planted reports ----------------------------------------------------------------------------------


def _report(*findings: tuple[str, dict[str, Any], str]) -> list[dict[str, Any]]:
    return [{"check": check, "evidence": evidence, "message": message} for check, evidence, message in findings]


_V7_UNCOVERED = ("spec-not-decomposed", {"project": "pyforge-doctor", "subject": "DOCTOR", "ids": ["DOCTOR-CAP-3"]}, "")
_V6_UNCOVERED = (
    "spec-not-decomposed",
    {"project": "pyforge-doctor", "subject": "spec-pyforge-doctor"},
    "pyforge-doctor: doctor owns an open Spec (ready) with CAP-3 uncovered by any epic or FR",
)
_JOIN = {
    "capabilities": {"spec-pyforge-doctor CAP-3": "DOCTOR-CAP-3"},
    "stories": {"pyforge-doctor 2-3": "2-3-something"},
}


def _planted(chain_v6: list, chain_v7: list, deps_v6: list | None = None, deps_v7: list | None = None) -> dict:
    return {
        "chain-completeness": {"v6": chain_v6, "v7": chain_v7},
        "forward-dependency": {"v6": deps_v6 or [], "v7": deps_v7 or []},
    }


def test_the_same_capability_named_on_both_trees_is_no_difference() -> None:
    assert judge(_planted(_report(_V6_UNCOVERED), _report(_V7_UNCOVERED)), _JOIN, []) == []


def test_a_story_joined_by_its_v6_key_is_no_difference() -> None:
    v6 = _report(("forward-dep", {"station": "pyforge-doctor", "story": "2-3"}, ""))
    v7 = _report(("forward-dep", {"station": "pyforge-doctor", "story": "2.3", "v6_key": "2-3-something"}, ""))
    assert judge(_planted([], [], v6, v7), _JOIN, []) == []


def test_a_difference_no_row_lists_fails() -> None:
    problems = judge(_planted([], _report(_V7_UNCOVERED)), _JOIN, [])
    assert problems == [
        "a difference no row lists: v7-only ('chain-completeness', 'spec-not-decomposed', 'pyforge-doctor', "
        "'DOCTOR-CAP-3')"
    ]


def test_a_listed_difference_that_does_not_occur_fails() -> None:
    row = {
        "source": "chain-completeness",
        "side": "v7-only",
        "check": "spec-not-decomposed",
        "project": "pyforge-doctor",
        "subjects": ["DOCTOR-CAP-3"],
        "reason": "planted",
    }
    assert judge(_planted([], _report(_V7_UNCOVERED)), _JOIN, [row]) == []
    assert judge(_planted([], []), _JOIN, [row]) == [
        "a listed difference that does not occur: v7-only ('chain-completeness', 'spec-not-decomposed', "
        "'pyforge-doctor', 'DOCTOR-CAP-3')"
    ]


@pytest.mark.parametrize("reason", [None, "", "   "])
def test_a_row_with_no_reason_fails(reason: str | None) -> None:
    row: dict[str, Any] = {
        "source": "chain-completeness",
        "side": "v7-only",
        "check": "spec-not-decomposed",
        "project": "pyforge-doctor",
        "subjects": ["DOCTOR-CAP-3"],
    }
    if reason is not None:
        row["reason"] = reason
    assert judge(_planted([], _report(_V7_UNCOVERED)), _JOIN, [row]) == ["row 1: no reason"]


def test_a_v6_name_with_no_join_fails() -> None:
    with pytest.raises(AssertionError, match="no capabilities entry for the v6 name 'spec-pyforge-doctor CAP-3'"):
        judge(_planted(_report(_V6_UNCOVERED), _report(_V7_UNCOVERED)), {}, [])


def test_an_initiative_wide_finding_is_joined_by_its_check_and_project() -> None:
    v6 = _report(("partial", {"station": "pyforge-atlas"}, ""))
    row = {
        "source": "forward-dependency",
        "side": "v6-only",
        "check": "partial",
        "project": "pyforge-atlas",
        "reason": "planted",
    }
    assert judge(_planted([], [], v6, []), _JOIN, [row]) == []
    assert judge(_planted([], [], v6, v6), _JOIN, [row]) == [
        "a listed difference that does not occur: v6-only ('forward-dependency', 'partial', 'pyforge-atlas', '')"
    ]
