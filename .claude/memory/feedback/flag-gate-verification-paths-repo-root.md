---
name: "flag-gate-verification-paths-repo-root"
description: "Name a flagged story spec's Verification test files from the repo root; run flag_gate_check --spec after setting done"
metadata:
  type: feedback
---

A story spec that carries a `flag:` block must name its test files in `## Verification` by their repo-root path (src/shared/packages/<pkg>/tests/...), and only a `done` spec is judged, so check it after flipping the status, not before.

**Why:** `scripts/flag_gate_check.py` resolves each named test file against the repository root (`_read_test`) and reds `flag-test-file-missing` (or `flag-test-not-two-state` when no named test runs the key in both states), but only for a `done` spec. A package-relative path such as `tests/unit/...` passes every check while the spec is `in-progress`, including dispatch's pre-launch flag consult, then reds `detectors-ci`. Atlas Story 37.5 on 2026-10-23 lost a ~25-minute full preflight to it.

**How to apply:** write Verification paths from the repo root and include the test that builds both flag states. After setting `status: done`, run `python scripts/flag_gate_check.py --spec <story-spec-path>` (exit 0 is pass or warn, 1 red, 2 could not judge) before the full preflight.
