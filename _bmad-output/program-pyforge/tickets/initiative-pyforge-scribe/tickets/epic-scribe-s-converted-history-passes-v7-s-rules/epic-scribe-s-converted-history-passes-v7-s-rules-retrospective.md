---
epic: epic-scribe-s-converted-history-passes-v7-s-rules
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: scribe Epic 45, scribe's converted history passes v7's rules

## Epic summary

- Tickets: four Stories, 45.1 to 45.4, all `done` (`tickets.py status` on the epic folder: total 4, done 4). No `built` row and no pending ticket.
- Criteria: declared. The epic file holds one requirement line, STEWRD-CAP-200 (its line 36), and no `## Done when` section.
- Read again on 2026-12-24, on branch `w46-close` at `dab3ff93`: Doctor's packaged specification linter over scribe's initiative ticket, epic files and Story files (61 files) reported 0 findings (10 checked, 51 skipped as `done`); `tickets.py trace` on the initiative read `clean: true`, 74 declared ids, with no uncovered id, dangling cover or covers drift; Doctor's `data/` folder holds no `ticket-trace` baseline file.
- Sources checked: the epic file and `tickets.toml`; the four Story plans; the Story files of 45.1 and 45.3 (requirements); the initiative's `.memlog.md` and `deferred-work-ledger.md`; `compile.py`, `test-architecture.md`, `git log`; the lane's two review reports and two re-review reports of 2026-12-19, which are session files outside the repository.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a Story does not reach `done` while a command of its Verify line has no recorded exit.** Story 45.1's file requires `detectors-ci` to exit 0 (line 78), and its plan's checks table does not name it. The plans of 45.2, 45.3 and 45.4 record none either. The second lane review ran it at the lane head and read exit 1; two of the reds were the lane's own (a `type: feature` plan with no `flag:` block, and a stale how-to page), and both were fixed in the review revision (the plans of 45.3 and 45.4).
2. **Reviewer guidance: a rewrite is read clause by clause against the old text for "may", "shall" and "retired".** The linter passed a first rewrite of SCRIBE-CAP-23 that turned an optional behaviour into an obligation. The separate review also found a retirement dropped from two lines and a list shortened in SCRIBE-CAP-30 (the plan of 45.1, "Review revision"). No linter rule reads meaning. No `REVIEW.md` exists at the repository root, so the rule would go into `docs/reference/agent-brief-template.md`.
3. **Rule: a plan holds its review verdict and findings, and cites path:line, not a commit.** None of the four plans has a `## Review` section; the reports are session files. The commits the plans cite (for example `9acf95fb6a`, `9bab3a0565`) do not resolve in this repository, whose history begins at `ca9c1759` of 2026-12-20. A closure check cannot replay the plans' "before and after" from git.
4. **Process: a held-back fix is kept in the repository, and a row whose reason names a condition is read again when the condition is met.** DW-scribe-44-12-4 (ledger line 962) says the fix was written and tested, its patch kept in the lane's scratch folder, and held until Story 45.4's commit reached `origin/main`. That work is on `main`; `compile.py:1367` still writes the title uncut and the row is still open.
5. **Automated check: an epic whose tickets have started carries a `status`.** The product owner's rule is that a container reads `in-progress` once its first ticket starts (`.agents/skills/bmad-agent-po/references/board.md:57`). This epic file has no `status` key, its description still says "Both Stories are minted `blocked`, and neither has a story spec" (line 20), and its `covers:` is empty (line 5) while all four breakdown entries cover STEWRD-CAP-200. The same proposal is item 2 of steward Epic 171's retrospective.

## Optional code follow-ups

- DW-scribe-44-12-4: cut the title in the ticket index's head line (`compile.py:1367`).
- DW-scribe-44-10 reads `status: open`, and its condition no longer holds: marshal's `marshal-policy.toml` names `bmad-method-llms-full` 0 times. Story 45.3 had to leave the row unchanged because of where its file sits.
- SCRIBE-CAP-13's line names the initiative ticket and not its capabilities companion, which the compile now reads (the plan of 45.4, Result, "For the lead"). Whether the line changes is a question for `bmad-agent-po`. I found no ledger row for it.

## Verdict

`accepted-with-open-items`. STEWRD-CAP-200's line for this epic holds on today's evidence: the linter reports nothing on the files it reads, the trace is clean, and Story 45.3 triaged the 41 open rows of Epic 44 (23 closed, 18 kept open). All four Stories read `done`. The reviews end at PASS for 45.1 to 45.4, after "changes required" on 45.1, 45.3 and 45.4.

What a closure check has to weigh:

- **No `## Done when`.** The judgement rests on one requirement line.
- **The requirement copy differs from its source.** The epic reads "this Epic shall rewrite scribe's converted history until it passes v7's rules"; steward's initiative ticket (line 329) reads "until every converted plan, entry and requirement line passes v7's own rules, clearing no finding by baseline". The difference reads as a restatement for one station's scope.
- **The linter never read most of the converted history.** It skips a `done` ticket: it checked 4 of 47 files when Story 45.1 started (its plan, Result), and 10 of 61 today. "Lint clean" says nothing about the text of the finished tickets, while steward's line asks that every converted entry pass.
- **`detectors-ci` is not recorded for any of the four Stories.** A later green run is noted only in the lead's session notes, at a commit that does not resolve. I ran no gate.
- **Open rows of medium severity that Story 45.3 triaged:** DW-scribe-44-3 (steward's adoption register still names the old manifest), DW-scribe-44-5 (marshal's seed template still names `bmad-agent-po`, `dream-first-workflow.md.j2:3`) and DW-scribe-44-7 (an operator act on each loop home). Each carries a `verified:` reason. 15 rows of low severity are also open.
- **81 of 103 plans lacked a `baseline_revision` when 45.2 read them** (its plan, Result). Story 45.2 was asked to list them and add none.
- **Left to the operator:** whether SCRIBE-REQ-19, a retired requirement, is marked dropped. The plan of 45.2 says its cover, and that of SCRIBE-REQ-18, rest on an archived Story that "re-checked" the requirement. I found no ruling in the memlog.
- **No test of their own:** Stories 45.1 and 45.2 rewrite planning text (`test-architecture.md` reads "none observed" for both).

## Assumptions

- "v7's rules" was read as the two the Stories name: the specification linter (Doctor's copy, since v7.3.0 ships none) and `tickets.py trace`.
- The criteria are the epic's requirement line alone, because there is no `## Done when`.
- The linter and the trace were run directly, read-only. No suite, gate or `pixi run` was run.
- The review reports were read as sources. They are outside the repository and may not outlive this effort.
