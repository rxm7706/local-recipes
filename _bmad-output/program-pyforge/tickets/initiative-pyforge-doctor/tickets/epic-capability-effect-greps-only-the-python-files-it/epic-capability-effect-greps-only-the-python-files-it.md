---
type: epic
title: "Capability-effect greps only the Python files it counts (spec-pyforge-doctor CAP-17)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-17]
sources: []
companions: []
after: []
status: done
risk: low
---

# Capability-effect greps only the Python files it counts (spec-pyforge-doctor DOCTOR-CAP-17)

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, "capability-effect greps only the Python files it counts", on the operator's ruling of that day ("Do this task here", on the proposed task "Stop capability-effect's git greps exhausting memory") and the ruling of 2026-09-29 (a tooling fix no Story carries mints its own Story). A full `pr-preflight` took the host to a global out-of-memory kill: six `git grep` processes of about 9.3 GB each read a gitignored 10 GB `.claude/data/conda-forge-expert/vdb/data.vdb6`, though the detector counts hits in `.py` files only.

**HARD boundaries:**
- Every finding stays as it is; the ignored-file reach for Python files, the pruned directories, the side-by-side greps (Story 68.1) and the corpus fallback do not move.
- No flag (`spec-feature-flag-governance` Q1, a fix); no capability text moves; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, "capability-effect greps only the Python files it counts", on the operator's ruling of that day ("Do this task here", on the proposed task "Stop capability-effect's git greps exhausting memory") and the ruling of 2026-09-29 (a tooling fix no Story carries mints its own Story).

## Requirements

- DOCTOR-CAP-17: the caller-outside-its-own-tests check

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-17 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 80` (ledger key `epic-80`: done).
- Decision: 2026-12-19 (doctor Story 84.2, `tickets.py status` `undeclared_after`): Story 80.1 waits on Story 21.9, so this Epic waits on Epic 21 in the initiative's `tickets.toml`, with `needs` naming the Stories; Story 80.1 waits on Story 68.1, so this Epic waits on Epic 68 in the initiative's `tickets.toml`, with `needs` naming the Stories. No id changes.
