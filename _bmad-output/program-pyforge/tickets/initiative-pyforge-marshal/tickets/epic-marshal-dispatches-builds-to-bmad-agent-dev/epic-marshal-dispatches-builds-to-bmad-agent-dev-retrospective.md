---
epic: epic-marshal-dispatches-builds-to-bmad-agent-dev
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: marshal Epic 141, marshal dispatches builds to bmad-agent-dev

## Epic summary

- Tickets: three Stories, 141.1, 141.2 and 141.3, all `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (lines 25 to 32) and `## Done when` (lines 36 to 38).
- Commits: `101970ab` (the chain), `acda95cf` (141.1), `1dad7dc5` (141.2), `dd5b78e4` (141.3 minted), `5271c60c` (141.3), `71076236` (Results), `7bfb5650` and `cce8a9fd` (two review passes' fixes), merge `506a2822a9` (pull request 12), `fca047e5` (marked `done`).
- Sources checked: the epic file, `tickets.toml`, the three story files and plans; those commits' messages and, for `7bfb5650`, its diff of the epic folder; the initiative ticket, the capabilities companion, the memlog and the ledger by search; the Dream entries of 2026-12-22 to 2026-12-24 (by heading, the last one read); `bmad-agent-dev`'s `references/finalize.md`; marshal's source and tests at the lines cited. I found no report of the two review passes on disk.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: what marshal reads against what the build skill writes.** The epic moved the dispatch to a producer whose output was not first compared with what marshal reads. The Outcome says a dispatch "lands a Story as it does today" (epic file line 21). `bmad-agent-dev`'s result-file frontmatter (`finalize.md`) has no `followup_review_recommended`, no `risk` and no `deferred:` key, and names no `## Auto Run Result` or `## Review Triage Log`; marshal reads them (`core/dispatch_harness_done.py` lines 31, 50 and 396). The review of 2026-12-23 named two of the keys (plan 141.1, line 42); the rest were read on 2026-12-24 (`docs/dreams/pyforge-marshal.md` line 16189). Marshal Epic 142, minted that day, carries the fix. Proposed: a marshal meta-test reads the installed skill's result-file template and requires each key and heading marshal reads to be written there or listed with its fallback, so the next BMAD upgrade reds.
2. **Automated check: an acceptance criterion changed after the build records a decision.** At `dd5b78e4` the 141.3 line of `## Done when` read that no marshal "test, policy glob or capability names a file of the two skills". The review-fix commit `7bfb5650` changed it to "test or policy glob reads" (epic file line 38), with the same change to the story file's `Verify:` and the entry's `verify`. I found no memlog entry for the change (the entries of 2026-12-23, searched). The ground is sound, since MARSHL-CAP-310's former text is a dated record, but the decision belongs in the memlog. Proposed: a check that a diff changing `## Done when` or an entry's `verify` on a started ticket also adds a memlog line.
3. **Automated check: a plan at `done` carries its review's verdict and findings.** The three plans say the Stories were reviewed "in two passes (pull request 12)" and give no verdict and no finding. The findings are readable only in the messages of `7bfb5650` and `cce8a9fd`. `bmad-agent-dev`'s own `finalize.md` (line 27) asks for the verdict and the rejected findings. Proposed: `story-status-check` reports a `done` plan whose review line names no verdict.
4. **Reviewer guidance: a new test's red run is in the Result.** Story 141.1 asks for a unit test "red before the change" (its Verification table, line 35), and its plan's Result shows passes and readings and no red run. Story 141.3 records its own (plan line 41). Proposed: the Result row of a new test names its red run.
5. **Automated check: a wait on another station written in prose.** Entry 141.1 says it "Builds after steward Stories 170.2 and 170.3" in its description, with `after = []` and no `needs:` note (`tickets.toml` lines 7 and 10). Proposed: `ticket-trace` warns on an entry description that names another station's Story with no matching `needs:` note.
6. **Automated check: a current output that names a retired skill.** `presentations/pyforge-marshal/src/marp/pyforge-marshal-executive-summary-2026-09-15.md:66` and `src/slides/fragments/11-one-method-its-modules.html` still present `bmad-agent-dev` as what marshal runs. The deck currency report of 2026-12-24 does not name it, and herald's wording test lists no retired skill. Proposed: both read the estate's retired-skill names. The same point appears in herald Epic 74's retrospective.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- MARSHL-CAP-48, MARSHL-CAP-57 and MARSHL-CAP-155 (initiative ticket lines 356, 365 and 463) still name the unattended build skill; plan 141.3 records that they were left. Epic 142's Boundaries give them to the product owner.
- `marshal adapters smoke` stays unparked and, by plan 141.3, can no longer pass against bmad-loop 0.13.2.

## Verdict

`accepted-with-open-items`. Each `## Done when` line is borne out by reading, in its present wording:

- Line 36: the launch text names `bmad-agent-dev` in auto mode (`adapters/harness_bmadbuild.py:102`, held by `tests/unit/test_harness_bmadbuild.py` lines 250 to 253); `marshal watch` names it (`cli/watch.py:47`); a status in a result file is tested (`tests/unit/test_ticket_dispatch_readers.py:284`); callers are held by `tests/meta/test_build_skill_callers.py`.
- Line 37: the pilot's script, test and pixi tasks are absent, `.cursor/rules/` holds neither pilot file, and MARSHL-CAP-47's line reads `(retired 2026-12-23)`.
- Line 38: the park's reason names `bmad-agent-dev` (`core/status.py`, `PARKED_REASON`); marshal's policy names no file of the two skills; the tests name them only on the allow list of `test_spec_names_live_paths.py`.

What a closure check has to weigh:

1. The `## Outcome` is not borne out: marshal does not yet read a v7.3.0 build's result as it ended. Epic 142 is minted for it and is not done. Closing 141 accepts that this part of the Outcome moves to 142.
2. The 141.3 line holds only in the wording changed after the build, with no recorded decision (item 2).
3. No live dispatch has run; the epic names it a non-goal and the operator's. MARSHL-CAP-313 rests on tests that I read and did not run.
4. Plans 141.2 and 141.3 record a full gate of 53 of 53 lanes on head `20ea8a73`, before the review fixes, and say the final head's run is on the pull request, which I did not read.
5. The requirement copies in the epic file equal the initiative ticket's lines. No ledger row names Epic 141.

## Assumptions

- The scope is the epic alone. Epic 142 is named where it applies and was not reviewed.
- The EGM drift stage was skipped: `pyforge.marshal.egm_retro_drift` reads off (`src/platform/config/flag-overlays.json` line 15), and this run may not call `pixi run`.
- The building sessions' transcripts were not read.
