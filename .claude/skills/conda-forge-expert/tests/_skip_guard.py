"""The full net's skip guard (mason Story 51.1, spec-pyforge-steward:CAP-175).

`pixi run -e cfe test-ci` sets `CFE_NET_SKIP_GUARD=1`. Under it, a test or a module
skipped for a reason outside `EXPECTED_SKIP_REASONS` fails the session, so a tool a
slimmer environment drops cannot turn its tests into silent skips. Without the
variable the guard does nothing, so a focused local run still skips freely.

The guard reads the terminal reporter's skip reports on the controlling process.
xdist forwards test skips and collection skips (a module-level `importorskip`) to
that process, so the verdict is the same serial and under `-n auto`.
"""
from __future__ import annotations

import os
from collections.abc import Iterable

import pytest

ENV = "CFE_NET_SKIP_GUARD"

# The reasons the full net expects to skip for. Each is data or a script surface the
# CI checkout lacks, never a tool. Add a reason only when the skip it names is
# expected in CI as well; never add one to hide a tool the net needs.
EXPECTED_SKIP_REASONS = (
    "cf_atlas.db missing or empty",  # the atlas is built locally, never in CI
    "does not implement --help",  # test_all_scripts_runnable: scripts without --help
    "docs/dashboard/index.html not present",  # the dashboard is a generated page
    "no .git/info/exclude in this checkout",  # a git worktree has no info/exclude
)


def skip_reason(report: pytest.CollectReport | pytest.TestReport) -> str:
    longrepr = report.longrepr
    if isinstance(longrepr, tuple) and len(longrepr) == 3:
        return str(longrepr[2])
    return str(longrepr)


def unexpected_skips(reports: Iterable[pytest.CollectReport | pytest.TestReport]) -> list[str]:
    found = []
    for report in reports:
        reason = skip_reason(report)
        if not any(expected in reason for expected in EXPECTED_SKIP_REASONS):
            found.append(f"{report.nodeid}: {reason}")
    return found


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if os.environ.get(ENV) != "1" or hasattr(session.config, "workerinput"):
        return
    reporter = session.config.pluginmanager.get_plugin("terminalreporter")
    if reporter is None:
        return
    found = unexpected_skips(reporter.stats.get("skipped", []))
    if not found:
        return
    reporter.write_sep("=", f"{ENV}: {len(found)} unexpected skip(s)", red=True)
    for line in found:
        reporter.write_line(line)
    # A run whose only module skipped collects nothing (exit 5); that is a failure too.
    if session.exitstatus in (pytest.ExitCode.OK, pytest.ExitCode.NO_TESTS_COLLECTED):
        session.exitstatus = pytest.ExitCode.TESTS_FAILED
