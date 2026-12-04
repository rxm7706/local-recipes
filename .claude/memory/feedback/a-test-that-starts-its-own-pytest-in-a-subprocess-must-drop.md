---
name: "a-test-that-starts-its-own-pytest-in-a-subprocess-must-drop"
description: "A test that starts its own pytest drops every PYTEST_* variable; the preflight's --basetemp and options leak in"
metadata:
  type: feedback
---

A test that starts its own pytest in a subprocess must drop the inherited `PYTEST_*` variables from the child's environment. `pr-preflight` runs every lane with `PYTEST_ADDOPTS` carrying `--basetemp=<lane scratch>/pytest-basetemp -o cache_dir=...` (`preflight._lane_scratch_env`), and CI jobs set `PYTEST_ADDOPTS` and `PYTEST_XDIST_AUTO_NUM_WORKERS` too. A child pytest that inherits them shares, and at session start clears, the parent's basetemp, and takes its worker count and options.

**Why:** PR #2488's first full preflight failed eight tests of `test_skip_guard.py` with exit 4: the child pytest, whose working directory sat under the lane's basetemp, inherited `PYTEST_ADDOPTS=--basetemp=<dir>` (commit 27d3298921, mason Story 51.1).

**How to apply:** build the child's env as `{k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}` and pass any option the test needs explicitly. Reproduce a lane-only failure with the lane's `--basetemp` first.
