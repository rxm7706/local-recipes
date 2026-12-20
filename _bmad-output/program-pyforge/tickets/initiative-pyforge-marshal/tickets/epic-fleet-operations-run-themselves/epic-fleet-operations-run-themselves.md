---
type: epic
title: "Fleet operations run themselves"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-132, MARSHL-REQ-155, MARSHL-REQ-156, MARSHL-REQ-157, MARSHL-CAP-231, MARSHL-CAP-232, MARSHL-REQ-158, MARSHL-REQ-159, MARSHL-REQ-160, MARSHL-REQ-161]
sources: []
companions: []
after: []
status: done
risk: low
---

# Fleet operations run themselves

## Description

**Goal:** FR-133..FR-139: the two hand-run rituals this audit performed repeatedly — loop-home
refresh and ledger promotion — become checked machinery. Convergence: FR-139's monotonic half
is ALREADY COVERED (`promote_sprint_status.py`'s terminal guard, shipped 2026-08-08, + the
ledger-regression detector) — only its lock rides along; FR-137/138 are PARTIAL (story-status
covers feed-vs-git; the landed-but-unpromoted direction is the gap).

## Outcome

Goal: FR-133..FR-139: the two hand-run rituals this audit performed repeatedly — loop-home refresh and ledger promotion — become checked machinery.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 15` (ledger key `epic-15`: done).
