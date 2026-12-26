"""The full net's skip guard (mason Story 51.1, spec-pyforge-steward:CAP-175).

`test-ci` sets `CFE_NET_SKIP_GUARD=1`. Under it, `tests/_skip_guard.py` fails the
session when a test or a module is skipped for a reason outside the net's expected
list, so a tool a slimmer environment drops cannot turn its tests into silent skips.
The guard reads the skip reports on the controlling process; xdist forwards both test
and collection skips there, so the guard holds serial and under xdist alike.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

import _skip_guard

TESTS_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = TESTS_DIR.parents[3]

_UNEXPECTED = '''
import pytest

missing = pytest.importorskip("cfe_skip_guard_no_such_module")


def test_never_runs():
    pass
'''

_UNEXPECTED_IN_TEST = '''
import pytest


def test_tool_missing():
    pytest.skip("conda-smithy is not installed")


def test_passes():
    pass
'''

_EXPECTED = '''
import pytest


def test_atlas():
    pytest.skip("conda_forge_atlas.db missing or empty")


def test_passes():
    pass
'''


_UNEXPECTED_IN_SETUP = '''
import pytest


@pytest.fixture
def smithy():
    pytest.skip("conda-smithy is not installed")


def test_lint(smithy):
    pass
'''

_QUIET = '''
import pytest


@pytest.mark.xfail(reason="tool missing")
def test_xfailed():
    assert False


@pytest.mark.xfail(reason="tool missing")
def test_xpassed():
    pass


@pytest.mark.skipif(True, reason="conda_forge_atlas.db missing or empty")
def test_expected_skipif():
    pass


def test_deselected_tool_missing():
    pytest.skip("conda-smithy is not installed")


def test_passes():
    pass
'''


def _run(
    tmp_path: Path, body: str, *, guard: bool, workers: int = 0, extra: tuple[str, ...] = ()
) -> subprocess.CompletedProcess:
    (tmp_path / "pytest.ini").write_text("[pytest]\n")
    (tmp_path / "test_case.py").write_text(body)
    # The child is its own pytest session: drop the outer run's PYTEST_* settings. The full
    # preflight exports PYTEST_ADDOPTS=--basetemp=<dir>, and this child's cwd sits under it.
    env = {k: v for k, v in os.environ.items() if k != _skip_guard.ENV and not k.startswith("PYTEST_")}
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(TESTS_DIR), env.get("PYTHONPATH")]))
    if guard:
        env[_skip_guard.ENV] = "1"
    quiet = () if "no:terminal" in extra else ("-q",)  # -q belongs to the terminal plugin
    cmd = [sys.executable, "-m", "pytest", "-p", "_skip_guard", "-p", "no:cacheprovider", *quiet, *extra, str(tmp_path)]
    if workers:
        cmd += ["-n", str(workers)]
    return subprocess.run(cmd, cwd=tmp_path, env=env, capture_output=True, text=True, timeout=120)


def test_an_unexpected_module_skip_fails_a_serial_run(tmp_path):
    result = _run(tmp_path, _UNEXPECTED, guard=True)
    assert result.returncode == pytest.ExitCode.TESTS_FAILED, result.stdout + result.stderr
    assert "cfe_skip_guard_no_such_module" in result.stdout


def test_an_unexpected_test_skip_fails_a_run_under_xdist(tmp_path):
    result = _run(tmp_path, _UNEXPECTED_IN_TEST, guard=True, workers=2)
    assert result.returncode == pytest.ExitCode.TESTS_FAILED, result.stdout + result.stderr
    assert "conda-smithy is not installed" in result.stdout


def test_an_unexpected_module_skip_fails_a_run_under_xdist(tmp_path):
    result = _run(tmp_path, _UNEXPECTED, guard=True, workers=2)
    assert result.returncode == pytest.ExitCode.TESTS_FAILED, result.stdout + result.stderr
    assert "cfe_skip_guard_no_such_module" in result.stdout


def test_an_unexpected_skip_in_fixture_setup_fails_a_run(tmp_path):
    result = _run(tmp_path, _UNEXPECTED_IN_SETUP, guard=True)
    assert result.returncode == pytest.ExitCode.TESTS_FAILED, result.stdout + result.stderr
    assert "conda-smithy is not installed" in result.stdout


def test_the_guard_holds_without_the_terminal_reporter(tmp_path):
    result = _run(tmp_path, _UNEXPECTED_IN_TEST, guard=True, extra=("-p", "no:terminal"))
    assert result.returncode == pytest.ExitCode.TESTS_FAILED, result.stdout + result.stderr
    assert "conda-smithy is not installed" in result.stderr


def test_an_expected_skip_passes(tmp_path):
    result = _run(tmp_path, _EXPECTED, guard=True)
    assert result.returncode == pytest.ExitCode.OK, result.stdout + result.stderr


def test_xfail_xpass_an_expected_skipif_and_a_deselected_skip_pass_under_xdist(tmp_path):
    result = _run(tmp_path, _QUIET, guard=True, workers=2, extra=("-k", "not deselected"))
    assert result.returncode == pytest.ExitCode.OK, result.stdout + result.stderr


def test_without_the_variable_an_unexpected_skip_passes(tmp_path):
    result = _run(tmp_path, _UNEXPECTED_IN_TEST, guard=False)
    assert result.returncode == pytest.ExitCode.OK, result.stdout + result.stderr


def test_the_suite_conftest_registers_the_guard(request):
    for hook, impl in (
        (request.config.hook.pytest_sessionfinish, _skip_guard.pytest_sessionfinish),
        (request.config.hook.pytest_sessionstart, _skip_guard.pytest_sessionstart),
        (request.config.hook.pytest_collectreport, _skip_guard.pytest_collectreport),
        (request.config.hook.pytest_runtest_logreport, _skip_guard.pytest_runtest_logreport),
    ):
        assert impl in {hookimpl.function for hookimpl in hook.get_hookimpls()}, hook.name


def test_the_full_net_task_runs_under_xdist_with_the_guard_on():
    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text())
    task = manifest["feature"]["cfe-tasks"]["tasks"]["test-ci"]
    assert "-n auto" in task["cmd"] and "--dist loadgroup" in task["cmd"], task["cmd"]
    assert task.get("env", {}).get(_skip_guard.ENV) == "1", task
