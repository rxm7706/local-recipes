"""NFR-4 speed-budget benchmark for ``doctor check`` (Story 1.5, PRD SM-C1's
"five-second pre-flight promise"). A REAL, UNMOCKED end-to-end run against
this monorepo's own root -- unlike ``pyforge-warden``'s orchestration-only
``test_perf_overhead.py`` (which stubs real engines to isolate code-level
regressions), Doctor's NFR-4 claim is about the real work of a real run, so
nothing here is mocked.

Repo-root resolution mirrors ``test_checks_env_hygiene.py``'s own
``_REPO_ROOT = Path(__file__).resolve().parents[6]`` idiom (this file sits
at the identical ``tests/unit/`` depth, so the same parent count lands at
the monorepo root) -- skipped outside a monorepo checkout (no ``.claude/``
directory present), mirroring that file's own skip idiom for the golden
``_http.py`` fixture.

One untimed warm-up run, then five timed ones judged by their median
(Story 41.4, DW-FU-6-6-8 / DW-FU-18-2). The first run on a cold worktree
pays for imports and an unwarmed filesystem cache, and a loaded host adds
one-off spikes; under the old max-of-three either one failed the gate with
the code unchanged (4.2s-10.5s measured on identical code). The budget
itself is unchanged: a warm median over it is still a real regression
(measured 2026-10-04: warm-up plus five runs in 10.9s, about 1.8s a run).
Not warden's 30-iteration convention -- each run costs real seconds.

The budget is judged on the CPU each run spends, not its wall time (Story
44.1). ``doctor check`` is single-threaded and CPU-bound: measured
2026-10-12 at ``c447946b3f``, one run spends 2.75s of CPU against 2.73s of
wall time on an idle machine, about 95% of it in its own ``env_hygiene``
scan, with only about 0.4s in child processes. CPU time therefore equals
the idle wall time the five-second promise is about, and it stretches far
less than wall time when other processes share the cores. In local
``pr-preflight`` about twenty lanes on sixteen cores stretched the same
work's wall time to medians of 5.19s-7.26s. CPU does rise under load (shared
SMT cores, a lower clock): with 16-32 busy loops beside it a run spent
3.6-4.0s of CPU, so the margin under load is about 1.25x, not the idle 1.8x
(DW-doctor-44-1 tracks it). CPU here is ``os.times()`` user plus system, for
this process and for the child processes it waited on; on Windows
``os.times()`` reports no child CPU, so there the measure undercounts. Time a
run spends blocked (a network wait, a sleep) is not CPU, so this measure
would not see it; ``doctor check`` is offline by design (NFR-1). Each run's
wall time is still reported beside its CPU when the budget warns or fails.

Doctor bug 99.1 (operator ruling 2026-12-31): five seconds is the target
and ten seconds is the limit. A median CPU at most 5.0 s passes with no
warning. A median over 5.0 s and at most 10.0 s passes and warns, naming
the median and the five timed runs. A median over 10.0 s fails. In CI the
warning also writes a GitHub ``::warning`` annotation. The live
``doctor check`` measurement below is unchanged.
"""

from __future__ import annotations

import os
import statistics
import subprocess
import sys
import time
from collections.abc import Callable
from pathlib import Path

import pytest

from pyforge.doctor.__main__ import main
from pyforge.doctor.checks import registry

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Guarded, unlike the sibling's bare `parents[6]` (review finding): at
# module scope an IndexError from a shallower-than-7-levels layout (e.g. an
# extracted sdist) would be a COLLECTION error for the whole file instead
# of the skip the docstring promises. None -> the test skips.
try:
    _REPO_ROOT: Path | None = Path(__file__).resolve().parents[6]
except IndexError:
    _REPO_ROOT = None

# PRD SM-C1's own number, adopted verbatim (not a newly-invented budget).
# Measured 2026-10-12 (Story 44.1): about 2.75s of CPU a run idle, 3.6-4.0s
# under heavy load -- about 1.8x headroom idle, 1.25x loaded.
# Bug 99.1: 5.0 s is the target; 10.0 s is the fail line (operator 2026-12-31).
_BUDGET_SECONDS = 5.0
_FAIL_SECONDS = 10.0
_WARMUP_ITERATIONS = 1
_ITERATIONS = 5


def _speed_budget_detail(
    median_cpu: float, cpu_runs: list[float] | tuple[float, ...], wall_runs: list[float] | tuple[float, ...]
) -> str:
    """One line naming the median CPU and the five timed runs as cpu/wall."""
    runs = [f"{c:.2f}/{w:.2f}" for c, w in zip(cpu_runs, wall_runs, strict=True)]
    return (
        f"doctor check spent a median {median_cpu:.2f}s of CPU (judged; timed runs as cpu/wall: "
        f"{runs}, after {_WARMUP_ITERATIONS} warm-up) against the monorepo root -- target "
        f"{_BUDGET_SECONDS}s, fail over {_FAIL_SECONDS}s (PRD SM-C1)"
    )


def _write_github_warning(message: str) -> None:
    """Write a GitHub Actions warning annotation on the real stdout.

    pytest captures stdout, so a passing test's ``print`` would never reach
    the runner log GitHub scans for ``::warning``.
    """
    sys.__stdout__.write(f"::warning title=doctor speed budget::{message}\n")
    sys.__stdout__.flush()


def judge_speed_budget(
    median_cpu: float,
    cpu_runs: list[float] | tuple[float, ...],
    wall_runs: list[float] | tuple[float, ...],
) -> None:
    """Pass at most 5 s, warn over 5 s and at most 10 s, fail over 10 s."""
    if median_cpu <= _BUDGET_SECONDS:
        return
    detail = _speed_budget_detail(median_cpu, cpu_runs, wall_runs)
    if median_cpu <= _FAIL_SECONDS:
        print(f"WARN: {detail}")
        if os.environ.get("GITHUB_ACTIONS") == "true":
            _write_github_warning(detail)
        return
    raise AssertionError(detail)


def _cpu_seconds() -> float:
    """User plus system CPU for this process and its waited-on children."""
    times = os.times()
    return times.user + times.system + times.children_user + times.children_system


def _wall_and_cpu(run: Callable[[], object]) -> tuple[float, float]:
    """Call ``run`` once and return the ``(wall, cpu)`` seconds it took.

    CPU counts this process and every child process ``run`` waited on
    (``os.times()``'s ``children_*`` fields only grow when a child is reaped),
    so a check that shells out to ``git`` or ``deptry`` is charged for them."""
    wall_start = time.monotonic()
    cpu_start = _cpu_seconds()
    run()
    return time.monotonic() - wall_start, _cpu_seconds() - cpu_start


def _burn_cpu(seconds: float) -> None:
    start = time.process_time()
    while time.process_time() - start < seconds:
        pass


def test_wall_and_cpu_counts_cpu_burned_in_process():
    _, cpu = _wall_and_cpu(lambda: _burn_cpu(0.3))
    assert cpu >= 0.25, f"0.3s of in-process CPU read as {cpu:.3f}s"


def test_wall_and_cpu_does_not_count_a_sleep():
    wall, cpu = _wall_and_cpu(lambda: time.sleep(0.3))
    assert wall >= 0.3
    assert cpu < 0.1, f"a 0.3s sleep read as {cpu:.3f}s of CPU"


@pytest.mark.skipif(sys.platform == "win32", reason="os.times() reports no child-process CPU on Windows")
def test_wall_and_cpu_counts_a_waited_child_process():
    child = "import time\nstart = time.process_time()\nwhile time.process_time() - start < 0.3:\n    pass\n"
    _, cpu = _wall_and_cpu(lambda: subprocess.run([sys.executable, "-c", child], check=True))
    assert cpu >= 0.25, f"a child burning 0.3s of CPU read as {cpu:.3f}s"


def test_doctor_check_completes_within_the_five_second_budget(capsys):
    if _REPO_ROOT is None or not (_REPO_ROOT / ".claude").is_dir():
        pytest.skip("not running inside the local-recipes monorepo checkout")

    engines_suite_size = len(registry.list_checks(category="engines"))
    cpu_runs: list[float] = []
    wall_runs: list[float] = []
    for iteration in range(_WARMUP_ITERATIONS + _ITERATIONS):
        exit_codes: list[int] = []
        wall, cpu = _wall_and_cpu(lambda: exit_codes.append(main(["check", str(_REPO_ROOT)])))
        exit_code = exit_codes[0]
        if iteration >= _WARMUP_ITERATIONS:
            cpu_runs.append(cpu)
            wall_runs.append(wall)
        # Only the timing is under budget-test here -- a real environment's
        # engine availability (FAIL) or env-hygiene hits (WARN, never
        # gating) are both acceptable outcomes; a crash (any other exit) is
        # not.
        assert exit_code in {0, 2}
        # Guard against a VACUOUS pass (review finding): a fully-degraded
        # warden collapses the engines category to one instant sentinel
        # Finding, so "fast" and "broken-and-therefore-fast" would both
        # satisfy the budget. A run that did the real work always reports
        # at least the full engines suite (warden's gather is
        # all-or-nothing: healthy OR engines-missing both yield every
        # named check), plus any env findings on top.
        header = capsys.readouterr().out.splitlines()[0]
        findings_count = int(header.split(":")[1].split("finding(s)")[0])
        assert findings_count >= engines_suite_size, (
            f"only {findings_count} finding(s) -- the run degraded to a "
            "sentinel instead of doing the real end-to-end work, so this "
            "benchmark's timing is meaningless"
        )

    assert len(cpu_runs) == _ITERATIONS
    median_cpu = statistics.median(cpu_runs)
    judge_speed_budget(median_cpu, cpu_runs, wall_runs)
