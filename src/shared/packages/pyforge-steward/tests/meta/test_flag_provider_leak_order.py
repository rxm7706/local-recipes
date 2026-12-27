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

Three more tests did the same to the shipped tree's ``dev`` source, and a full preflight of 2026-12-27 went red on it:
the machine-baseline flag read as off in ``dev``. ``tests/conftest.py`` now forgets the remembered source after every
test, so the next read installs its own provider. That covers the first order too, whatever the preflight tests leave
behind. The second guard runs each of the three before that flag's test, and once with a flagd provider of another tree
already live: the fixture then puts that one back, not the no-op provider.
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


BASELINE_FLAG = (
    "src/shared/packages/pyforge-steward/tests/meta/test_machine_baseline_policy.py"
    "::test_the_flag_reads_off_in_production_and_on_in_staging_and_dev[dev-True]"
)


def _run_in_order(order: tuple[str, ...], tmp_path: Path) -> subprocess.CompletedProcess[str]:
    env = {
        k: v for k, v in os.environ.items() if k not in ("PYTEST_ADDOPTS", "PYTEST_XDIST_WORKER", "PYFORGE_ENVIRONMENT")
    }
    return subprocess.run(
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
            *order,
        ],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )


def test_the_scope_flag_reads_true_in_dev_after_the_paused_lane_tests(tmp_path: Path) -> None:
    result = _run_in_order(ORDER, tmp_path)
    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]
    assert "7 passed" in result.stdout, result.stdout[-2000:]


@pytest.mark.parametrize(
    "before",
    [
        ("test_deploy_nic.py::test_each_action_runs_one_nic_subprocess_and_journals[on]",),
        ("test_deploy_nic_packs.py::test_run_nic_up_with_packs_writes_apps_labels_and_waits[on]",),
        ("test_estate.py::test_estate_verbs_respect_flag_state[on]",),
        (
            "test_marketplace_manifests.py::test_the_plugin_manifest_writer_writes_the_relative_form_while_the_flag_is_on",
            "test_deploy_nic.py::test_each_action_runs_one_nic_subprocess_and_journals[on]",
        ),
    ],
    ids=["deploy-nic", "deploy-nic-packs", "estate", "another-tree-then-deploy-nic"],
)
def test_the_baseline_flag_reads_true_in_dev_after_a_test_that_swapped_the_provider(
    before: tuple[str, ...], tmp_path: Path
) -> None:
    result = _run_in_order((*(f"{TESTS}/{test}" for test in before), BASELINE_FLAG), tmp_path)
    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]
    assert f"{len(before) + 1} passed" in result.stdout, result.stdout[-2000:]
