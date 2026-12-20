---
type: epic
title: "The `platform-ci-local` stubs leak no process, and the holder scan takes seconds (fix under CAP-152)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-152]
sources: []
companions: []
after: []
status: done
risk: low
---

# The `platform-ci-local` stubs leak no process, and the holder scan takes seconds (fix under STEWRD-CAP-152)

## Description

Minted 2026-10-14 from the station Dream's entry of that date (platform-ci-local stub leak) and the operator's approval
"the platform-ci-local test stubs leak processes, and the holder scan is slow". Story 63.7's stub `pg_ctl` and
`redis-server` record a bash wrapper's pid and leave its `sleep 999999` child running when that pid is stopped. On
2026-10-14 the host held 6,222 such orphans. With that many processes, the lock waiter's `readlink`-per-descriptor
holder scan took minutes, and Stories 63.7's and 89.1's lock-wait tests hit the 120 s subprocess timeout, which redded
steward 99.7's verification and marshal's pre-push preflight. A defect against STEWRD-CAP-152 (Stories 63.7, 89.1, 96.1), so
no CAP is minted. It is a new epic because Epics 63, 89 and 96 are `done`.
**HARD boundaries:**
- The fix lives in steward's three `test_platform_ci_local_*.py` files and in `scripts/platform-ci-local.sh`'s holder
  scan and contention report. Nothing else in the script changes.
- `PLATFORM_CI_LOCAL_LOCK_WAIT` and its 7200 s default, the exit codes, the contention report's format, the stage
  flags, the step names and the summary stay. No existing test function or assertion is weakened or deleted.
- No test or tool kills, counts or matches processes host-wide. Every check is scoped to the test's own marker.

## Outcome

Minted 2026-10-14 from the station Dream's entry of that date (platform-ci-local stub leak) and the operator's approval "the platform-ci-local test stubs leak processes, and the holder scan is slow".

## Requirements

- STEWRD-CAP-152: no station code assumes the `local-recipes` environment at runtime

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-152 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 101` (ledger key `epic-101`: done).
