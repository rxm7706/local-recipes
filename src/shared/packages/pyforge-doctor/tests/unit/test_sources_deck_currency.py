"""Stories 74.1 and 75.1 (spec-pyforge-doctor CAP-101 / FR-34): ``deck-currency`` relays herald's currency verdict.

Every case runs a fixture script under ``tmp_path`` in place of Doctor's checkout copy of ``scripts/deck_currency.py``
(the lookup is replaced on the module), so this half reads nothing outside the package. The I/O matrices of the two
story specs, row by row: a ``current`` report is the one OK row; a ``drifted`` report is one WARN per drifted deck,
each led by the deck and naming its count and its first finding (Story 75.1); exit 2, an unreadable report, an unknown
verdict, a traceback, a timeout, a launch failure and an absent script are each one unevaluable WARN and no OK row; the
judged tree's own ``scripts/deck_currency.py`` never runs; and ``python -m pyforge.doctor.sources deck-currency
--json`` exits 0 on every one of them with no FAIL.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

from pyforge.doctor import cli_bridge
from pyforge.doctor.cli_bridge import CliBridgeError
from pyforge.doctor.models import DoctorStatus, Finding, Source, is_gather_failure
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import deck_currency

_OK = "deck-currency"
_DRIFT = "deck-currency-drift"
_UNAVAILABLE = "deck-currency-unavailable"


def _finding(n: int, deck: str | None = None) -> dict:
    deck = deck or f"pyforge-deck-{n}"
    return {
        "deck": deck,
        "surface": f"presentations/{deck}/index.html",
        "line": 10 + n,
        "rule": "cited-verb",
        "detail": f"`steward old-verb-{n}` is in neither the recorded verbs nor contract.md",
    }


def _report(verdict: str, findings: list[dict]) -> dict:
    return {
        "schema_version": 1,
        "root": "/judged",
        "listing": "git",
        "verdict": verdict,
        "findings": findings,
        "volatile": [{"deck": "pyforge-steward", "fact": "stories", "recorded": "1", "current": "999"}],
        "unjudged": [],
        "decks": {},
    }


def _printing(payload: object, exit_code: int = 0) -> str:
    """A fixture script body that prints ``payload`` as JSON and exits ``exit_code``."""
    return f"import json, sys\nprint(json.dumps({payload!r}))\nsys.exit({exit_code})\n"


_ONE_DECK = "pyforge-steward"
_CURRENT = _printing(_report("current", []))
_DRIFTED = _printing(_report("drifted", [_finding(n, _ONE_DECK) for n in (1, 2, 3)]))
_DRIFTED_THREE_DECKS = _printing(_report("drifted", [_finding(1), _finding(2), _finding(3)]))
_CANNOT_RUN = (
    "import sys\nprint('deck_currency: cannot run: --root /x holds no tracked presentations/ tree', file=sys.stderr)\n"
    "sys.exit(2)\n"
)
_NOT_JSON = "print('verdict   current: 0 finding(s) in 0 of 12 deck(s)')\n"
_UNKNOWN_VERDICT = _printing(_report("unknown", []))
_TRACEBACK = "raise RuntimeError('boom')\n"
_SLEEPS = "import time\ntime.sleep(30)\n"


def _checkout(tmp_path: Path, body: str) -> Path:
    """Write ``body`` as the fixture checkout's ``scripts/deck_currency.py``; return its path."""
    script = tmp_path / "checkout" / "scripts" / "deck_currency.py"
    script.parent.mkdir(parents=True, exist_ok=True)
    script.write_text(body, encoding="utf-8")
    return script


def _use(monkeypatch: pytest.MonkeyPatch, script: Path) -> None:
    def _locate(name: str) -> Path:
        assert name == "deck_currency.py"
        return script

    monkeypatch.setattr(deck_currency, "locate_checkout_script", _locate)


def _judged(tmp_path: Path) -> Path:
    target = tmp_path / "judged"
    target.mkdir(exist_ok=True)
    return target


def _gather(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, body: str) -> tuple[Finding, ...]:
    _use(monkeypatch, _checkout(tmp_path, body))
    return deck_currency.gather(_judged(tmp_path))


def _only(findings: tuple[Finding, ...]) -> Finding:
    assert len(findings) == 1, findings
    return findings[0]


def _assert_unavailable(finding: Finding, *needles: str) -> None:
    assert finding.source is Source.DECK_CURRENCY
    assert finding.check == _UNAVAILABLE
    assert finding.status is DoctorStatus.WARN
    assert finding.evidence["unevaluable"] is True
    assert is_gather_failure(finding)
    for needle in needles:
        assert needle in finding.message, finding.message


# --- AC1: current -----------------------------------------------------------------------------------------------


def test_a_current_report_is_the_one_ok_row(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _CURRENT))
    assert finding.check == _OK
    assert finding.status is DoctorStatus.OK
    assert finding.evidence["script"] == str(tmp_path / "checkout" / "scripts" / "deck_currency.py")
    assert finding.evidence["root"] == str((tmp_path / "judged").resolve())
    assert "deck_currency.py" in finding.message
    assert str((tmp_path / "judged").resolve()) in finding.message


def test_the_volatile_counts_never_reach_a_finding(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _CURRENT))
    assert "volatile" not in finding.evidence
    assert "999" not in finding.message


# --- AC2: drift -------------------------------------------------------------------------------------------------


def test_one_drifted_deck_is_one_warn_led_by_the_deck_naming_its_count_and_first_finding(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _DRIFTED))
    assert finding.check == _DRIFT
    assert finding.status is DoctorStatus.WARN
    first = _finding(1, _ONE_DECK)
    assert finding.message.startswith(f"{_ONE_DECK}: 3 currency findings, first {first['surface']}:{first['line']} ")
    assert finding.evidence["script"] == str(tmp_path / "checkout" / "scripts" / "deck_currency.py")
    assert finding.evidence["root"] == str((tmp_path / "judged").resolve())
    assert finding.evidence["deck"] == _ONE_DECK
    assert finding.evidence["finding_count"] == 3
    assert finding.evidence["findings"] == [_finding(n, _ONE_DECK) for n in (1, 2, 3)]
    assert not is_gather_failure(finding)


def test_three_drifted_decks_are_three_warns_in_the_reports_order(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    findings = _gather(tmp_path, monkeypatch, _DRIFTED_THREE_DECKS)
    assert [f.check for f in findings] == [_DRIFT, _DRIFT, _DRIFT]
    assert all(f.status is DoctorStatus.WARN and not is_gather_failure(f) for f in findings)
    assert [f.evidence["deck"] for f in findings] == ["pyforge-deck-1", "pyforge-deck-2", "pyforge-deck-3"]
    for n, finding in zip((1, 2, 3), findings, strict=True):
        own = _finding(n)
        assert finding.message.startswith(f"{own['deck']}: 1 currency finding, first {own['surface']}:{own['line']} ")
        assert finding.evidence["finding_count"] == 1
        assert finding.evidence["findings"] == [own]


def test_findings_that_interleave_two_decks_are_grouped_by_deck(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    a1, b1, a2 = _finding(1, "pyforge-deck-a"), _finding(2, "pyforge-deck-b"), _finding(3, "pyforge-deck-a")
    findings = _gather(tmp_path, monkeypatch, _printing(_report("drifted", [a1, b1, a2])))
    assert [(f.evidence["deck"], f.evidence["findings"]) for f in findings] == [
        ("pyforge-deck-a", [a1, a2]),
        ("pyforge-deck-b", [b1]),
    ]
    assert findings[0].message.startswith("pyforge-deck-a: 2 currency findings, first ")


def test_a_finding_with_no_deck_is_grouped_under_the_placeholder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The script names a deck on every finding; the source does not depend on it.
    loose = {k: v for k, v in _finding(1).items() if k != "deck"}
    findings = _gather(tmp_path, monkeypatch, _printing(_report("drifted", [loose, _finding(2)])))
    assert [f.evidence["deck"] for f in findings] == ["?", "pyforge-deck-2"]
    assert findings[0].message.startswith(f"?: 1 currency finding, first {loose['surface']}:{loose['line']} ")
    assert findings[0].evidence["findings"] == [loose]


def test_the_drift_line_keeps_the_deck_count_and_first_finding_inside_fleet_pictures_cut(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _DRIFTED))
    first = _finding(1, _ONE_DECK)
    assert finding.message[:110].startswith(f"{_ONE_DECK}: 3 currency findings, first ")
    assert f"{first['surface']}:{first['line']}" in finding.message[:110]


def test_the_drift_evidence_keeps_the_first_twenty_findings(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    many = [_finding(n, _ONE_DECK) for n in range(25)]
    finding = _only(_gather(tmp_path, monkeypatch, _printing(_report("drifted", many))))
    assert finding.message.startswith(f"{_ONE_DECK}: 25 currency findings")
    assert finding.evidence["finding_count"] == 25
    assert finding.evidence["findings"] == many[:20]


def test_one_finding_reads_singular(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _printing(_report("drifted", [_finding(7)]))))
    assert finding.message.startswith("pyforge-deck-7: 1 currency finding, first presentations/pyforge-deck-7/")


def test_the_verdict_is_read_from_the_report_not_the_exit_code(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Both verdicts exit 0: only the report tells them apart.
    current = _only(_gather(tmp_path, monkeypatch, _CURRENT))
    drifted = _only(_gather(tmp_path, monkeypatch, _DRIFTED))
    assert (current.check, drifted.check) == (_OK, _DRIFT)


def test_a_traceback_quoted_in_a_findings_detail_is_not_a_crash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    quoted = dict(_finding(1), detail="a deck shows `Traceback (most recent call last)` in a code span")
    finding = _only(_gather(tmp_path, monkeypatch, _printing(_report("drifted", [quoted]))))
    assert finding.check == _DRIFT


# --- AC3: could not run -----------------------------------------------------------------------------------------


def test_exit_2_is_unavailable_naming_the_exit(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _CANNOT_RUN))
    _assert_unavailable(finding, "exit 2", "no tracked presentations/ tree")
    assert finding.evidence["exit"] == 2


def test_another_exit_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, "import sys\nsys.exit(3)\n")), "exited 3")


def test_output_that_is_not_json_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, _NOT_JSON)), "no JSON report")


def test_json_that_is_not_an_object_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, _printing(["current"]))), "not a report object")


def test_an_unknown_verdict_is_unavailable_naming_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, _UNKNOWN_VERDICT)), "'unknown'")


def test_a_drifted_report_with_no_findings_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    body = _printing(_report("drifted", []))
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, body)), "no readable findings list")


def test_a_finding_that_is_not_an_object_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    body = _printing(_report("drifted", [_finding(1), "not a finding"]))
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, body)), "no readable findings list")


def test_a_traceback_is_unavailable_naming_the_crash(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    finding = _only(_gather(tmp_path, monkeypatch, _TRACEBACK))
    _assert_unavailable(finding, "crashed", "exit 1")
    assert "RuntimeError: boom" in finding.evidence["output"]


def test_a_traceback_beside_a_report_is_still_a_crash(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    body = (
        _printing(_report("current", []), exit_code=0).replace("sys.exit(0)\n", "")
        + "print('Traceback (most recent call last):', file=sys.stderr)\n"
    )
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, body)), "crashed", "exit 0")


def test_a_timeout_is_unavailable_naming_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(deck_currency, "_CHECK_TIMEOUT", 0.5)
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, _SLEEPS)), "timed out after 0.5 s")


def test_a_launch_failure_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _fails(argv: list[str], **_: object) -> tuple[int, str, str]:
        raise CliBridgeError(f"{argv[0]} failed to launch: FileNotFoundError()")

    monkeypatch.setattr(cli_bridge, "run_argv", _fails)
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, _CURRENT)), "could not be launched")


def test_output_that_is_not_utf8_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _undecodable(argv: list[str], **_: object) -> tuple[int, str, str]:
        raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")

    monkeypatch.setattr(cli_bridge, "run_argv", _undecodable)
    _assert_unavailable(_only(_gather(tmp_path, monkeypatch, _CURRENT)), "not UTF-8")


def test_a_script_absent_from_the_checkout_is_unavailable(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _absent(name: str) -> Path:
        raise FileNotFoundError(f"scripts/{name} not found above /checkout")

    monkeypatch.setattr(deck_currency, "locate_checkout_script", _absent)
    finding = _only(deck_currency.gather(_judged(tmp_path)))
    _assert_unavailable(finding, "not in Doctor's checkout", "scripts/deck_currency.py not found")


def test_an_unexpected_error_degrades_to_one_warn(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def _broken(target: Path) -> tuple[Path, dict]:
        raise RuntimeError("unexpected")

    monkeypatch.setattr(deck_currency, "_run", _broken)
    finding = _only(deck_currency.gather(_judged(tmp_path)))
    assert (finding.check, finding.status) == (_UNAVAILABLE, DoctorStatus.WARN)
    assert is_gather_failure(finding)


# --- AC4: the checkout's copy, never the judged tree's ----------------------------------------------------------


def test_the_call_passes_json_and_the_resolved_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    script = _checkout(tmp_path, _CURRENT)
    _use(monkeypatch, script)
    seen: dict = {}
    real = cli_bridge.run_argv

    def _spy(argv: list[str], **kwargs: object) -> tuple[int, str, str]:
        seen["argv"], seen["kwargs"] = list(argv), kwargs
        return real(argv, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(cli_bridge, "run_argv", _spy)
    target = _judged(tmp_path)
    _only(deck_currency.gather(target))
    assert seen["argv"] == [sys.executable, str(script), "--json", "--root", str(target.resolve())]
    assert seen["kwargs"]["cwd"] == tmp_path / "checkout"
    assert seen["kwargs"]["timeout"] == 120.0


def _plant_marker_script(target: Path, marker: Path) -> None:
    planted = target / "scripts" / "deck_currency.py"
    planted.parent.mkdir(parents=True, exist_ok=True)
    planted.write_text(
        f"from pathlib import Path\nPath({str(marker)!r}).write_text('executed')\n" + _CURRENT,
        encoding="utf-8",
    )


def test_the_judged_trees_own_script_is_data_never_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _use(monkeypatch, _checkout(tmp_path, _CURRENT))
    target = _judged(tmp_path)
    marker = tmp_path / "marker"
    _plant_marker_script(target, marker)
    finding = _only(deck_currency.gather(target))
    assert finding.check == _OK
    assert not marker.exists(), "the judged tree's scripts/deck_currency.py was executed"


def test_the_marker_appears_when_the_lookup_resolves_from_the_target(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Sensitivity twin: point the lookup at the judged tree (the mutation AC4 forbids) and the planted script runs,
    so the test above can fail."""
    target = _judged(tmp_path)
    marker = tmp_path / "marker"
    _plant_marker_script(target, marker)
    monkeypatch.setattr(deck_currency, "locate_checkout_script", lambda name: target / "scripts" / name)
    deck_currency.gather(target)
    assert marker.exists()


# --- AC5: the exit domain through the dispatcher ----------------------------------------------------------------

_EVERY_FIXTURE = {
    "current": _CURRENT,
    "drifted": _DRIFTED,
    "drifted-three-decks": _DRIFTED_THREE_DECKS,
    "exit-2": _CANNOT_RUN,
    "not-json": _NOT_JSON,
    "unknown-verdict": _UNKNOWN_VERDICT,
    "traceback": _TRACEBACK,
}


@pytest.mark.parametrize("case", sorted(_EVERY_FIXTURE))
def test_the_dispatcher_exits_0_with_no_fail(
    case: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _use(monkeypatch, _checkout(tmp_path, _EVERY_FIXTURE[case]))
    monkeypatch.chdir(_judged(tmp_path))
    assert dispatch.main(["deck-currency", "--json"]) == 0
    rows = json.loads(capsys.readouterr().out)
    assert isinstance(rows, list) and len(rows) == (3 if case == "drifted-three-decks" else 1)
    assert all(row["source"] == "deck-currency" for row in rows)
    assert all(row["status"] in {"ok", "warn"} for row in rows)


def test_the_dispatcher_prints_one_warn_per_drifted_deck(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _use(monkeypatch, _checkout(tmp_path, _DRIFTED_THREE_DECKS))
    monkeypatch.chdir(_judged(tmp_path))
    assert dispatch.main(["deck-currency", "--json"]) == 0
    rows = json.loads(capsys.readouterr().out)
    assert [(row["check"], row["status"]) for row in rows] == [(_DRIFT, "warn")] * 3
    assert [row["evidence"]["deck"] for row in rows] == ["pyforge-deck-1", "pyforge-deck-2", "pyforge-deck-3"]


def test_the_dispatcher_exits_0_on_a_timeout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(deck_currency, "_CHECK_TIMEOUT", 0.5)
    _use(monkeypatch, _checkout(tmp_path, _SLEEPS))
    monkeypatch.chdir(_judged(tmp_path))
    assert dispatch.main(["deck-currency", "--json"]) == 0
    (row,) = json.loads(capsys.readouterr().out)
    assert (row["check"], row["status"]) == (_UNAVAILABLE, "warn")


def test_the_dispatcher_exits_0_when_the_script_is_absent(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def _absent(name: str) -> Path:
        raise FileNotFoundError(f"scripts/{name} not found")

    monkeypatch.setattr(deck_currency, "locate_checkout_script", _absent)
    monkeypatch.chdir(_judged(tmp_path))
    assert dispatch.main(["deck-currency", "--json"]) == 0
    (row,) = json.loads(capsys.readouterr().out)
    assert (row["check"], row["status"]) == (_UNAVAILABLE, "warn")


def test_no_case_emits_a_fail(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    for case, body in sorted(_EVERY_FIXTURE.items()):
        findings = _gather(tmp_path / case, monkeypatch, body)
        assert all(f.status is not DoctorStatus.FAIL for f in findings), case
