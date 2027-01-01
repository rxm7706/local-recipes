---
id: 1
type: story
title: "the ticket store is read in process without its lock"
parent: epic-marshal-dispatches-independent-stories-together
covers: [MARSHL-CAP-319]
after: []
refined: true
hitl: false
risk: high
flag:
  key: pyforge.marshal.parallel_dispatch
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "read-only ticket-store calls still take the exclusive lock"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-marshal.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-dispatches-independent-stories-together/epic-marshal-dispatches-independent-stories-together.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md"]
surface: ["src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-core/**", "docs/foundry/upstream-todos.yaml", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/test-architecture.md"]
---

# the ticket store is read in process without its lock

## Description

Read-only ticket-store calls run in process without the exclusive lock. `tickets.py` is not edited. A detector run at `--jobs 4` shows no ticket-store timeout.

A wrong read can hide a ticket. That is high risk.

## Requirements

- **MARSHL-CAP-319 — read:** WHEN a caller reads the ticket store, the call shall run in process.
- **MARSHL-CAP-319 — lock:** WHEN a caller reads the ticket store, the call shall take no exclusive lock.
- **MARSHL-CAP-319 — tickets:** This Story shall not edit `_bmad/method/scripts/tickets.py`.
- **MARSHL-CAP-319 — jobs:** WHEN detectors run at `--jobs 4`, they shall show no ticket-store timeout.
- **MARSHL-CAP-319 — flag:** WHILE `pyforge.marshal.parallel_dispatch` is off, read-only calls shall still take the exclusive lock.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the rest of Epic 146, which stays for Wave 5.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MARSHL-CAP-319 read | a read-only ticket-store call | the call runs in process | unit test |
| MARSHL-CAP-319 lock | a read-only ticket-store call | no exclusive lock is taken | unit test |
| MARSHL-CAP-319 tickets | the Story diff | tickets.py is unchanged | unit test |
| MARSHL-CAP-319 jobs | detectors at --jobs 4 | no ticket-store timeout | unit test |
| MARSHL-CAP-319 flag | the flag off | the exclusive lock is still taken | unit test |

Verify:

- MARSHL-CAP-319 read: given a read-only ticket-store call, the call runs in process (unit test).
- MARSHL-CAP-319 lock: given a read-only ticket-store call, no exclusive lock is taken (unit test).
- MARSHL-CAP-319 tickets: given the Story diff, tickets.py is unchanged (unit test).
- MARSHL-CAP-319 jobs: given detectors at --jobs 4, no ticket-store timeout (unit test).
- MARSHL-CAP-319 flag: given the flag off, the exclusive lock is still taken (unit test).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-dispatches-independent-stories-together/epic-marshal-dispatches-independent-stories-together.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-319
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Beyond the criteria: a detector run at --jobs 4 is timed against the 30 s ticket-store limit.
- Decision: 2026-12-31 — Wave 4 step 4b. Marshal Story 146.1. tickets.py is not edited. It may land beside herald Story 77.3.
- Waits on steward Story 248.1 and marshal bug 87.25. Those waits are Notes, not `after` ids.
