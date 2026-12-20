---
name: "a-quiet-pytest-run-q-under-pytest-xdist-prints-no-created-n"
description: "Read an xdist job's worker count from the step env in the CI log; a -q run prints no created: line"
metadata:
  type: feedback
---

A quiet pytest run (`-q`) under pytest-xdist prints no `created: N/N workers` line: xdist's `TerminalDistReporter.getstatus` returns the worker line only when verbosity is 0 or more, and "bringing up nodes..." otherwise (xdist `dsession.py`). The estate's xdist tasks pass `-q`, so their CI logs never name a worker count.

**Why:** steward Story 160.1's acceptance criteria first named the `created:` line as evidence; the independent review found the quiet tasks never print it, and the criteria moved to the step's `env`.

**How to apply:** read a job's worker count from the step's `env` block in the CI log (`PYTEST_XDIST_AUTO_NUM_WORKERS: 4`), or from the workflow's own `env`. Never cite a `created:` line as evidence for a task that passes `-q`.
