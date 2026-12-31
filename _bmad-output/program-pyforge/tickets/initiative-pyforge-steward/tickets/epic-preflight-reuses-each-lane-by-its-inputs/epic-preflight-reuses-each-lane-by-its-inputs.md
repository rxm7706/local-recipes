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

Holds deferred Story 241.5, moved out of Epic 241 on 2026-12-31. The Story is the first step of Wave 4, after a preflight profile replays it on real run pairs, including reuse of green lanes from red runs. It is not built and not amended before that profile and the keep-or-drop ruling.

## Outcome

Wave 4 starts with that ruling. If the Story is kept, lane reuse lands. If it is dropped, this epic is dropped with it.

## Done when

- The operator rules on Story 248.1 after the preflight profile replay.
- If the Story is kept, its requirements hold. If it is dropped, this epic is dropped with it.

## Boundaries

- Non-goal: Building or amending Story 248.1 before that ruling.
- Non-goal: Closing Epic 241, which now ends at Story 241.4.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-218
- dream — docs/dreams/pyforge-steward.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/capabilities-pyforge-steward/capabilities-pyforge-steward.md, STEWRD-CAP-218

## Notes

- Decision: 2026-12-31 — operator ruling: defer Story 241.5. Do not build or amend it now. Move it out of Epic 241. It comes back for a decision once the preflight profile has replayed it on real run pairs, including reuse of green lanes from red runs.
- Decision: 2026-12-31 — Story 248.1 drops its after wait on 241.4. Story 241.4 is already on main, and Epic 248 does not declare a wait on Epic 241.
- Decision: 2026-12-31 — operator ruling: Story 248.1 is the first step of Wave 4, after the preflight profile. The board that relies on waves names that Story.
- Decision: 2026-12-31 — Epic 248 tickets.toml description, Done when, and Boundaries name Story 248.1 as the first step of Wave 4 after the preflight profile.
