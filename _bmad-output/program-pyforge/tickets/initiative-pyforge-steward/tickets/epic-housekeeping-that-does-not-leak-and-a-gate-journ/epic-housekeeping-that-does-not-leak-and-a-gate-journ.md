---
type: epic
title: "Housekeeping that does not leak, and a gate journal that names what was pushed (spec-pyforge-steward CAP-155..156)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-155, STEWRD-CAP-156]
sources: []
companions: []
after: []
status: done
risk: low
---

# Housekeeping that does not leak, and a gate journal that names what was pushed (spec-pyforge-steward STEWRD-CAP-155..156)

## Description

Minted 2026-09-27 from the Dream entry "housekeeping that leaks, and a gate that re-checks what `main` already
checked": landing marshal 56.1 and resyncing the loop homes found `.steward/workspace-archive/` at 75 GB (every archive
carries `.pixi/envs`), a fleet `workspace clean` that stops at — and silently drops — the first record whose branch is
gone, a `pre-push` gate that ran the ~10-minute preflight eight times for pushes carrying nothing `main` lacked, and a
skip journal that names the checked-out branch instead of what was pushed. **HARD boundaries:** archive-not-delete
stands (work still archives; only reinstallable env dirs are left out); a record the sweep cannot decide is kept,
never dropped; the pre-push hook gains NO skip of its own (review 1: under pre-commit it sees only the first ref
of a multi-ref push) -- a loop-home refresh's proven nothing-new push is `marshal refresh`'s own opt-out, marshal Story
57.1 (pyforge-marshal:MARSHL-CAP-267).

## Outcome

Minted 2026-09-27 from the Dream entry "housekeeping that leaks, and a gate that re-checks what `main` already checked": landing marshal 56.1 and resyncing the loop homes found `.steward/workspace-archive/` at 75 GB (every archive carries `.pixi/envs`), a fleet `workspace clean` that stops at — and silently drops — the first record whose branch is gone, a `pre-push` gate that ran the ~10-minute preflight eight times for pushes carrying nothing `main` lacked, and a skip journal that names the checked-out branch instead of what was pushed.

## Requirements

- STEWRD-CAP-155: `workspace clean` archives the work, never the environments, and one undecidable record never stops the sweep
- STEWRD-CAP-156: the pre-push gate's journal names what was pushed

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-155, STEWRD-CAP-156 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 68` (ledger key `epic-68`: done).
