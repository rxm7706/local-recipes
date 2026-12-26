---
type: epic
title: "Foundation & the Write Guard"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-148, MARSHL-REQ-140, MARSHL-REQ-88, MARSHL-REQ-93, MARSHL-REQ-142, MARSHL-CAP-18, MARSHL-REQ-141]
sources: []
companions: []
after: []
status: done
risk: low
---

# Foundation & the Write Guard

## Description

**Goal:** The seed module tree (inside `pyforge-marshal`), the exit-code taxonomy, the single write primitive with its
never-write guard, the manifest schema and loader, the actual V1 model manifest, and the
Copier fit spike. **Nothing else can be built safely until the guard exists** — every
subsequent component assumes writes are already policed.

**Audit note (Phase 1 backlog-truth, 2026-08-10, amended post-blind-review —
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/implementation-readiness-report-2026-08-10/implementation-readiness-report-2026-08-10.md`).** All E7-E12 FR/AD
citations were mechanically re-issued this date from the architecture's recorded 2026-08-08
mapping (satellite `FR1..FR62` → `FR-66..FR-127`, `AD-01..15` → `AD-51..65`; 195 references;
the retired `NFR-O1` → `NFR-12` per the PRD's own retirement row; S-12.5's typer/rich AC
re-issued to the *amended* AD-51, which forbids what the original ordered). **The `genesis`
naming contradiction (architecture-internal: the original AD-64/FR-118 vs Part II's
retirement) is RESOLVED — 2026-08-10 correct-course, operator decision: the seed installer
lives INSIDE `pyforge-marshal`.** AD-64 re-issued (no new package; `pyforge.marshal.seed`
subpackage; `marshal seed <verb>` on the shipped tree; templates as package data), FR-118
re-issued, Part II's binding names re-issued (state `.marshal/seed-state.yml`), Story 7.1
re-scoped to the seed module tree + subparser stub, S-12.1's wiring ACs re-issued, and
every E7-E12 story now carries a `Surface:` line. Prose "Genesis" survives only as the
capability's satellite-era name and binds nothing. **The block is dispatchable WITH ONE CROSS-EPIC GATE** (added by the FR-128..163
decomposition, PRD § 16.8): **S-14.1/S-14.2 (pyforge-core leaf + atomic write) land before
S-7.2/S-7.3**, whose ACs would otherwise mint atomic-write copy #21 and lattice copy #6 —
their Deps lines now carry it. Order: 7.1 → (14.1/14.2 →) 7.2/7.3 → 7.6 spike gate →
E8..E12; 8-5 stays correctly blocked on its cross-epic dep (S-10.2).

## Outcome

Goal: The seed module tree (inside `pyforge-marshal`), the exit-code taxonomy, the single write primitive with its never-write guard, the manifest schema and loader, the actual V1 model manifest, and the Copier fit spike.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `undeclared_after` and `order_conflict`): this Epic waits on Epic 14 in the initiative's `tickets.toml`, so the breakdown puts it after that Epic; the epic-level `after` lines record the waits that its Stories' `after` already named.
