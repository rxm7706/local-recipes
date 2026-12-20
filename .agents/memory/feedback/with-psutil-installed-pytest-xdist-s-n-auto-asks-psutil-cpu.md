---
name: "with-psutil-installed-pytest-xdist-s-n-auto-asks-psutil-cpu"
description: "Size an xdist job with PYTEST_XDIST_AUTO_NUM_WORKERS; -n auto counts physical cores, and judge it by each job's median"
metadata:
  type: feedback
---

With psutil installed, pytest-xdist's `-n auto` asks `psutil.cpu_count(logical=False)`: physical cores, not vCPUs. On a 4-vCPU `ubuntu-latest` runner that is two workers, so every `-n auto` job ran on half its vCPUs (xdist `plugin.py`, `pytest_xdist_auto_num_workers`; found by mason Story 51.1, run 47406463950). The estate convention is that a task keeps `-n auto` and its caller sizes it with `PYTEST_XDIST_AUTO_NUM_WORKERS`, which xdist reads first: the workflows set it at workflow level, a job overrides it in its own `env`, and the local preflight sets it per lane.

**Why:** four workers cut the full CFE net from 93 s to 52 s on CI, but six jobs ran slower on four than their two-worker median (steward Story 160.1, PR #2488): per-worker setup, or tests that contend for memory and I/O.

**How to apply:** size a job's workers through `PYTEST_XDIST_AUTO_NUM_WORKERS`, never by editing the task's `-n`. Before keeping a new count, compare each job against its median over recent runs at the old count, not one run; keep the old count where no new sample beats the median.
