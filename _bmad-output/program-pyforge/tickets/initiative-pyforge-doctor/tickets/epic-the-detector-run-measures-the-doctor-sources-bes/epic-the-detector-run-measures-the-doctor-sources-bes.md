---
type: epic
title: "The detector run measures the doctor sources beside the script detectors (spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The detector run measures the doctor sources beside the script detectors (spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records). `scripts/detectors.py` runs the script detectors in a pool and then the ported doctor sources one after another, so the run takes its longest script detector plus every source in a row.
**HARD boundaries:**
- The rows, their order, their statuses and the exit code do not move; `--jobs 1` runs one thing at a time, as before.
- No flag, and no capability text of `spec-pyforge-doctor` moves.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of that day ("Approve plan", on the ranked preflight and CI report steward's Dream entry records).

## Requirements

- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 66` (ledger key `epic-66`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 66.1 waits on Story 55.3, so this Epic waits on Epic 55 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
