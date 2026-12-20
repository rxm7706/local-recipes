---
type: epic
title: "Station tests run when what they read changes (fix under CAP-159)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# Station tests run when what they read changes (fix under STEWRD-CAP-159)

## Description

Minted 2026-10-12 from the station Dream's entry of that date (station tests run when what they read changes) and the
operator's ask "Do this task here: Make steward-test run when lint_types or django pkgs change".
`.github/workflows/pyforge-station-tests.yml` runs each suite only when its own package or the shared surface moves,
while the suites read files far outside both: herald Story 38.1 changed `scripts/lint_types.py` and `django-herald`,
CI never ran `steward-test`, and steward's lint meta-test went red on `main` unseen. `pr-preflight` runs the same
`changes` shell (Story 71.2), so it skips the same suites. A defect against STEWRD-CAP-159 (Story 71.2; spec-pyforge-core
STEWRD-CAP-8 / STEWRD-CAP-10 as Kinship), so no CAP is minted; a new epic because Epic 71 is `done`. **HARD boundaries:**
- The fix lives in `.github/workflows/pyforge-station-tests.yml` and steward's tests. `pr-preflight`'s code, its
  command line, the `pre-push` hook and `PYFORGE_PREFLIGHT_SKIP` do not change; no other workflow changes.
- No suite job loses a path it fires on today. The `changes` job keeps the shape pyforge-core's
  `test_conformance_lane_wired.py` and the testing kit's `test_testing_kit_lane_wired.py` pin, and `on.pull_request`
  and `on.push` paths stay identical (`test_workflow_path_filters_match.py`).
- Which paths a job needs is derived from its tests by the new meta-test, and no read is exempt: by the operator's
  rulings of 2026-10-12, "Trigger on planning too" (planning content fires every suite that reads it) and "In steward
  (Recommended)" (the meta-test lives in steward's tests, not pyforge-core's).

## Outcome

Minted 2026-10-12 from the station Dream's entry of that date (station tests run when what they read changes) and the operator's ask "Do this task here: Make steward-test run when lint_types or django pkgs change".

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute
- CORE-CAP-8: the floor is enforced where the build happens.
- TEST-CAP-3: Shared test-support package (pyforge-testing-kit)

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 98` (ledger key `epic-98`: done).
