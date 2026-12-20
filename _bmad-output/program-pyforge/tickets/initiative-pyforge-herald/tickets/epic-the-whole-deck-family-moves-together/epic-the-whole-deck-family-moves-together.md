---
type: epic
title: "The whole deck family moves together (spec-deck-family-lockstep)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-21, HERALD-CAP-32, HERALD-CAP-22]
sources: []
companions: []
after: []
status: done
risk: low
---

# The whole deck family moves together (spec-deck-family-lockstep)

## Description

**Spec binding.** `spec-deck-family-lockstep` CAP-1..6 (herald; Dream `docs/dreams/deck-family-lockstep.md`). HERALD-CAP-25 added 2026-09-16, found live dispatching Story 21.4 (Story 21.12).
Epic 20 made one surface of ten decks true; this epic finishes the rest. Measured on main at Epic 20's
closeout (2026-09-13): every deck README says its head and Infographic Deck are **"standalone ahead"**;
the heads are 14–48 KB against posters of 112–295 KB; every marp source and both PPTX per deck are
dated 2026-07/08; four chain decks never entered the wave (15–19 KB stubs, no `facts.yaml`, registry
sections `registry.read` cannot parse); `herald deck status` sees 10 of 15. **HARD boundaries (Spec
constraints):** derive, never re-author — the head's body *is* the standalone's body, so a transform
replaces the divergence rather than re-checking it; the marked-fact contract and the three hazards
`--refresh` cannot cover stay in force; never restrict size at authoring; one PR per deck with the
`maintenance` label; worktrees and physical paths, never `bmad-switch` in a parallel agent; checks stay
advisory; no new engine and no change to `deck_export.py`'s semantics. **Order:** 21.1–21.3 are tooling
every later story leans on; 21.4–21.5 sweep the ten; 21.6–21.9 are the four chain decks (independent,
four agents); 21.10–21.11 close the registry and the Design proof.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 21` (ledger key `epic-21`: done).
