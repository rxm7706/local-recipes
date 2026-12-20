---
type: epic
title: "Every verdict comes home (Charter §6, generalized)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-REQ-15, DOCTOR-REQ-16, DOCTOR-CAP-20, DOCTOR-CAP-21]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every verdict comes home (Charter §6, generalized)

## Description

**Value delivered.** Epic 5 moved one verdict. This moves the rest. A detector-ownership
audit on 2026-08-08 measured the clause Charter §6 has asserted since 2026-07-28 and found
it violated fleet-wide: of **13** repo-level detectors, **10 judge an artifact another
station produces**, and not one of those 10 is Doctor's. Marshal owns the ledger, the board,
the Dream→Spec chain and the spec surface — and owns the detectors that grade all four.

**The rule, stated once.** *Marshal may own the operational guard; Doctor must own the
verdict.* Two layers, not a transfer. `promote_sprint_status.py` keeps refusing bad writes
and `--project` scoping stays; what moves is the authority to be the final word.

**Why this epic is sequenced, not parallel.** Every story lands a gather on `doctor check`,
measured at **7.04s against its documented 5.0s budget** (SM-C1, `DW-DOCTOR-2026-08-08-1`).
Adding 10 gathers to a verb already 40% over is not a detail to discover at the end — so
S-6.1 is the profile, and nothing else starts until it passes.

**Blockers found during the audit, recorded here so they are not rediscovered:**
1. `scripts/detectors.py` discovers detectors by AST-scanning `scripts/*.py`. Moving them
   into `pyforge.doctor.sources.*` returns an empty registry — the registry must be
   rewritten (S-6.2), and it is itself currently ungoverned.
2. `pyforge.doctor.sources.fleet_scan:650` does `from bmad_drift_check import …` for
   `GUILD_DREAMS`/`STATIONS`. PR #317 created that import deliberately to kill a
   hand-mirrored copy that had already caused a false positive. Moving `bmad_drift_check`
   breaks board generation unless the shared constants move first (S-6.8).
3. The `pyforge-doctor` env carries no `yaml` (needed by `chain_completeness`,
   `dream_chain`) and no `bmad_loop` (needed by `forward_dependency`). `yaml` is a plain
   library add; `bmad_loop` is a real coupling decision — the import is deliberate
   (`ACTIONABLE_STATUSES` is *derived, never restated*, so the check stays tied to real
   engine behaviour), and restating it breaks that invariant.
4. Three detectors are `runtime` scope (`dashboard_drift`, `loop_stall`, `unpushed_work`)
   and read host state (tmux, `~/.bmad-loops`); they cannot run in CI. Doctor must preserve
   the repo/runtime split internally or lose CI-ability (S-6.3).

## Outcome

Value delivered.

## Requirements

- DOCTOR-REQ-15 (FR-15): Doctor holds the verdict for every conformance detector (Charter §6, generalized) ← DOCTOR-CAP-93
- DOCTOR-REQ-16 (FR-16): The classifier recognizes a spike report ← DOCTOR-CAP-11, DOCTOR-CAP-12
- DOCTOR-CAP-20: the sweep detector
- DOCTOR-CAP-21: the runbook is the procedure of record

## Done when

- Every story of this epic is done and requirements DOCTOR-REQ-15, DOCTOR-REQ-16, DOCTOR-CAP-20, DOCTOR-CAP-21 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 6` (ledger key `epic-6`: done).
