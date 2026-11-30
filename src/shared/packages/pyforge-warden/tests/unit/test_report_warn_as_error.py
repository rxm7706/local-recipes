"""DW-6-5-2 (Story 38.1): render_text prints a warn-as-error nudge line.

Own module so ``steward preflight prove-row`` can judge a new test without
origin/main's pytest exit-4 (node not found in an existing file).
"""

from __future__ import annotations

from pyforge.warden.models import (
    AXIS_HYGIENE,
    ComplianceReport,
    Status,
    StatusDriver,
    VulnData,
)
from pyforge.warden.report import render_text

_NO_VULN_DATA = VulnData(source=None, snapshot_at=None, max_age_ok=None)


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
