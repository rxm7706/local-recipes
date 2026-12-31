---
name: "never-pipe-print-n-join-items-into-while-read-under-set-euo"
description: "Never pipe an empty-join list into while-read under pipefail; capture it and skip blanks"
metadata:
  type: feedback
---

Never pipe `print('\n'.join(items))` into `while read` under `set -euo pipefail`. An empty list still prints one blank line; `[ -n "$item" ]` then fails, the loop's last status is 1, and pipefail exits the step before the next command runs. Capture the list, skip blank names, then continue.

**Why:** steward Story 241.2, PR #88, Detectors job 163752315410 (2026-12-31). The prove-rows step installed pyforge-guild, then exited 1 with no prove_rows_gate output. Locally `branch_environments` returned `[]`, and the old pipeline exited 1.

**How to apply:** In a workflow step that installs environments named by a Python list, assign `row_envs="$(…)"`, loop with a here-string only when the string is non-empty, and keep the gate command after the loop. Cover the empty list by executing the step's `run:` script.

Enforcement: prose — Detectors prove-rows step and test_prove_rows_ci_workflow
