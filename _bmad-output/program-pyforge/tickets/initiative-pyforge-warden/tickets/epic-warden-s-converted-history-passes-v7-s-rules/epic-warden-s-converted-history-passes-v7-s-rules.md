---
type: epic
title: "Warden's converted history passes v7's rules (spec-pyforge-steward:CAP-200)"
parent: initiative-pyforge-warden
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Warden's converted history passes v7's rules (spec-pyforge-steward:STEWRD-CAP-200)

## Description

Minted 2026-12-07 from the station Dream's entry of the same date, "warden's converted history passes v7's rules", on the operator's rulings of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"): (am) 'Judge everything by v7 rules', (an) 'Rewrite until clean', (au) 'After the merge; gates flip when clean (Recommended)' and (bf) 'Confirm all seven (Recommended)', which confirms as written "The history rewrite runs station by station through the v7 dispatch, as its own Epics on main." The Epic realizes `spec-pyforge-steward:STEWRD-CAP-200` (converted history is rewritten until it passes v7's rules), which steward's lane mints in the same change. Warden had no lane in the planning change of 2026-12-06: steward's Stories 165.6 and 165.11 carry its readers, and this Epic is the rewrite alone. This mint moves no capability of `spec-pyforge-warden` and writes no decision line on its memlog.

This plan reads the four rulings as follows; the reading is the plan's, not the operator's words. After the move warden's capability lines are the requirement lines of its initiative ticket and its story specs are plans (steward's Stories 164.3 and 164.4). No converted line or plan is exempt and none is baselined: each is rewritten until `spec_lint.py` and `tickets.py trace` report nothing on warden's initiative. The move merges with doctor's sources `spec-lint` and `ticket-trace` advisory and their findings counted (doctor's Story 83.11), and each source starts failing a pull request in a Story of doctor's Epic 84, which waits on this Epic's Stories and on every other station's. Ruling (n) of 2026-12-06 names a container ticket's requirement and invariant lines; this plan reads it as not binding a line of another document of the initiative, such as the PRD beside the ticket.

Where the rewrite starts for warden, read at `0c3827120e` on 2026-12-07 (each count is taken again when its Story is built):

- `spec-pyforge-warden` holds 29 capability lines, numbered 1 to 29. Each names a Spec after `←`: 19 name `spec-pyforge-warden` itself and 10 name one of three absorbed Specs, each with that Spec's own number.
- `epics.md` holds 37 Epics and 101 Stories before this Epic (38 and 103 with it), every Story `done`, and 101 story-spec files stand under `planning-artifacts/specs/`. Eight Epic headings name a capability of another Spec, and this Epic's is a ninth.
- Warden is the station the rehearsals converted (2026-12-06 and 2026-12-07, on disposable clones; the reports are on the operator's machine, not in this repository). The conversion made 37 epic files, 101 entries and 101 plans, every one `done`; 55 of the plans have no `baseline_revision`. After the fold and the repair the ticket declares 69 ids: the 29 capability ids and `R1` to `R40`, which the conversion derived from the PRD; by operator ruling 2026-12-10 (bl), 'Prefixed REQ ids (Recommended)', the repair of steward Story 164.4 rewrites those forty as prefixed `REQ` ids, `<PREFIX>-REQ-<n> (FR-<n>)`, before this Story runs (the form is the choice's text, the session's).
- The linter there: 208 findings in 10 files (115 `ears-missing-pattern`, 79 `ste-sentence-length`, 14 `ste-vague-qualifier`). 121 sit on the ticket's own file and touch every one of its 69 requirement lines: 58 on the 29 capability lines and 63 on the 40 derived from the PRD. 74 sit in the PRD beside the ticket and 13 in eight other documents, 6 of them in archive copies. The linter reads a requirement line as one clause: one `shall`, at most 25 words, no vague qualifier, no actorless passive. It skips a file whose status is `done` or `dropped`, a plan and a memlog, so it read none of the 37 epic files.
- The trace there: 52 of the 69 ids covered and 17 not (warden's capabilities 1, 3 to 7, 9 to 11, 13 to 15 and 18 to 22), no dangling cover, no covers drift, 30 of 37 epics clean, and 25 of 101 plans that did not name an id their entry covers (52 ids). The prefixed form gives the same result once every place that carries an id agrees.
- A bare number in an old plan is not always warden's own: 45 bare tokens are an absorbed Spec's old numbers, 36 of them in the six plans of Epic 12, and `trace` reports the same whether they are rewritten or left.

Every Story is minted `blocked` and no story spec is minted yet (the precedent is steward's Epic 159). The Stories are held until the execution pull request of the move has merged and the operator releases them; an agent never flips the key. Each then runs on `main` through the v7 dispatch (marshal's Story 139.2). A dependency on another station's Story is written `<station>:S-<epic>.<story>`.

**HARD boundaries:**
- The Epic runs on `main` after the execution pull request has merged. No Story of it runs on the execution branch, and none before the operator releases it.
- A requirement line of the initiative ticket changes only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (operator ruling 2026-12-06 (n): 'Through bmad-agent-po (Recommended)'). No Story hand-edits one.
- A rewritten line keeps its id, and no id is dropped or renumbered. By operator rulings 2026-12-07 (aj): 'v7.2 ids everywhere (Recommended)' and (be): 'Prefix every Spec', an id is carried verbatim and carries a prefix; `WARDEN` is this plan's proposal until the operator reviews the prefixes, and the table's one home is steward's Story 164.4.
- A finding clears by a rewrite. None is baselined, exempted or silenced, and no checker's rule, word limit or file list is changed here: the counts are those of doctor's two sources.
- A rewrite Story edits no dated Dream entry and no archive copy.
- The rewrite moves no product code, and no report schema, policy or exit code of warden's. Both halves of warden's suite pass after each Story.
- Each Story takes its counts again when it is built. When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move, each a ticket of this Epic.
- No flag (`type: chore`; the flag rule binds `type: feature` only). Nothing is written to B, and its pin does not move here.
- Epic 39's number is re-checked against origin/main's highest warden Epic before this block merges; renumber only the lines the branch added. Only the operator flips a `blocked` key.

## Outcome

Minted 2026-12-07 from the station Dream's entry of the same date, "warden's converted history passes v7's rules", on the operator's rulings of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"): (am) 'Judge everything by v7 rules', (an) 'Rewrite until clean', (au) 'After the merge; gates flip when clean (Recommended)' and (bf) 'Confirm all seven (Recommended)', which confirms as written "The history rewrite runs station by station through the v7 dispatch, as its own Epics on main." The Epic realizes `spec-pyforge-steward:STEWRD-CAP-200` (converted history is rewritten until it passes v7's rules), which steward's lane mints in the same change.

## Requirements

- STEWRD-CAP-200: this Epic shall rewrite warden's converted history until it passes v7's rules

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 39` (ledger key `epic-39`: backlog).
- Validation 2026-12-18 (chain-currency cascade, arch → epics, warden Story 39.1): the tree was checked against the PRD and the architecture re-stamped the same day; neither moves a requirement, an epic's `covers` or an order, and `tickets.py trace` declares the same 79 ids as before.
- Validation 2026-12-18, second pass (chain-currency cascade, arch → epics, warden Story 39.1, operator rulings (dl) and (dm)): after the PRD-derived and capability lines were rewritten and the capabilities companion added, no epic's `covers` or order moves, and `tickets.py trace` still declares the same 79 ids.
