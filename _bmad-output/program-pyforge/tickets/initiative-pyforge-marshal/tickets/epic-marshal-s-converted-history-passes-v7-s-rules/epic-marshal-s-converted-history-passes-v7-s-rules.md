---
type: epic
title: "Marshal's converted history passes v7's rules (spec-pyforge-steward:CAP-200)"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)

## Description

Minted 2026-12-07 from the station Dream's entry of that date. The operator ruled that converted plans and
requirement lines are judged by v7's rules like everything else
(operator ruling 2026-12-07 (am): 'Judge everything by v7 rules'), that findings on converted history clear by
rewriting (operator ruling 2026-12-07 (an): 'Rewrite until clean'), and that the rewrite follows the merge
(operator ruling 2026-12-07 (au): 'After the merge; gates flip when clean (Recommended)'). By operator ruling
2026-12-07 (bf): 'Confirm all seven (Recommended)' the history rewrite
runs station by station through the v7 dispatch, as its own Epics on main. This is marshal's Epic of that rewrite.
Each station has one, and each cites the one capability that states the rule, `spec-pyforge-steward:STEWRD-CAP-200`, which
steward's part of this change mints (a capability of another station cited in an Epic title, as Epic 124 cites
`spec-pyforge-steward:STEWRD-CAP-185`). Marshal mints no capability for it.

What marshal's initiative holds when it converts, counted on `main` at `0c3827120e`: three Specs with 312, 17 and 8
capabilities (`spec-pyforge-marshal`, `spec-pyforge-core`, `spec-pyforge-testing-charter`), 265 functional
requirements in the PRD, 137 Epics with 611 Stories in `epics.md`, and 594 tracked story specs. The rehearsal ran
the two checks on warden's converted initiative alone and found 208 lint findings and 55 plans with no
`baseline_revision`. No count exists for marshal's initiative: its conversion and its fold are not rehearsed.

**HARD boundaries:**
- Both Stories run on `main`, after the execution pull request has merged, through the v7 dispatch, the measured
  path. Neither is built on the execution branch, and neither blocks its merge.
- Both are minted `blocked` with no plan and no story file. The operator releases each one. Neither key is flipped
  here.
- Each Story takes its counts again when it is built. The figures above are of 2026-12-07 and of the v6 store.
- When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move. A batch keeps the
  Story's outcome and its checks. No batch is planned here.
- A requirement line changes only through `bmad-agent-po` (ruling (n) of 2026-12-06). Every finding clears by a
  rewrite; none is baselined and none is exempted. This plan's reading, which the ruling's label does not state: a
  rewrite changes a line's wording and keeps what it requires, and where the build cannot do both it stops and asks
  the operator how the line should read. A stop is a question, never a baseline, and the Story is not done while one
  is open.
- No dated Dream entry and no archive copy is edited. A dated record keeps the ids and the words it was written
  with.
- `ticket-trace` and `spec-lint` stay advisory through this Epic, with their findings counted. Each starts failing
  a pull request in doctor's Epic 84, in the Story that brings its count to zero; those two Stories wait on every
  station's rewrite Stories, these two among them.
- The prefix each of marshal's three Specs takes is read from the table `steward:S-164.4` writes. This Epic copies
  no prefix and mints no id.
- The Epic's number was the next free one on marshal's `epics.md` at `0c3827120e` (Epic 139 was the highest). It is
  checked again against `main` before this change merges.

## Outcome

Minted 2026-12-07 from the station Dream's entry of that date.

## Requirements

- STEWRD-CAP-200: this Epic shall rewrite marshal's converted history until it passes v7's rules

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 140` (ledger key `epic-140`: backlog).
- Validation 2026-12-19 (chain-currency cascade, arch → epics, marshal Story 140.1): the tree was checked against the PRD and the architecture re-stamped the same day; neither moves a requirement, an epic's `covers` or an order, and `tickets.py trace` declares the same 602 ids as before.
