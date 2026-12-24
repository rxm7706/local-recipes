---
epic: epic-every-rule-an-agent-learns-reaches-every-harness
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: scribe Epic 46, every rule an agent learns reaches every harness

## Epic summary

- Tickets: five Stories, 46.1 to 46.5, all `done` (`tickets.py status` on the epic folder: total 5, done 5). No `built` row and no pending ticket.
- Criteria: declared. `## Done when` asks for every Story done and SCRIBE-CAP-39 to SCRIBE-CAP-43 holding.
- Read on 2026-12-24 at `dab3ff93`: git tracks no file under `.claude/memory/` and 441 under `.agents/memory/`; `CLAUDE.md:53` holds the bare import; `python scripts/harness_projection.py` exited 0; `AGENTS.md` is 15,943 bytes and the invariants card 1,541; the five capability-ledger rows read `mode: rebuild`.
- Sources checked: the epic file, `tickets.toml`, the capabilities companion's five sections, the plans, `git log`, `promote.py`, the currency test and its kept list, scribe's and doctor's deferred-work ledgers, and the review reports of 46.1 to 46.5, which are session files outside the repository.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a plan whose Result lists a check as not run does not become `done`.** Story 46.5 was a "First-pass build (operator ruling 2026-12-19: tests, reviews, full preflight and fixes later)" (its plan, line 84). Line 95 lists as not run scribe's two suites, `governance-currency`, `docs-currency-check`, `detectors-ci` and the manual checks. The plan was never written again, and `9ea840ad` closed the Story. Earlier in the same epic, the plan of 46.3 records `detectors-ci` exit 1 on a `burn-down-audit` finding against 46.1's plan, whose own lane checks do not include `detectors-ci`.
2. **Rule: the plan holds the review's verdict.** None of the five plans has a `## Review` section. The review of 46.5 passed with nits and marked two of its criteria partly met; the plan shows nothing of it, only commit `60571595` and the ledger row's note. The last reviewer verdict on 46.2 was "changes required" (a loose `Enforcement:` line that capture accepted and the check would reject). The fix is in the code (`refuse_bad_enforcement_notes` in `promote.py`), and I found no later independent verdict on it.
3. **Rule: when a build departs from a capability's text, the same change amends that text through `bmad-agent-po`.** Story 46.2 built to its acceptance criterion where SCRIBE-CAP-40 said otherwise (its plan, line 247). The companion's description was then changed on the lead's decision (the initiative memlog, line 654, "not an operator ruling"); its Success sentence was not.
4. **Automated check: no live file names the old team-memory path.** Story 46.5 held this by a grep run by hand. Its review asked for a check (finding 6), and five lines of Dream text still name `.claude/memory/` (under Verdict).
5. **Reviewer guidance: a test that plants a change plants a different value.** The review of 46.5 found a test that replaced `.agents/memory` with the same string and so proved nothing; `60571595` fixed it. The plan records no red run of that Story's new test.
6. **Burn-down: the kept list of records with no enforcement line.** 273 of 357 feedback records carry none, each named in `team_memory_currency_kept.toml`. The list only shrinks and its bound (274 rows, `test_team_memory_currency.py:68`) has not moved since it landed. I found no ledger row or Story that asks for it to shrink.
7. **Enforcement candidates left as prose.** Story 46.1 listed rules that a hook row or a detector would hold better (its plan, "For the lead and the operator"), among them destructive `kubectl` and `pkill -f`. `guild-roster.json` `session_denials` holds no row for those two, and no ledger row names the list.
8. **Automated check: an epic whose tickets have started carries a `status`** (`.agents/skills/bmad-agent-po/references/board.md:57`). This epic file has none.

## Optional code follow-ups

- Re-point the five Dream lines, or have the operator rule that a Dream's standing text is history.
- Make SCRIBE-CAP-40's text and the promotion's hub choice agree.

## Verdict

`accepted-with-open-items`. All five Stories read `done`, and each of the five requirement lines of the epic file is borne out by the tree, subject to the first point below. The lines are the same as the initiative ticket's. The reviews of 46.1, 46.3 and 46.4 end at PASS; 46.2's ends at "changes required" (improvement 2); 46.5 passed with nits, and `60571595` and `fa1f6689` answer its first three findings.

What a closure check has to weigh, the first two before anything else:

- **SCRIBE-CAP-40, "file each private rule in its topic hub".** A note that matches no hub with enough weight is filed under its type's hub (`promote.py:26-29` and `:163`). The companion says the promotion files a rule "never only under the type hub". In the reviewed run, 41 of 100 notes went to a type hub; the reviewer judged 7 of the other 59 clearly wrong and called it not blocking. A human can name the hub in the note or correct the record. The companion's Success sentence also says "the promoted record holding the original text", while the code keeps the original in the private source stub and the team record holds the rewrite only.
- **SCRIBE-CAP-43, the companion's Success sentence.** It says no live file names `.claude/memory/` outside `archive/`, a dated Dream entry, a memlog, a plan at `done` and a dated deck, each remainder listed. `docs/dreams/pyforge-scribe.md` lines 24, 42, 71 and 91 and `docs/dreams/pyforge-charter.md` line 300 name it in standing text. The review of 46.5 said to list them or re-point them with the operator (finding 7); neither was done and no ruling covers it. I read the five requirement lines as the declared criteria and these two points as departures from companion detail. A closure check that counts the Success sentences as criteria should read this epic as not met until both are fixed or ruled on.
- **No recorded run of 46.5's sixth criterion** (the two suites and `detectors-ci`). Its review ran subsets (497 and 1156 tests passed) and no full suite. I ran no suite.
- **SCRIBE-CAP-39 cannot be derived again from the repository.** Its evidence is the 2026-12-19 audit and private notes, neither tracked; it rests on Story 46.1's table and the two reviews of that Story.
- **No open ledger row of medium or higher severity names this epic.** One low row does: DW-doctor-ep-2026-12-19-1 (two detectors still accept a commit id as a resolution citation).
- **Low findings left by the reviews are in no ledger.**

## Assumptions

- "Requirements SCRIBE-CAP-39 to SCRIBE-CAP-43 hold" was judged on the five lines of the epic file, with the companion's sections as their detail.
- The projection script was run without `--write`. No suite, gate or `pixi run` was run.
- The review reports are outside the repository and may not outlive this effort.
