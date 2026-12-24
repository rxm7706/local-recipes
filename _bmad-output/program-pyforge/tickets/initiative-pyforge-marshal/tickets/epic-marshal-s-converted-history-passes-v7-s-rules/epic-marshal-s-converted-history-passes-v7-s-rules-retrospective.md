---
epic: epic-marshal-s-converted-history-passes-v7-s-rules
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: marshal Epic 140, marshal's converted history passes v7's rules

## Epic summary

- Tickets: three Stories, 140.1, 140.2 and 140.3, all `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket.
- Criteria: declared, the one line of the epic file's `## Requirements` (STEWRD-CAP-200, epic file line 62). The epic file has no `## Done when`. Each entry's `verify` in `tickets/tickets.toml` (lines 8, 22, 36) is read beside it.
- Names used below: "plan 140.1", "plan 140.2" and "plan 140.3" are the three `-plan.md` files under `tickets/`; "the ledger" is the initiative's `deferred-work-ledger.md`.
- Read on 2026-12-24, read-only: `tickets.py trace` on marshal's initiative is clean (608 ids declared, 25 parked, none uncovered); `tickets.py status` on it reports no `undeclared_after` and no `order_conflict`; Doctor's copy of `spec_lint.py`, run by hand over the initiative ticket and every epic and story file picked by name (151 files, 14 checked, the rest skipped as done), reports no finding. No gate and no suite was run.
- Sources checked: the epic file and `tickets.toml`; the story files of 140.1 and 140.2; plan 140.3 whole and the other two plans in their intent, result and review lines; the initiative ticket, its capabilities companion, the ledger and the memlog by search; rulings (dg) and (dh) on `docs/dreams/pyforge-steward.md`; `scripts/detectors.py`; the lanes' review reports under `/home/rxm7706/.cache/pyforge-wave2-work/completion/` (session files, not tracked).
- Not readable: this clone's history starts at the sanitized snapshot `ca9c1759` of 2026-12-20. The commits that built these Stories, and the baselines the plans cite (`e05a1a8692`, `f8cc31fc9f`, `a2905800b1`), are not objects in it, so no before-and-after check was run again.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: an open deferral with no written reason.** Story 140.3 left five rows untouched because they "wait for the rewrite lanes" (plan 140.3, lines 99 to 100). The rewrite lanes were Stories 140.1 and 140.2. Both are `done` and neither took the rows. All five still read `status: open` with no `verified:` line (ledger lines 10691, 10954, 11506, 11553 and 11648), and DW-marshal-139-9-4 is `medium`. Operator ruling (di) says each row is fixed, closed on evidence, "or kept open with a written reason" (`docs/dreams/pyforge-steward.md` lines 12867 and 12868), and the entry's `verify` says the same of Epic 139's rows (`tickets.toml` line 36); the plan's own first criterion added "but the rows that wait" (plan 140.3, line 50). Proposed: a triage Story does not reach `built` while a row it names has neither a verdict nor an owner ticket, and `deferred-work-check` warns on an `open` row with no `verified:` line whose source epic has every ticket `done`.
2. **Reviewer guidance: a mass rewrite is judged for meaning, and the linter cannot do that.** `spec_lint.py` can read 0 while a clause says less than its source. The builder's read-through corrected three clauses that had left out the line's main act (plan 140.1, lines 150 and 156). The separate review read about 195 of the 602 lines by hand, part of the sample picked for low word overlap, and found six that stated only part of their source and one that followed a superseded sentence (its report, findings L1 and L3). The seven were corrected (plan 140.1, line 151). The report shows no line-by-line reading of the other lines, only a polarity scan over all 602. Proposed: the brief for a rewrite Story says the review reads every changed line against its source, or states the sample, the defects found in it and what happens to the rest.
3. **Automated check: a plan at `done` carries its review's verdict.** None of the three plans has a `## Review` section. Plans 140.1 and 140.2 name only finding numbers (L1, L3, L6 to L8); plan 140.3 records CHANGES (line 190) and not the re-review's PASS. The reports that hold the verdicts (140.1 PASS, 140.2 PASS, 140.3 CHANGES then PASS) sit in a cache folder outside the repository. Proposed: `story-status-check` reports a `done` plan with no `## Review` line that names a verdict and who gave it.
4. **Ticket upkeep: a ruling that replaces a boundary reaches the epic file.** The Description says both Stories run through the v7 dispatch and are minted `blocked` (epic file lines 34 to 36). Ruling (dg) moved them to the session path and (dh) added a third Story (`docs/dreams/pyforge-steward.md` lines 12860 and 12864). The epic file's Notes record neither. Proposed: the product owner's replan adds one Notes line to each epic whose stated boundary a ruling replaces.
5. **Automated check for any later bulk conversion: a converted line is compared with its source.** The conversion had left 55 of the 62 lines MARSHL-REQ-88 to MARSHL-REQ-149 stopping mid-sentence, and MARSHL-REQ-229 and MARSHL-REQ-232 holding a register sentence in place of the requirement (plan 140.1, line 157). Proposed: a converter or a fold ships a round-trip test that fails on a line cut short of its source.
6. **Tool economy: anchors by line number.** The live suite went red once because a fix moved lines under the compiled `pyforge-marshal` skill's anchors, and the fix was rewritten line for line to hold them (plan 140.3, line 176). Proposed: the anchor test resolves a symbol, not a line.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- DW-marshal-139-16-2 no longer holds: `marshal-policy.toml` lines 284 and 963 name `scripts/bmad_tea_playwright.py`, the path the row asks for. Close it on that evidence.
- DW-marshal-139-9-4: the companion's `## MARSHL-CAP-256` text (line 1039) still names `parse_declared_low_risk`, while the code has `parse_plan_risk` (`core/spec_low_risk.py:77`). The requirement line no longer names it. The row needs a verdict that says whether a companion's former text is ever amended.
- DW-marshal-139-12-3, DW-marshal-139-17-14 and DW-marshal-139-8-3 each still needs a verdict: the clauses the first names now sit in the companion as former text; the architecture still says at line 1952 that the marker and the planning symlinks must always agree; steward's policy still names the whole guild initiative at line 1860.

## Verdict

`accepted-with-open-items`. The requirement, to rewrite marshal's converted history until it passes v7's rules, is borne out by the trace and linter readings above. Both checks are now gates, with no advisory source (`scripts/detectors.py` lines 383 to 389 and 411).

What a closure check has to weigh:

1. Five Epic 139 rows are open with no written reason, one `medium` (item 1). Story 140.3's `verify` and ruling (di) are not met for them; only the plan's own carve-out covers them, and I found no operator ruling for it.
2. "The new line states what the old line stated" rests on a sample read by the reviewer (item 2). A spot reading of lines outside that sample would be the cheapest test.
3. The requirement copy differs: the epic file (line 62) says "this Epic shall rewrite marshal's converted history until it passes v7's rules"; steward's ticket (line 329) says every converted plan, entry and requirement line passes, "clearing no finding by baseline".
4. The epic file has no `## Done when` and no `status` key.
5. The only ledger row this epic minted is DW-marshal-140-3-1 (`low`, open): the drain plan refuses a released ticket whose plan is the conversion's stub.

## Assumptions

- The scope is the epic alone.
- The EGM drift stage was skipped: `pyforge.marshal.egm_retro_drift` reads off (`src/platform/config/flag-overlays.json` line 15), and this run may not call `pixi run`.
- Criteria are called declared although the epic has no `## Done when`.
- The linter was run over files picked by name, not through Doctor's store adapter, so its file count differs from the gate's.
- The review reports are session files and may not outlive a cleanup, so what this file takes from them is restated here.
