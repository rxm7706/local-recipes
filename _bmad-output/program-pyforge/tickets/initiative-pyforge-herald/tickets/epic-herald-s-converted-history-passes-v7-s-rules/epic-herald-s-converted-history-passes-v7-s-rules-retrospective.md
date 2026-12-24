---
epic: epic-herald-s-converted-history-passes-v7-s-rules
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: herald Epic 75, herald's converted history passes v7's rules

## Epic summary

- Tickets: three Stories, 75.1, 75.2 and 75.3, all `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket.
- Criteria: declared, the one line of the epic file's `## Requirements` (STEWRD-CAP-200, epic file line 39). The epic file has no `## Done when`. Each entry's `verify` in `tickets/tickets.toml` is read beside it.
- Names used below: "plan 75.n" is that Story's `-plan.md` under `tickets/`.
- Reviews, from the lanes' reports under `/home/rxm7706/.cache/pyforge-wave2-work/completion/` (session files): 75.1 PASS with four `low` findings, the reviewer having read all 64 `HERALD-REQ` lines against the PRD and all 67 `HERALD-CAP` clauses against their former text; 75.2 PASS with three `low`; 75.3 PASS with three `low`.
- Read on 2026-12-24, read-only: `tickets.py trace` on herald's initiative is clean (131 ids declared, 1 parked, none uncovered); `tickets.py status` on it reports no `undeclared_after` and no `order_conflict`; Doctor's copy of `spec_lint.py`, run by hand over the initiative ticket and every epic and story file picked by name (80 files, 3 checked, the rest skipped as done), reports no finding. No gate and no suite was run.
- Sources checked: the epic file and `tickets.toml`; the three plans (75.1 and 75.2 in their results and review lines); the three review reports; the ledger rows of Epic 74; rulings (dg) and (dh).
- Not readable: the clone's history starts at the sanitized snapshot `ca9c1759` of 2026-12-20, so the commits and the baselines the plans cite were not read, and "no id, marker or date changed" rests on the plans and the reviews.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Reviewer guidance: a rewrite is read line by line. It worked here.** `spec_lint.py` passed a clause saying each deck twin is framed "under its own origin", where FR-10.4 says the portal's own origin (PRD lines 1260 to 1262), and a clause that promised a searchable archive where FR-5.3 leaves search to the browser. The full read found both (75.1 review, L3 and L2), and both were corrected (plan 75.1, line 113). Marshal's review of the same kind of rewrite read a sample (marshal Epic 140's retrospective). Proposed: the full read is the rule in the brief for a rewrite Story.
2. **Automated check: a plan at `done` carries its review's verdict.** Plan 75.3 has no review note at all. Plans 75.1 and 75.2 mention fixes after a review and no verdict. The verdicts above exist only in a cache folder outside the repository. Proposed: `story-status-check` reports a `done` plan with no `## Review` line that names a verdict and who gave it.
3. **Automated check for any later bulk conversion: a converted line is compared with its source.** The fold had cut or replaced HERALD-REQ-34, -35, -45 and -49 (plan 75.1, lines 115 to 130), and the conversion had kept only the first id of the range `CAP-20..CAP-61` (plan 75.2, line 91). Proposed: a converter or a fold ships a round-trip test that fails on a cut line or a narrowed range.
4. **Ticket upkeep: a ruling that replaces a boundary reaches the epic file.** The Description says both Stories are minted `blocked` and run through the v7 dispatch (epic file lines 23 and 24). Ruling (dg) moved them to the session path and (dh) added a third Story (`docs/dreams/pyforge-steward.md` lines 12860 and 12864). Proposed: the product owner's replan adds one Notes line to the epic.
5. **Tool economy: `prove-rows` in a lane worktree.** Story 75.3 expected `prove-rows --per-hunk` to exit 0 and got 2: it judged 21 `fixed:` rows of other lanes and could not judge 20 of them without their environments (plan 75.3, lines 190 to 195). Proposed: the check reports a row it cannot judge apart from a row that fails, or takes the lane's own rows as its scope.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- None from this epic's code. It minted no ledger row.

## Verdict

`accepted-with-open-items`. The requirement, to rewrite herald's converted history until it passes v7's rules, is borne out by the trace and linter readings above; both checks are now gates (`scripts/detectors.py` lines 383 to 389). Story 75.3's `verify` holds: of Epic 74's ledger rows four are open today, each with a written reason.

What a closure check has to weigh:

1. The requirement copy differs: the epic file (line 39) says "this Epic shall rewrite herald's converted history until it passes v7's rules"; steward's ticket (line 329) says every converted plan, entry and requirement line passes, "clearing no finding by baseline".
2. The epic file has no `## Done when` and no `status` key, and its Description states boundaries that rulings replaced.
3. HERALD-REQ-49 is not a requirement of the PRD: by operator ruling (ed) its line states the next free id, and the initiative's Notes mark it `Dropped`, so it reads as parked.
4. The review verdicts are not in the repository (item 2).
5. Story 75.3's `prove-rows` run exited 2; the plan says no unjudged row is herald's, and the Story fixed no row with a `fixed:` line.

## Assumptions

- The scope is the epic alone.
- Criteria are called declared although the epic has no `## Done when`.
- The linter was run over files picked by name, not through Doctor's store adapter.
- The review reports are session files and may not outlive a cleanup, so what this file takes from them is restated here.
