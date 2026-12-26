"""Unit tests for ``sources.status_body_consistency`` CAP-3 (Story 21.14)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import status_body_consistency as sbc

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_status_body_promissory.py.

_FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "status_body"

_ROWS = Path(__file__).resolve().parents[1] / "fixtures" / "plan_ledger" / "rows.py"


def _rows():
    """The fixture that writes Story keys and their statuses as plans (doctor Story 83.5)."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("doctor_plan_ledger_rows", _ROWS)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ROWS = _rows()


def _write_roster(target: Path) -> None:
    """A valid ``guild-roster.json`` whose declared terminal/ended-acts values
    derive the same ``{"shipped"}`` Spec-side member ``TERMINAL_STATUSES``
    already carries (Story 59.2) -- keeps CAP-1's own gather silent here so
    ``gather()``'s combined branching (which this file's CAP-3 tests rely on)
    is unaffected by a roster-missing WARN from an unrelated CAP."""
    path = target / "docs" / "governance" / "guild-roster.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(
            {
                "spec_statuses_terminal": [
                    "shipped",
                    "archived",
                    "absorbed",
                    "superseded",
                ],
                "spec_statuses_ended_acts": [
                    "archived",
                    "absorbed",
                    "superseded",
                ],
            }
        ),
        encoding="utf-8",
    )


def _promissory_repo(tmp_path: Path) -> Path:
    _write_roster(tmp_path)
    dreams = tmp_path / "docs" / "dreams"
    dreams.mkdir(parents=True)
    shutil.copy(_FIXTURES / "pyforge-herald-dream.md", dreams / "pyforge-herald.md")
    shutil.copy(_FIXTURES / "quiet-realized-dream.md", dreams / "quiet-station.md")
    # Doctor Story 83.5: herald's Spec is its initiative ticket.
    ROWS.write_ticket(tmp_path, "herald", (_FIXTURES / "initiative-pyforge-herald.md").read_text(encoding="utf-8"))
    return tmp_path


def test_scan_body_fires_on_active_now_heading():
    matches = sbc.scan_body_for_promissory_language("## The frontier — Moments 2–4, active now\n\nLead text.\n")
    assert len(matches) == 1
    assert matches[0].pattern_id == "active-now"
    assert matches[0].surface_kind == "heading"


def test_scan_body_fires_on_mid_build_spec_phrase():
    matches = sbc.scan_body_for_promissory_language(
        "## Why\n\n"
        "**Current state (re-grounded; described a mid-build\n"
        "station and contradicted this Spec's own `status: shipped`).**\n"
    )
    assert {m.pattern_id for m in matches} == {
        "mid-build-described",
        "contradicted-shipped-status",
    }


def test_measure_precision_fixture_repo(tmp_path: Path):
    repo = _promissory_repo(tmp_path)
    measurement = sbc.measure_promissory_language_precision(repo)
    assert measurement.scanned_terminal == 3
    assert measurement.herald_pair_fired == 2
    assert measurement.false_positive_documents == 0
    assert measurement.precision == 1.0
    assert measurement.accepted is True


def test_gather_promissory_fires_on_fixture_pair_and_stays_quiet(tmp_path: Path):
    repo = _promissory_repo(tmp_path)
    findings = sbc.gather_promissory_language(repo)
    promissory = [f for f in findings if f.check == sbc._CHECK_PROMISSORY]
    assert promissory
    assert all(f.status == DoctorStatus.WARN for f in promissory)

    dream_paths = {f.evidence["path"] for f in promissory if f.evidence["path"].endswith("pyforge-herald.md")}
    spec_paths = {f.evidence["path"] for f in promissory if f.evidence["path"].endswith("initiative-pyforge-herald.md")}
    assert dream_paths
    assert spec_paths
    assert promissory[0].evidence["silent"] == 1
    assert promissory[0].evidence["accepted"] is True


def test_gather_combined_includes_cap3(tmp_path: Path):
    repo = _promissory_repo(tmp_path)
    findings = sbc.gather(repo)
    assert any(f.check == sbc._CHECK_PROMISSORY for f in findings)


def test_scan_body_silent_on_quiet_fixture():
    body = Path(_FIXTURES / "quiet-realized-dream.md").read_text(encoding="utf-8")
    body = sbc._body_after_frontmatter(body)
    assert sbc.scan_body_for_promissory_language(body) == ()


def test_gather_measured_and_rejected_when_not_accepted(monkeypatch: pytest.MonkeyPatch, tmp_path: Path):
    repo = _promissory_repo(tmp_path)
    monkeypatch.setattr(sbc, "PROMISSORY_LANGUAGE_ACCEPTED", False)
    findings = sbc.gather_promissory_language(repo)
    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK
    assert "measured-and-rejected" in findings[0].message
    assert findings[0].evidence["accepted"] is False

    combined = sbc.gather(repo)
    assert len(combined) == 1
    assert "measured-and-rejected" in combined[0].message
    assert combined[0].evidence["accepted"] is False
