"""Steward Story 153.2 review: a preflight test that installs a flag provider leaks no flag state into the next test.

``pyforge.core.flags.read_boolean`` installs OpenFeature's flagd FILE provider once and remembers its source
(``_PROVIDER_SOURCE``), so later reads skip re-installing it. ``pyforge.testing_kit``'s ``flag_provider`` fixture swaps
an ``InMemoryProvider`` in and, at teardown, puts the prior provider back. A test that ran ``run_preflight`` under that
fixture let the preflight read its critical-path flag through ``read_boolean``: the read installed the flagd provider
over the in-memory one, teardown restored the prior no-op provider, and the remembered source went stale. The next
``read_boolean`` in the process then skipped the install and evaluated against the no-op provider, so
``test_the_shipped_flag_reads_from_the_tree[dev-touched]`` read ``preflight_ci_arbitrates`` as off (the scope ``full``)
whenever it ran after one of them in one process.

This guard runs that order in a fresh process (``-p no:randomly``, no xdist) and fails if the scope test does.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

# It runs this package's own tests from the repository root (Story 117.4: a live-tree module).
pytestmark = pytest.mark.live_tree

ROOT = Path(__file__).resolve().parents[6]
TESTS = "src/shared/packages/pyforge-steward/tests/unit"
ORDER = (
    f"{TESTS}/test_preflight_ci.py::test_run_preflight_journals_paused_skip",
    f"{TESTS}/test_preflight_ci.py::test_ignore_ci_pauses_journals_override",
    f"{TESTS}/test_preflight_scope.py::test_the_shipped_flag_reads_from_the_tree",
)


def test_the_scope_flag_reads_true_in_dev_after_the_paused_lane_tests(tmp_path: Path) -> None:
    env = {
        k: v for k, v in os.environ.items() if k not in ("PYTEST_ADDOPTS", "PYTEST_XDIST_WORKER", "PYFORGE_ENVIRONMENT")
    }
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-p",
            "no:randomly",
            "-p",
            "no:cacheprovider",
            "-p",
            "no:xdist",
            "-q",
            f"--basetemp={tmp_path / 'basetemp'}",
            *ORDER,
        ],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]
    assert "7 passed" in result.stdout, result.stdout[-2000:]
