---
id: 1
type: story
title: "bookkeeping memlog entries go to per-Story files"
parent: epic-parallel-planning-keeps-records-and-ids-apart
covers: [DOCTOR-CAP-123]
after: ["94.1"]
refined: true
hitl: false
risk: high
flag:
  key: pyforge.doctor.parallel_planning
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "bookkeeping entries still append to the shared memlog"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-doctor.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-parallel-planning-keeps-records-and-ids-apart/epic-parallel-planning-keeps-records-and-ids-apart.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md"]
surface: ["src/shared/packages/pyforge-doctor/**", "scripts/memlog.py", "scripts/detectors.py", "scripts/deferred_work_check.py", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md"]
---

# bookkeeping memlog entries go to per-Story files

## Description

Bookkeeping entries go to per-Story files. Readers merge those files with the memlog. Two branches no longer rewrite one memlog.

A missed reader can drop a bookkeeping line. That is high risk.

## Requirements

- **DOCTOR-CAP-123 — files:** WHEN Doctor writes a bookkeeping entry, that entry shall go to a per-Story file.
- **DOCTOR-CAP-123 — merge:** WHEN a reader reads a memlog, it shall merge the per-Story files with that memlog.
- **DOCTOR-CAP-123 — branches:** WHEN two branches append bookkeeping, the merge of those branches shall succeed with no manual repair.
- **DOCTOR-CAP-123 — flag:** WHILE `pyforge.doctor.parallel_planning` is off, bookkeeping entries shall still append to the shared memlog.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the rest of Epic 95, which stays for Wave 5.
- Waits on Story 94.1 alone.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| DOCTOR-CAP-123 files | a bookkeeping write | the entry is in a per-Story file | unit test |
| DOCTOR-CAP-123 merge | a reader of a memlog | the per-Story files are merged | unit test |
| DOCTOR-CAP-123 branches | two branches that append bookkeeping | the merge succeeds | unit test |
| DOCTOR-CAP-123 flag | the flag off | the shared memlog still receives the entry | unit test |

Verify:

- DOCTOR-CAP-123 files: given a bookkeeping write, the entry is in a per-Story file (unit test).
- DOCTOR-CAP-123 merge: given a reader of a memlog, the per-Story files are merged (unit test).
- DOCTOR-CAP-123 branches: given two branches that append bookkeeping, the merge succeeds (unit test).
- DOCTOR-CAP-123 flag: given the flag off, the shared memlog still receives the entry (unit test).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-parallel-planning-keeps-records-and-ids-apart/epic-parallel-planning-keeps-records-and-ids-apart.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-123
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Beyond the criteria: a merge of two bookkeeping branches is replayed on a fixture.
- Decision: 2026-12-31 — Wave 4 step 2b. Story 95.1 waits on Story 94.1 alone, not on the rest of Epic 94.
