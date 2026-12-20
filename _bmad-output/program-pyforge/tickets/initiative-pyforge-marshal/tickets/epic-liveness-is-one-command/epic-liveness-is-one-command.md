---
type: epic
title: "Liveness is one command"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-64, MARSHL-REQ-195, MARSHL-CAP-65, MARSHL-CAP-66]
sources: []
companions: []
after: []
status: done
risk: low
---

# Liveness is one command

## Description

**Goal:** FR-195: decomposes `spec-bmad-loop-liveness-footgun`'s CAP-1..3 (Spec landed
2026-08-21 from `docs/dreams/bmad-loop-liveness-footgun.md`; `convergence.md` is part of the
contract — it catalogs what adjacent shipped machinery already covers, so nothing here
re-mints Story 5.8's fallback, `loop_stall_check`, or supervised-run detection). The
`engine.pid` two-token format silently breaks the habitual `ps -p $(cat engine.pid)` check;
the correct answer already ships as `bmad-loop status <run_id> --json` and nothing in this
repo points at it — spec-3-7's deferred double-drive fix names the missing Marshal-side
primitive as its verbatim blocker. **HARD boundaries carried from the Spec:** no in-place
`bmad_loop` edits, no private-API imports, on-demand only (never a per-home probe in
`marshal status`'s fleet sweep — NFR-14 stands), and `unknown` stays `unknown`.

## Outcome

Goal: FR-195: decomposes `spec-bmad-loop-liveness-footgun`'s CAP-1..3 (Spec landed 2026-08-21 from `docs/dreams/bmad-loop-liveness-footgun.md`; `convergence.md` is part of the contract — it catalogs what adjacent shipped machinery already covers, so nothing here re-mints Story 5.8's fallback, `loop_stall_check`, or supervised-run detection).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 24` (ledger key `epic-24`: done).
