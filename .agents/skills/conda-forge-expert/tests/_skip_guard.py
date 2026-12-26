"""The full net's skip guard (mason Story 51.1, spec-pyforge-steward:CAP-175).

`pixi run -e cfe test-ci` sets `CFE_NET_SKIP_GUARD=1`. Under it, a test or a module
skipped for a reason outside `EXPECTED_SKIP_REASONS` fails the session, so a tool a
slimmer environment drops cannot turn its tests into silent skips. Without the
variable the guard does nothing, so a focused local run still skips freely.

The guard records skip reports from its own report hooks on the controlling
process. xdist forwards test skips and collection skips (a module-level
`importorskip`) to that process, so the verdict is the same serial and under
`-n auto`, and it does not depend on the terminal reporter. An xfail is not a skip.

What it cannot see: a test that returns early without skipping, and an imperative
`pytest.xfail(...)`. When it fires, the summary line still counts passes and skips;
the guard's banner above it and the exit code carry the verdict.
"""
from __future__ import annotations

import os
import sys
from collections.abc import Iterable

import pytest

ENV = "CFE_NET_SKIP_GUARD"

# The reasons the full net expects to skip for. Each is data or a script surface the
# CI checkout lacks, never a tool. Add a reason only when the skip it names is
# expected in CI or on a local checkout's data; never add one to hide a tool.
EXPECTED_SKIP_REASONS = (
    "conda_forge_atlas.db missing or empty",  # the atlas is built locally, never in CI
    "conda_forge_atlas.db has no dependency edges",  # a local atlas built before Phase J's split cache
    "does not implement --help",  # test_all_scripts_runnable: scripts without --help
    "docs/dashboard/index.html not present",  # the dashboard is a generated page
    "no .git/info/exclude in this checkout",  # a git worktree has no info/exclude
)

_skipped: list[pytest.CollectReport | pytest.TestReport] = []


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


def _keep(report: pytest.CollectReport | pytest.TestReport) -> None:
    if report.skipped and not hasattr(report, "wasxfail"):
        _skipped.append(report)


def pytest_sessionstart(session: pytest.Session) -> None:
    _skipped.clear()


def pytest_collectreport(report: pytest.CollectReport) -> None:
    _keep(report)


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    _keep(report)


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if os.environ.get(ENV) != "1" or hasattr(session.config, "workerinput"):
        return
    found = unexpected_skips(_skipped)
    if not found:
        return
    banner = f"{ENV}: {len(found)} unexpected skip(s)"
    reporter = session.config.pluginmanager.get_plugin("terminalreporter")
    if reporter is not None:
        reporter.write_sep("=", banner, red=True)
        for line in found:
            reporter.write_line(line)
    else:
        sys.stderr.write("\n".join([banner, *found]) + "\n")
    # A run whose only module skipped collects nothing (exit 5); that is a failure too.
    if session.exitstatus in (pytest.ExitCode.OK, pytest.ExitCode.NO_TESTS_COLLECTED):
        session.exitstatus = pytest.ExitCode.TESTS_FAILED
