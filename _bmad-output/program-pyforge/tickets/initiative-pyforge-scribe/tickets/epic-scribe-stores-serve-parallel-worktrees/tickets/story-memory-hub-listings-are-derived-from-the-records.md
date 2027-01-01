---
id: 1
type: story
title: "memory hub listings are derived from the records"
parent: epic-scribe-stores-serve-parallel-worktrees
covers: [SCRIBE-CAP-53]
after: ["72.1", "72.2", "72.3"]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.scribe.gate.bmad_estate
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "a capture still edits the shared hub listing"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-scribe.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-stores-serve-parallel-worktrees/epic-scribe-stores-serve-parallel-worktrees.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md"]
surface: ["src/shared/packages/pyforge-scribe/**", ".agents/memory/**", "scripts/harness_projection.py", "scripts/docs_bmad_estate.py", "scripts/bmad_estate_check.py", "AGENTS.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/test-architecture.md"]
---

# memory hub listings are derived from the records

## Description

Memory hub listings are derived from the records. A capture writes only the new record. Two branches that capture memory no longer rewrite one hub file.

## Requirements

- **SCRIBE-CAP-53 — derive:** WHEN a hub is read, Scribe shall derive its listing from the records.
- **SCRIBE-CAP-53 — capture:** WHEN `scribe capture` writes a record, it shall write only that new record.
- **SCRIBE-CAP-53 — flag:** WHILE `pyforge.scribe.gate.bmad_estate` is off, a capture shall still edit the shared hub listing.

## Invariants & Boundaries

- Must not change: the SKF block of `AGENTS.md`.
- Not in this Story: the rest of Epic 73, which stays for Wave 5.
- Waits on Stories 72.1, 72.2 and 72.3. Those Stories are done.
- Waits on doctor Stories 94.1 and 95.1. That wait is a Note, not an `after` id.
- Waits on scribe bug 44.13, which lands in Wave 4 step 1.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| SCRIBE-CAP-53 derive | a hub read | the listing comes from the records | unit test |
| SCRIBE-CAP-53 capture | a capture | only the new record is written | unit test |
| SCRIBE-CAP-53 flag | the flag off | the shared hub listing is edited | unit test |

Verify:

- SCRIBE-CAP-53 derive: given a hub read, the listing comes from the records (unit test).
- SCRIBE-CAP-53 capture: given a capture, only the new record is written (unit test).
- SCRIBE-CAP-53 flag: given the flag off, the shared hub listing is edited (unit test).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-scribe-stores-serve-parallel-worktrees/epic-scribe-stores-serve-parallel-worktrees.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-53
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Decision: 2026-12-31 — Wave 4 step 2c. Story 73.1 lands after doctor Stories 94.1 and 95.1.
