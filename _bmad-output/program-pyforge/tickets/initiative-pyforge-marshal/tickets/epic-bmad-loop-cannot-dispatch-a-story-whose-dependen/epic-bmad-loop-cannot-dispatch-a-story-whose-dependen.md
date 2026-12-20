---
type: epic
title: "bmad-loop cannot dispatch a story whose dependency is still ahead of it (spec-bmad-loop-forward-dependency-blindness CAP-1..4)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-53, MARSHL-CAP-54, MARSHL-CAP-55, MARSHL-CAP-56]
sources: []
companions: []
after: []
status: done
risk: low
---

# bmad-loop cannot dispatch a story whose dependency is still ahead of it (spec-bmad-loop-forward-dependency-blindness CAP-1..4)

## Description

**Retroactive.** All four CAPs shipped via PR #238 (`a825ac0749`, 2026-08-03) with
refinements on 2026-08-08, and each carries a dated `verified:` line from the 2026-09-11
CAP-effect sweep at HEAD `a0aba94b0a` — but no story was ever written. This epic documents
what already exists; no new implementation. The Spec's `surface:` is deliberately `[]`:
the detector moved into `pyforge-doctor` (`sources/deps.py`) on 2026-08-09 under Story 6.9
and is governed by `spec-pyforge-doctor`'s own glob. **Note for future readers:** that
frontmatter note points at "this spec's memlog for the hand-off" and **no memlog exists** —
the spec directory holds only `SPEC.md`.

## Outcome

Retroactive.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 38` (ledger key `epic-38`: done).
