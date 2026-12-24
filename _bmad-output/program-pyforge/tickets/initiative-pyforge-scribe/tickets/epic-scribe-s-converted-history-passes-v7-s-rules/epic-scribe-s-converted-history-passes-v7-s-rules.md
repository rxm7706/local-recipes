---
type: epic
title: "Scribe's converted history passes v7's rules (spec-pyforge-steward:CAP-200)"
parent: initiative-pyforge-scribe
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Scribe's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)

## Description

Minted 2026-12-07 from the station Dream's entry of that date, "scribe's part of the operator's answers on the move to BMAD v7", on the operator's rulings of that day (am), "Judge everything by v7 rules", (an), "Rewrite until clean", and (au), "After the merge; gates flip when clean (Recommended)" (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"). By (bf), "Confirm all seven (Recommended)", the route is ruled as written: the rewrite runs station by station through the v7 dispatch, as its own Epics on `main`. The capability is steward's, `spec-pyforge-steward:STEWRD-CAP-200` (converted history is rewritten until it passes v7's rules), minted in the same change. No capability of `spec-pyforge-scribe` is minted or amended for this Epic, and it registers no FR.

What the Epic holds. After the conversion (steward Story 164.3) and the fold with its repair (steward Story 164.4), scribe's initiative carries the requirement lines its 38 capabilities became, and the tickets and plans its Epics and Stories became (44 Epics and 101 Stories in this file on 2026-12-07, before this Epic; 90 story spec files). By (am) each is judged by v7's rules like new work, and by (an) a finding clears by a rewrite and not by a baseline. The rehearsal of 2026-12-07 measured warden alone (208 spec-lint findings and 55 plans without `baseline_revision`), so scribe's counts are not known, and each Story takes them when it is built.

Both Stories are minted `blocked`, and neither has a story spec. They are held until the execution pull request has merged and the operator releases them. They are built on `main`, through the v7 dispatch, and not on the execution branch. The operator releases each Story, and an agent never flips the key.

**HARD boundaries:**
- A requirement line changes only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (ruling (n)). No line is edited by hand.
- A rewrite changes wording to pass a rule and keeps what the line requires. A capability's number stays verbatim under its prefix (`SCRIBE` in the table of steward Story 164.4, this plan's proposal until the operator reviews it). A clause tagged `(unbuilt; Story 44.n)` keeps its tag unless that Story has landed. A line whose meaning would have to change stops the Story and is asked.
- No dated entry of the Dream, no archive copy (`archive-v6/`, `archive/`) and no dated record is edited.
- `ticket-trace` and `spec-lint` merge advisory, with their findings counted (doctor Story 83.11). Each starts failing a pull request in the Story of doctor's Epic 84 that finds its count at zero, and never in a Story here.
- When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move. A batch is a Story minted then, not now.
- Only the operator flips a `blocked` key.

## Outcome

Minted 2026-12-07 from the station Dream's entry of that date, "scribe's part of the operator's answers on the move to BMAD v7", on the operator's rulings of that day (am), "Judge everything by v7 rules", (an), "Rewrite until clean", and (au), "After the merge; gates flip when clean (Recommended)" (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open").

## Requirements

- STEWRD-CAP-200: this Epic shall rewrite scribe's converted history until it passes v7's rules

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 45` (ledger key `epic-45`: backlog).
- Validation 2026-12-18 (chain-currency cascade, arch → epics, scribe Story 45.1): the tree was checked against the PRD and the architecture re-stamped the same day; neither moves a requirement, an epic's `covers` or an order, and `tickets.py trace` declares the same 64 ids as before.
- Decision: 2026-12-18 (scribe Story 45.2, spec-pyforge-steward:STEWRD-CAP-200; the board rules of `bmad-agent-po` for `undeclared_after`): the breakdown in the initiative's `tickets/tickets.toml` declares in each epic's `after` the epics its entries wait on (14 epics, 18 edges, each `needs` naming the awaited and the waiting Stories). No id, requirement line or entry moves.
- Validation 2026-12-19 (chain-currency cascade, arch → epics, scribe Story 45.1 review revision): the tree was checked against the PRD and the architecture re-stamped the same day; neither moves a requirement, an epic's `covers` or an order, and `tickets.py trace` declares the same 64 ids as before.
