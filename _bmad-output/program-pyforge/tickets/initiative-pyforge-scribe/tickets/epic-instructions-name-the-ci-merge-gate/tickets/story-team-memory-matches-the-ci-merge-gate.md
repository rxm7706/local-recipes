---
id: 2
type: story
title: "team memory matches the CI merge gate"
parent: epic-instructions-name-the-ci-merge-gate
covers: [SCRIBE-CAP-52]
after: [1]
refined: true
hitl: false
risk: low
flag:
  key: pyforge.scribe.gate.team_memory
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the team-memory check runs"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-instructions-name-the-ci-merge-gate/epic-instructions-name-the-ci-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md"]
surface: [".agents/memory/**", ".cursor/rules/team-memory-index.mdc", "src/shared/packages/pyforge-scribe/tests/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# team memory matches the CI merge gate

## Description

Team memory corrects the skip-denial and auto-merge records and records the amendments to rulings D2 and D3.

Only prose changes, so this is low risk.

## Requirements

- **SCRIBE-CAP-52 — skip:** Team memory shall state that no session hook denies a skipped local preflight.
- **SCRIBE-CAP-52 — auto:** Team memory shall state that auto-merge is on for the repository.
- **SCRIBE-CAP-52 — rulings:** Team memory shall record the 2026-12-29 amendments to rulings D2 and D3.
- **SCRIBE-CAP-52 — stale:** Each live team-memory record that requires a full preflight before a push shall be superseded.
- **SCRIBE-CAP-52 — decisions:** Team memory shall record the 12 decisions of 2026-12-29 on gate flags, post-merge work and deferred reviews.
- **SCRIBE-CAP-52 — amendments:** Team memory shall record the eight decisions of 2026-12-30 that amend the parallel-work plan.
- **SCRIBE-CAP-52 — mason answer:** Team memory shall record that only MASON-REQ-45 is removed from MASON-CAP-7.
- **SCRIBE-CAP-52 — ledger answer:** Team memory shall record that later-phase capabilities stay pending until their Stories are minted.
- **SCRIBE-CAP-52 — exemption answer:** Team memory shall record that `no-new-user-surface`, `docs-only` and `standalone-product` retire as exemptions for new Stories.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| SCRIBE-CAP-52 skip | the preflight-gates hub | it states that no hook denies the skip | read-through |
| SCRIBE-CAP-52 auto | the landing-ledger hub | it states that auto-merge is on | read-through against the live setting |
| SCRIBE-CAP-52 rulings | the project hub | it records both amendments | read-through |
| SCRIBE-CAP-52 stale | live team-memory records | none requires a full preflight before a push | search of the live records |
| SCRIBE-CAP-52 decisions | the project hub | it records the 12 decisions | read-through |
| SCRIBE-CAP-52 amendments | the project hub | it records the eight decisions of 2026-12-30 | read-through |
| SCRIBE-CAP-52 mason answer | the project hub | it records the MASON-REQ-45 answer | read-through |
| SCRIBE-CAP-52 ledger answer | the project hub | it records the pending-ledger answer | read-through |
| SCRIBE-CAP-52 exemption answer | the project hub | it records the three retired exemptions | read-through |
| SCRIBE-CAP-52 flag states | `pyforge.scribe.gate.team_memory` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-scribe/tests/unit/test_team_memory_flag.py` |

Verify:

- SCRIBE-CAP-52 skip: given the preflight-gates hub, it states that no hook denies the skip (read-through).
- SCRIBE-CAP-52 auto: given the landing-ledger hub, it states that auto-merge is on (read-through against the live setting).
- SCRIBE-CAP-52 rulings: given the project hub, it records both amendments (read-through).
- SCRIBE-CAP-52 stale: given live team-memory records, none requires a full preflight before a push (search of the live records).
- SCRIBE-CAP-52 decisions: given the project hub, it records the 12 decisions (read-through).
- SCRIBE-CAP-52 amendments: given the project hub, it records the eight decisions of 2026-12-30 (read-through).
- SCRIBE-CAP-52 mason answer: given the project hub, it records the MASON-REQ-45 answer (read-through).
- SCRIBE-CAP-52 ledger answer: given the project hub, it records the pending-ledger answer (read-through).
- SCRIBE-CAP-52 exemption answer: given the project hub, it records the three retired exemptions (read-through).
- SCRIBE-CAP-52 flag states: `src/shared/packages/pyforge-scribe/tests/unit/test_team_memory_flag.py` runs `pyforge.scribe.gate.team_memory` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-instructions-name-the-ci-merge-gate/epic-instructions-name-the-ci-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-52
- dream — docs/dreams/pyforge-scribe.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Dated rulings stay as written; each amendment is a new record that supersedes the old one.
- This Story follows 72.1. It does not wait on doctor Story 96.4.
- Decision: 2026-12-30 — this Story still follows 72.1, so it starts after steward Story 241.4.
