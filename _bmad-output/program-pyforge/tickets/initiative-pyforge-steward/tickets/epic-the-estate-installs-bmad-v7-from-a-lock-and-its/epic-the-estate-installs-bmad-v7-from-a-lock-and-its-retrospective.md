---
epic: epic-the-estate-installs-bmad-v7-from-a-lock-and-its
date: '2026-12-24'
verdict: rejected
criteria: declared
headless: true
---

# Retrospective: steward Epic 164, the estate installs BMAD v7 from a lock

## Epic summary

- Tickets: 20 Stories, all `done` (`tickets.py status` on the epic folder: total 20, done 20). No `built` row and no pending ticket. The epic file still reads `status: in-progress`.
- Criteria: declared, the epic file's `## Requirements` (from line 41) and `## Done when` (lines 81 to 83).
- Sources checked: the epic file; `tickets.toml`; the Stories' plans and result files (their Result and review notes); the initiative memlog; `deferred-work-ledger.md`; `docs/foundry/capability-id-map.yaml`; the review reports of 164.18, 164.19 (both rounds) and 164.20. The epic has no `.memlog.md`; Story 166.1 wrote its decisions for this epic on the initiative memlog.
- Reviews sent work back: among others 164.1 once, 164.3 once, 164.4 once, 164.6 once, 164.10 once (text only) and 164.8 eight times.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a requirement copy equals its owner's line.** Five copies in this epic differ from steward's initiative ticket: STEWRD-CAP-15 (epic line 44, ticket line 150), CAP-193 (62, 328), CAP-196 (65, 331), STEWRD-REQ-66 (75, 113) and REQ-69 (78, 116). `tickets.py trace` on the initiative reports `covers_drift: []` and `clean: true`; its drift test compares `covers` lists, not line text (`_bmad/method/scripts/tickets.py:2345`). Proposed: a finding where an epic's requirement line differs from the ticket's.
2. **Closure check: read each `Done when` capability's marker.** Six of this epic's capabilities still read `ready` in `docs/foundry/capability-id-map.yaml` (under Verdict). Proposed: the closure step prints the marker of each capability an epic's `Done when` names and stops on any that is not `shipped`.
3. **Automated check: a deleted or renamed path still named elsewhere.** Lanes went red after `done` that a Story's Result had not named: 164.1 (`bmad_cursor_mdc_check`), 164.2 (atlas's live half and the marshal seed-oracle job in CI), 164.9 (mason's and marshal's live halves, `platform-ci-local-test`, three docs pages). Proposed: for each path a branch deletes or renames, list the tracked files outside dated records that still name it.
4. **Automated check: a finding assertion a traceback cannot pass.** 164.1's `_assert_names` took exit 1 and a substring anywhere, so a crash that printed the path passed; the review sent the Story back. The fix asserts no `Traceback` and a subject on a finding line (`tests/scripts/test_skill_lock_check.py:255`). Proposed: the testing kit holds that helper for every check script's tests. No team-memory feedback record mentions a traceback.
5. **Reviewer guidance: the review budget and verdict rule are standing text.** 164.8 took nine builds before the operator narrowed its last review (ruling (bw)) and set one review and one re-review for the move's later Stories (ruling (bx)). `docs/reference/agent-brief-template.md` has no clause on either. Proposed: the template carries both.
6. **Automated check: a `done` Story has its review on record.** 164.17's plan says the repository holds no review record beyond the lead's line; 164.18 was reviewed on 2026-12-24, after its merge. Proposed: `story-status-check` reports a `done` record with no review section.
7. **Tool economy: a deferral's `location:` rots.** 164.15 found the five rows of 164.14 pointing at blank lines and other text, and was itself sent back for stating the new numbers wrongly. Proposed: a row's location carries a quoted anchor beside the line number, and the sweep checks the anchor.

No line of `AGENTS.md` was judged stale here, and none is proposed for it.

## Optional code follow-ups

- `marshal adapters` still writes under the station's folder in the earlier store (`cli/adapters.py:2310`, `:2590`); DW-steward-165-9-7 is open for it.
- Two findings of 164.20's review stay with no ledger row: a plan and a result file for one ticket that disagree, and a minted key equal to another entry's `ledger_key`.
- 164.19's result file says this branch's copy of the Story and its entry "still says two"; both now say one item.

## Verdict

`rejected`. The first half of `## Done when` holds: every Story is `done`. The second half, that the listed requirements hold, is not borne out, and I found no human decision that accepts the gap for this epic.

A closure check will have to weigh:

- **Two capabilities the estate records as not met.** STEWRD-CAP-195 reads "not met: no live file cites a capability in a form of before the move" (`capability-id-map.yaml:1971`, DW-steward-165-13-4, `low`, open). STEWRD-CAP-197 reads as not met on its clause that marshal's adapters matrix and models write no path of the earlier store (`:1989`, DW-steward-165-9-7, `medium`, open).
- **Two waiting on an operator's act.** STEWRD-CAP-191 and CAP-193 read "operator act open, DW-steward-164-7-2" (`:1935`, `:1953`): no session has shown Skill Forge compiling, exporting or updating a skill into the one tree.
- **Two with unfinished Stories in other epics.** STEWRD-CAP-165 (`:1701`): entries 3, 4 and 5 of the session-hook epic are `blocked`. CAP-175 (`:1746`): entries 9 (`backlog`) and 51 (`blocked`) of the preflight epic.
- **Stale requirement text.** The copies of CAP-15, CAP-193 and STEWRD-REQ-66 still say Skill Forge stays outside the lock or equals the conda package. Story 173.1 made it the module-set row `skf` (`docs/governance/bmad-module-set.toml:186`), so `Done when` asks for a state the tree has left. A line change goes through `bmad-agent-po`.
- **`Done when` is narrower than `Requirements`.** It leaves out STEWRD-CAP-200, DOCTOR-CAP-18, DOCTOR-CAP-88 and MARSHL-CAP-310; all four read `shipped`.
- **Open rows.** 48 rows of steward's ledger that name this epic's Stories are open: 41 `low` and 7 `medium` (DW-steward-164-9, -9-2, -3-2, -4-5, -4-9, -7-2, -10-16). -9 (no harness run on the moved tree) and -7-2 need the operator. -4-9's list is partly out of date: `scripts/deck_currency.py:164` now reads a prefixed id, while `ad_citation_check.py:209` and `one_chain.py:395` still match a bare one.

## Assumptions

- The scope is the epic alone.
- The operator's ruling of 2026-12-24 that epics whose Stories all read `done` close was read as settling the order of closing, not as accepting any clause above. If the operator accepts them as open, the verdict becomes `accepted-with-open-items`.
- No gate, suite or installer was run. `tickets.py status` and `trace` were run, both read only. The capabilities' success clauses were not re-proved one by one; the markers and the ledger rows are taken as the estate's record.

## Since this retrospective (2026-12-25)

The text above stands as written on 2026-12-24. The epic closed on 2026-12-25; the closing line is in the initiative's `.memlog.md`. These statements no longer match the tree.

- Epic summary: the epic holds 21 tickets, 20 Stories and one bug (164.21, a capability cited by a station's bare name), all `done`.
- Environment improvements, item 1: none of the epic's 37 requirement copies differs from its owner's line.
- STEWRD-CAP-16 is retired by the operator's word.
- STEWRD-CAP-165: the live rulesets equal the declared ones (`protected-refs-ruleset-check`, exit 0 on 2026-12-25). Three harness hooks stay open.
- STEWRD-CAP-191 and STEWRD-CAP-193: `skf-update-skill` and `skf-export-skill` ran on steward's own skill on 2026-12-16, as the plan of Story 165.10 records. What is unshown is the compile of a new skill.
- STEWRD-CAP-195: DW-steward-165-13-4 is resolved; the marker names DW-steward-164-21-2 and DW-steward-164-21-3.
- STEWRD-CAP-197: DW-steward-165-9-7 is resolved since marshal bug 139.31. One write of a path of the earlier store stays for marshal Story 139.24 (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:1923`).
- STEWRD-CAP-199: the tag `pre-bmad-v7` is no longer on GitHub (DW-steward-164-21-6).
- Stale requirement text: the copies of STEWRD-CAP-15, STEWRD-CAP-193 and STEWRD-REQ-66 now say Skill Forge comes from its module-set row.
- Open rows: 57 rows that name this epic's Stories are open, 49 `low` and 8 `medium`. The new medium row is DW-steward-164-21-2.
- Verdict: under the Assumptions above it reads `accepted-with-open-items`, for the terms in the entry of 2026-12-25 in `docs/dreams/pyforge-steward.md` and for no other.
