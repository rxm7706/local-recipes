---
name: "pyforge-steward-cutover-plan-append-writes-each-new-capabili"
description: "After cutover plan --append, set each new row's mode until --check exits 0; steward's live test fails defaulted rows"
metadata:
  type: feedback
---

`pyforge steward cutover plan --append` writes each new capability's row to `docs/foundry/capability-ledger.yaml` at `mode: rebuild` with `defaulted:`. `steward cutover plan --check` then reports one `rebuild-never-built` finding per row (exit 1), and `pyforge-steward-live-test`'s `src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py::test_the_ledger_has_no_finding_but_the_exemption` fails on them. `detectors-ci` does not run that test, and a full preflight on a planning-only diff (Dream, memlogs, Specs, epics, ledgers) skips the steward live lane, so both stay green; one tracked file under `src/` widens the run and the failure appears.

**Why:** the BMAD v7 planning change (PR #2528, 2026-12-06) appended 22 rows; its first full preflight ran 24 lanes and passed, and the run after a one-line test edit under `src/` ran 32 and failed on the ledger test. An earlier note said these rows gate nothing; that holds for `detectors-ci` only.

**How to apply:** in the change that mints a capability, run `steward cutover plan --check` after `--append` and read its exit code. Each finding names the rule that settles the mode (for a ready capability carried only by `blocked` Stories, `modes.md` rule 7: `B-only`, with a note naming the carrying Story). A mode is the operator's decision: put the rule's answer to the operator, then set the rows and re-run `--check` until it exits 0, before pushing.

A Story that reads `built` does not count: `rebuild-never-built` passes on `done` alone (`cutover_ledger_check.py`, `_DONE`). Plan the independent review and the done mark in the pull request that mints the capability (2026-12-26, doctor Story 91.1).

Enforcement: detector — src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py
