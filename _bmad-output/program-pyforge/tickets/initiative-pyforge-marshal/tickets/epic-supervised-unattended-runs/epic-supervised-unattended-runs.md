---
type: epic
title: "Supervised unattended runs"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-18, MARSHL-REQ-10, MARSHL-REQ-81, MARSHL-REQ-9, MARSHL-REQ-11, MARSHL-REQ-12, MARSHL-REQ-13, MARSHL-REQ-14, MARSHL-REQ-15, MARSHL-REQ-16, MARSHL-REQ-17, MARSHL-REQ-19, MARSHL-REQ-20, MARSHL-REQ-21, MARSHL-REQ-32, MARSHL-REQ-33, MARSHL-REQ-34, MARSHL-CAP-20, MARSHL-CAP-89, MARSHL-CAP-90, MARSHL-CAP-123, MARSHL-CAP-124, MARSHL-CAP-125]
sources: []
companions: []
after: []
status: done
risk: low
---

# Supervised unattended runs

## Description

**Reopened 2026-08-09 for S-3.9 + S-3.10.** FR-61's stage-boundary push was verified WORKING in a live run; what failed was its *reporting* — a false `push-failed` on the success path, and a detector comparing branch names instead of tips. The guarantee holds; the claim about it did not.

**Goal:** the operator can launch a gated run and walk away. The supervisor — a separate process the session cannot disable — catches idle strands well before any token cap, enforces budgets over externally-observed quantities, surfaces escalations, and writes a durable journal that survives teardown.

## Outcome

Reopened 2026-08-09 for S-3.9 + S-3.10.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 3` (ledger key `epic-3`: done).
- Retrospective: epic-supervised-unattended-runs-retrospective.md
