---
type: epic
title: "The board derives truth"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-82, MARSHL-REQ-162, MARSHL-REQ-163, MARSHL-REQ-164, MARSHL-REQ-165]
sources: []
companions: []
after: []
status: done
risk: low
---

# The board derives truth

## Description

**Goal:** FR-140..FR-143: the dashboard's path plumbing stops being hand-glued.
Convergence (corrected post-blind-review): **FR-128 is ALREADY COVERED** — `_stage_globs`
has read the canonical `src/shared/packages/<slug>/tests/` tree since `2957718d4c`
(2026-08-02, `generate.py:1724-1731`, citing the testing-charter's own MARSHL-CAP-1), and this
branch's `data.js` shows atlas/warden TEA populated with `gaps: []`; no story minted. The
FR-140..143 set is genuinely undelivered — `index.html` still carries a retired-slug
special case.

## Outcome

Goal: FR-140..FR-143: the dashboard's path plumbing stops being hand-glued.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 16` (ledger key `epic-16`: done).
