---
epic: epic-marshal-reads-the-file-a-v7-3-0-build-writes
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: marshal Epic 142, marshal reads the file a v7.3.0 build writes

## Epic summary

- Tickets: Stories 142.1 to 142.6 read `done` (`tickets.py status`: total 6, done 6). No `built` row and no pending ticket.
- Sources checked: the epic file and `tickets/tickets.toml`; the result files (142.6 whole, the others' review, follow-up and not-run sections); the Dream's four entries from `docs/dreams/pyforge-marshal.md:16185`; marshal's `.memlog.md` lines on Epic 142; its ledger rows `DW-marshal-142-*`; the reports of 19 review passes; the briefs of Story 142.6; the callers of the land gate. The drift stage was skipped: `pyforge.marshal.egm_retro_drift` defaults to off.
- Reviews: seven of the 19 passes failed on code, seven on wording and five passed (142.1 two passes, 142.2 four, 142.3 four, 142.4 two, 142.5 four, 142.6 three).
- The epic was minted with three Stories (`.memlog.md:4711`). Story 142.4 came from the build of 142.1 (`:4714`), 142.5 from its second review (`:4719`), 142.6 from a review of the closeout (`:4725`, `:4726`).

## Story 142.6: one design and three amendments

| Design | What showed it short | What would have shown it before the build |
| --- | --- | --- |
| A plan with `## Auto Run Result` keeps its reading (Dream `:16242-16249`; the build brief, design item 2) | The first review: a clause of MARSHL-CAP-314 stays unmet for a blocked stop in such a file. The builder had opened `DW-marshal-142-6-1` for that case | Each clause of the capability's success text read against each state of the file the design leaves alone |
| `blocked_reason` is taken first, since no session starts on a `blocked` file (Dream `:16253`, `c979b326`) | The builder tested that premise and found it false: the launch and the supervisor could read different files (`:16255`) | A design states each premise with the test that holds it |
| The launch reads the file the worktree's tree joins (`14b92aaa`); its build also searched two files for the blocked one | The second review: two two-file states missed, an unreadable tree raising out of the launch, two guards no test held | A table of the ticket tree's states before the build; the final result file holds a ten-row table of trees the reader refuses |
| The search is taken out; an unreadable tree refuses the launch (`:16257`, `2c866490`) | The third review found the product code sound | |

Product source did not shrink across the three builds. Lines added in the packages' `src/` against `96175d05`: 50 at `5909bbb4`, 97 at `7547724f`, 102 at `d9f71927`. Between the last two, `core/dispatch.py` alone ends smaller (10 lines added, 12 removed).

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Before an epic that reads another tool's file is minted, list every reader against every file the writer writes.** The mint entry named five keys and headings (Dream `:16185-16189`), not the `## Verification` binding (`DW-marshal-142-1`), and the designs of 142.1 and 142.2 left a plan unread though v7.3.0 writes into an existing one (`DW-marshal-142-1-2`, `-2-2`). Half the Stories were added during the build.
2. **A design walks the success clauses and tests its premises** (the table above). Proposed for `docs/reference/agent-brief-template.md`.
3. **A build brief that has a Story close a deferral row runs `prove-row --per-hunk` for it.** The rule is in team memory (`.agents/memory/feedback/the-full-preflight-s-blocking-lane-preflight-prove-rows-prov.md`); the common build brief, the first build brief of 142.6 and the template do not name it. The second and third reviews of 142.6 each had a blocker on it, and its commits were rebuilt. The lane also went red after 142.4 merged (its result file `:208`).
4. **Automated check: a capability does not ship over an open row of its own Stories.** `why_not_shipped` (`pyforge/steward/cutover_ledger_check.py:390`) reads the marker and the covering Stories' statuses. MARSHL-CAP-314 was marked shipped with two clauses unmet and put back after a review (`.memlog.md:4725`). Proposed: `--ship` names each open row of medium or higher that a covering Story raised, and refuses unless each is accepted by name. Today that rule would name `DW-marshal-142-2-1` and `-4-1`.
5. **A record cites a test or a symbol, or a check holds its line number.** In 142.5 one added line left every citation below it one short (third pass), and the next pass found one more in a test file.
6. **A station skill's sentences on what a verb writes come from a listing taken from the code first.** Story 142.3 failed three passes, on sentences about what a verb deletes, merges or writes; its skill test held verb names and not what a verb does.
7. **Proposed: a merge waits for the reviewer's read of its head, and a `FAIL (code)` pass always goes to another pass.** 142.5's gate change `10f91c5d` was merged before the reviewer had read it (its result file `:169`). 142.6 was closed by the lead after a `FAIL (code)` pass (`:231-239`), whose blocker was a row's proof; the reviewer found the product code and tests sound. `docs/dreams/pyforge-steward.md:13361` lets the lead close a Story that fails only on wording and sends a code fault back.

No line of `AGENTS.md` is proposed for change.

## Optional code follow-ups

- The supervisor's own landing after a build does not run the review gate. `evaluate_land_only_spec_gate` is called at `cli/dispatch.py:3680` and `cli/drain_plan.py:412` alone; the supervisor lands at `dispatch_supervisor/__main__.py:2066` (read in the code, not run).

## Verdict

`accepted-with-open-items`. Each `## Done when` line holds at `3a0b9a7f`. Single files run in this session, each exit 0: `test_skill_follows_the_v7_store.py` 40 passed; `test_dispatch_binds_to_the_proof_table_live_tree.py` 2; `test_dispatch_reads_the_v7_3_0_result_file.py` 321; `test_land_gate_reads_markdown.py` 303; the two `*_marks_the_plan_live_tree.py` files 6 together; `test_deferred_work_intake.py` 19; doctor's `test_sources_chain_bullet_deferrals.py` 124. That the tests failed on the code as it stood is taken from the result files and reviews, not re-run.

A closure check has to weigh:

- **The review gate and the normal flow.** The Outcome says a dispatch is read as failed when its review failed. By the call sites above, a `built` file with a failing `## Review` still lands from the supervisor. 142.1's result file says so (`:63`) and its second review said so; I found no open ledger row for it.
- **Open rows.** Medium: `DW-marshal-142-2-1` (a review's deferrals go to a file the intake does not read) and `DW-marshal-142-4-1` (a ticket with no plan and no result file is verified with no binding). Low: `DW-marshal-142-5`, `-6-3`, `-6-4`, `-6-5`. The line that marks MARSHL-CAP-314 shipped names the four low ones alone (`.memlog.md:4732`).
- **Unread changes.** The changes after `d28d0d79` of 142.6 (the ledger, the result file, one test) and the last edits of 142.3 after its passing pass (its result file, `## Review`) had no reviewer.
- **Suites.** 142.5's result file records marshal's suites as not run (`:27`). The run recorded for 142.6, on a tree with 142.5 in it, passed 14777 tests and failed one live test (`:194`, `:195`); that file passes now (7 passed).
- **No live run.** The result files of 142.2, 142.4, 142.5 and 142.6 each say no v7.3.0 build was dispatched; a live dispatch is a declared non-goal.
- The six requirement lines in the epic file equal the initiative ticket's.

## Assumptions

- Headless: no one confirmed a choice here. The scope is the epic alone.
- MARSHL-REQ-267 is judged by the capability's success clause, "seen by the land gate". A reader who takes the Outcome sentence as the bar would find it unmet for the supervisor's landing, and the verdict would be `rejected` until a person decides.
- The review reports and briefs are untracked session files; they are named here by Story and pass.

## Since this retrospective (2026-12-24)

The closure check did not take the success clause as the bar: it read MARSHL-REQ-267's own line, FR-267 and the Outcome, and gave NOT YET for the supervisor's own landing. Bug 142.7 fixed that landing, which now refuses a build whose own review failed or states no verdict (DW-marshal-142-7-1 names a file it still reads past); the counts of six Stories above are from before it. The reviewer of the bug, the session of that check, then gave CLOSE, SCOPE TO CONFIRM, and the operator closed the epic on 2026-12-24 with "Close all 13".
