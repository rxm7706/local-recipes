"""DW-6-5-2 (Story 38.1): render_text prints a warn-as-error nudge line.

Own module so ``steward preflight prove-row`` can judge a new test without
origin/main's pytest exit-4 (node not found in an existing file).
"""

from __future__ import annotations

import importlib.metadata
from email.message import Message
from pathlib import Path

import pytest

from pyforge.warden.cli import main
from pyforge.warden.models import (
    AXIS_HYGIENE,
    ComplianceReport,
    Status,
    StatusDriver,
    VulnData,
)
from pyforge.warden.report import render_text

_NO_VULN_DATA = VulnData(source=None, snapshot_at=None, max_age_ok=None)

# The same fixture ``test_warn_as_error_makes_a_warn_scan_exit_nonzero``
# (tests/integration/test_scan_harness.py) uses for a composed-warn scan.
DEPTRY_UNUSED = Path(__file__).resolve().parent.parent / "fixtures" / "projects" / "deptry_unused"


def _fake_license_metadata(*, license_expression: str) -> Message:
    msg = Message()
    msg["License-Expression"] = license_expression
    return msg


_PINNED_PYPI_LICENSE_METADATA: dict[str, Message] = {
    "requests": _fake_license_metadata(license_expression="Apache-2.0"),
}


@pytest.fixture(autouse=True)
def _pin_pypi_license_metadata(monkeypatch):
    """Keep DEPTRY_UNUSED's license axis clean (Fix 9 of the scan harness)."""
    real_metadata = importlib.metadata.metadata

    def fake_metadata(name, *args, **kwargs):
        pinned = _PINNED_PYPI_LICENSE_METADATA.get(name)
        if pinned is not None:
            return pinned
        return real_metadata(name, *args, **kwargs)

    monkeypatch.setattr(importlib.metadata, "metadata", fake_metadata)


def _warn_report(*, exit_code: int) -> ComplianceReport:
    return ComplianceReport(
        schema_version="1.0.0",
        tool_name="warden",
        tool_version="0.1.0",
        status=Status.WARN,
        status_driver=StatusDriver(axis=AXIS_HYGIENE, finding_id="hygiene:DEP002:leftpad"),
        exit_code=exit_code,
        findings=(),
        coverage=(),
        vuln_data=_NO_VULN_DATA,
        inventory_count=0,
        resolved_scan_set=(),
        errors=(),
    )


def test_render_text_warn_as_error_prints_nudge_when_status_warn_exits_1():
    """When warn_as_error is set, status is warn, and exit_code is 1, the
    text report names why the exit is 1 -- mirroring the [warn-only] nudge."""
    rendered = render_text(_warn_report(exit_code=1), warn_as_error=True)
    assert "[warn-as-error]" in rendered
    assert "exit is 1 because warn-as-error is set" in rendered


def test_render_text_warn_as_error_omits_nudge_when_flag_off():
    rendered = render_text(_warn_report(exit_code=0), warn_as_error=False)
    assert "[warn-as-error]" not in rendered


def test_render_text_warn_as_error_omits_nudge_when_exit_is_not_1():
    rendered = render_text(_warn_report(exit_code=0), warn_as_error=True)
    assert "[warn-as-error]" not in rendered


def test_cli_warn_as_error_wires_nudge_into_text_output(capsys):
    """W1: cli.py passes ``config.warn_as_error`` into ``render_text``.

    A composed-warn scan (DEPTRY_UNUSED's DEP002) under ``--format text``
    and ``--warn-as-error`` must print the ``[warn-as-error]`` nudge —
    the same fixture the Story 6.5 CLI AC already uses.
    """
    rc = main(["scan", str(DEPTRY_UNUSED), "--format", "text", "--warn-as-error"])
    captured = capsys.readouterr()
    assert rc == 1
    assert "[warn-as-error]" in captured.out
