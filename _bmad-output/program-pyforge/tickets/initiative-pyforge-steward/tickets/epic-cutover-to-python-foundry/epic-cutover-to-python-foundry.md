---
type: epic
title: "Cutover to python-foundry (spec-python-foundry-cutover fnd:CAP-1 fnd:CAP-2 fnd:CAP-3 fnd:CAP-4 fnd:CAP-5 fnd:CAP-6 fnd:CAP-7 fnd:CAP-8 fnd:CAP-9 fnd:CAP-10)"
parent: initiative-pyforge-steward
covers: [CUTOVR-CAP-1, CUTOVR-CAP-2, CUTOVR-CAP-3, CUTOVR-CAP-10, CUTOVR-CAP-9, CUTOVR-CAP-4, CUTOVR-CAP-5, CUTOVR-CAP-8, CUTOVR-CAP-6, CUTOVR-CAP-7]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Cutover to python-foundry (spec-python-foundry-cutover fnd:CUTOVR-CAP-1 fnd:CUTOVR-CAP-2 fnd:CUTOVR-CAP-3 fnd:CUTOVR-CAP-4 fnd:CUTOVR-CAP-5 fnd:CUTOVR-CAP-6 fnd:CUTOVR-CAP-7 fnd:CUTOVR-CAP-8 fnd:CUTOVR-CAP-9 fnd:CUTOVR-CAP-10)

## Description

Capabilities reach `rxm7706/python-foundry` (B) one at a time, each by the mode its capability-ledger row names — `rebuild`, `retire`, `A-only` or `B-only` (`fnd:CUTOVR-CAP-2`); nothing is moved and nothing is folded. The recipe plant becomes the `factory/` island. `rxm7706/local-recipes` (A) is never archived: two git roots stay live after the flip (`fnd:CUTOVR-CAP-7` retired 2026-09-25). Dream § *Cutover to `python-foundry`* (2026-09-04); spine `architecture-python-foundry-cutover-2026-09-04` (`fnd:AD-1..19`). **The cutover is a flag, not a date (`fnd:AD-17`): `pyforge.cutover_root` is the writer lock and the root of record (`fnd:CUTOVR-CAP-8`). A writes every Dream, Frame, Spec and the capability ledger until the operator flips the flag by hand, with no loop running, once the Launch slice is proven; nothing flips it automatically. Its three consumers read it through one seam, `pyforge.core.cutover_root.root_of_record()` (marshal Story 117.2): the guard that refuses a chain write off the writer (Story 121.4 in session, doctor Story 56.5 on the branch), marshal's default forge remote (marshal Story 115.4) and, with Story 44.8, Mason's ship and submit root. Routing per capability stays in the ledger row, never in the flag.** **Retired, never dispatched:** Stories 44.4, 44.5 and 44.6 (2026-11-10, operator ruling 2: the file-move path retires with `steward cutover apply`), 44.10 (2026-09-25, no archive of A) and 44.1 (2026-11-10: the move-list manifest and mode `move` retire; its ledger half is Stories 121.1 to 121.7). This paragraph was rewritten 2026-11-10 by Story 120.3 from `docs/dreams/pyforge-unifying-strategy.md` § Realization log (the 2026-11-10 entry, its two addenda and the mint entry); the 2026-09-04 text it replaces described a move of the estate in six phases behind a derived move-list manifest.
Minted by `sprint-change-proposal-2026-09-04-foundry-cutover.md`. **Iteration 3 (`fnd:AD-20..22`): the cutover is regenerative — Dreams and memlogs seed foundry, and every capability reaches foundry by its capability-ledger mode, with A as the oracle.** **Iteration 4 (`fnd:AD-23`, `fnd:CUTOVR-CAP-10`): the last two open questions are closed — foundry is private permanently (`fnd:AD-14`), CI evidence is a real run with the remote host as self-hosted fallback, and 44.15 meters Actions minutes.** **Solutioning iteration 4 — every story below is ledger `blocked` until the operator flips it (`fnd:AD-9`); no story spec is drafted before that flip.** Additive over shipped epics; none reopened. Phase n ↔ Story 44.(n+3); 44.11–44.15 are enablers. **Order amended 2026-09-09
(`sprint-change-proposal-2026-09-09-currency-review.md`):** Epic 47's P1–P18 readiness lines
precede the operator's 44.3 flip (47's HARD boundary); Story 48.1 precedes any ledger write on
this project; Story 48.8 precedes the regeneration drill.

## Outcome

Capabilities reach `rxm7706/python-foundry` (B) one at a time, each by the mode its capability-ledger row names — `rebuild`, `retire`, `A-only` or `B-only` (`fnd:CUTOVR-CAP-2`); nothing is moved and nothing is folded.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 44` (ledger key `epic-44`: in-progress).
