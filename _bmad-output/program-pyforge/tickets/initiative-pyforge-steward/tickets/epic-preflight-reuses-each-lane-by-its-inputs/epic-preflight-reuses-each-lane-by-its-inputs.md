---
type: epic
title: "Preflight reuses each lane by its inputs (STEWRD-CAP-218)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-218]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: high
refined: false
updated: 2026-12-31
---

# Preflight reuses each lane by its inputs (STEWRD-CAP-218)

## Description

Holds deferred Story 241.5, moved out of Epic 241 on 2026-12-31. The Story is not built and not amended until a preflight profile replays it on real run pairs, including reuse of green lanes from red runs.

## Outcome

A later ruling decides whether lane reuse lands, after that profile.

## Done when

- The operator rules on Story 241.5 after the preflight profile replay.
- If the Story is kept, its requirements hold. If it is dropped, this epic is dropped with it.

## Boundaries

- Non-goal: Building or amending Story 241.5 before that ruling.
- Non-goal: Closing Epic 241, which now ends at Story 241.4.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218

## Notes

- Decision: 2026-12-31 — operator ruling: defer Story 241.5. Do not build or amend it now. Move it out of Epic 241. It comes back for a decision once the preflight profile has replayed it on real run pairs, including reuse of green lanes from red runs.
- Decision: 2026-12-31 — Story 248.1 drops its after wait on 241.4. Story 241.4 is already on main, and Epic 248 does not declare a wait on Epic 241.
