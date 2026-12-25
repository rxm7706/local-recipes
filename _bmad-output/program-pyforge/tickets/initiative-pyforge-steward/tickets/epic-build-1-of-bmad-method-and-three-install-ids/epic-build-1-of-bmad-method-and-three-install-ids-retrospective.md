---
epic: epic-build-1-of-bmad-method-and-three-install-ids
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 172, build 1 of bmad-method and three install ids

## Epic summary

- Tickets: three Stories, 172.1 to 172.3, all `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket. The epic file reads `status: in-progress`.
- Criteria: declared, the epic file's `## Requirements` and `## Done when` (lines 33 to 37).
- Sources checked: the epic file and its `.memlog.md`; `tickets.toml`; the three result files; the Story files of 172.2 and, through `tickets.toml`, 172.1 and 172.3; `provision.py`, `upgrade.py`, the module set, `pixi.lock`, `upstream-todos.yaml`; steward's ledger; the epic's commits `819fb5ef` to `56d6eb9f`. No review report of these Stories was found; the reviews are read as the result files tell them.
- Reviews on record: five passes. 172.1 and 172.3 pass. Each FAIL is on 172.2, and each gives one or two statements as its ground.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: `done` is not marked over a standing FAIL.** The fifth pass failed 172.2 on one statement. The answer went into `56d6eb9f`, the commit that also marks the three Stories `done`, and its result file says no pass has read it. `AGENTS.md` says a failed review sends the story back. Proposed: `tickets.py mark ... done`, or `story-status-check`, refuses while the last recorded verdict is FAIL and no later pass is on record.
2. **Brief: an answer to a review removes or narrows the sentence, and adds no new general one.** Passes 3, 4 and 5 failed on a sentence that an answering commit had added. Each of the four later entries of the epic memlog corrects or narrows the one before it. Proposed for the fix brief: a new "every", "each" or "only" in a record names the test or search beside it that shows it.
3. **Planning check: a requirement that says "every" is minted with the list of calls.** STEWRD-REQ-81 first covered every run of the Skills CLI, and the apply's update form takes no ids. Both first reviewers found it; the requirement was then reworded and DW-steward-172-2-1 opened. Proposed: the mint of such a requirement records the search that lists the calls.
4. **Bloat: one proof record for a pull request.** Seven table rows are identical in all three result files (suites, detectors, the merge, the full gate), so one correction is made three times. Proposed: the shared runs are written once and each result cites that place.
5. **Tool economy: `docs-currency` names the whole re-dating chain at once.** The results record a red on seven pages and then, after they were re-dated, another on an eighth page that lists one of them.
6. **Code citations carry a quoted anchor.** DW-steward-172-2-1 cites `upgrade.py:1626`; the update step is at line 1324 in this tree.

No line of `AGENTS.md` was judged stale here, and none is proposed for it.

## Optional code follow-ups

- DW-steward-172-2-1 (low, open): the update form names no agent, and what the Skills CLI then targets has been read from its code and not run. Its `location` line needs the new line number.

## Verdict

`accepted-with-open-items`. The `## Done when` lines hold as far as this run could read them.

- All three Stories are `done`.
- `pixi.lock` names only build 1 records of `bmad-method` 7.3.0 (`hb68f8a3_1`, `h3ae0c29_1`), and the module set's `records` line names both.
- The add, remove and restore steps and module provisioning pass `install_ids` after `-a`; add and restore (`upgrade.py:1227`) and provisioning (`provision.py:893` to `:901`) refuse an unusable list. A search of steward's sources and `scripts/` showed no other Skills CLI call that names agents. The red and green runs are recorded in 172.2's result.
- The restore on a scratch clone and `upstream-todos-check` rest on the records; neither was run here.
- All four requirement copies equal the initiative ticket's lines. STEWRD-CAP-213 and STEWRD-CAP-167 read `shipped`. No open row of medium or higher severity names these Stories.

A closure check will have to weigh:

- **The unreviewed answer to the fifth review** (item 1). `56d6eb9f` changes planning records, the capability ledger and the roadmap, and no source file. The epic's `Done when` no longer holds the sentence that failed.
- **The age of the restore proof.** It was taken at `819fb5ef` and `35fd7537`. Later Story 173 commits changed `upgrade.py`, so it was not observed on this tree.
- **What Story 172.3 covers.** It covers STEWRD-CAP-167, whose line is about `pin-policy.yaml`. The capability file of steward names the upstream to-do list nowhere.

Left to the operator: the upstream item for bmad-loop reads `proposed`, and filing it is the operator's act.

## Assumptions

- The scope is the epic alone.
- The standing FAIL is weighed as an open item, not as an unmet criterion, because no `Done when` line names a review.
- No gate, suite or installer was run; the tree, the lock and the records were read.
