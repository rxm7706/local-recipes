---
epic: epic-every-harness-finds-current-conda-forge-facts
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: scribe Epic 48, every harness finds current conda-forge facts

## Epic summary

- Tickets: two Stories, 48.1 and 48.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared. `## Done when` asks for both Stories done and SCRIBE-CAP-45 holding.
- **What was done toward closing it, on 2026-12-23.** Commit `0e25ab22` moved both plans from `built` to `done`, set the SCRIBE-CAP-45 ledger row from `B-only` to `rebuild`, wrote "Epic 48 closes" to a memlog, regenerated the roadmap and added a team-memory record. That change was reviewed, and `6581a47a` answers the review and moves the memlog line to the epic's own `.memlog.md`.
- **What was not done.** The epic file has no `status` key. It had no retrospective before this file. I found no closure check of its `## Done when` by a fresh reviewer. The operator's words, "Do both", answered a question about finishing the close and removing lane worktrees (the epic memlog, line 10), before either of those existed.
- Read on 2026-12-24 at `dab3ff93`: the snapshot's `verified-against:` record matches today's pins (`rattler-build` 0.81.0 in `pixi.lock`; `conda-smithy` 2026.12.22 at `pixi.toml:1127`; `requires-pixi >=0.85.0`, below the recorded 0.87.0; `conda-forge-pinning` 2026.09.25.23.22.04 in `pixi.lock`; `python_min` 3.11 first in `conda_build_config.yaml`). Section 6 holds 145 rows with 145 distinct ids: 132 `HOLDS`, 10 `FIXED`, 2 `DOES-NOT-HOLD`, 1 `OPERATOR-DECISION`; by status 140 fixed, 2 open, 1 the operator's, 2 with nothing to fix. The card names the skill first; the on-trigger page (line 196), `docs/map.yaml` (line 317) and the `skills-tooling` hub (line 32) point at the pages.
- Sources checked: the epic file and its memlog, both Story files and plans, the currency test, the card, the snapshot's head and section 6, `git log` of pull requests 16 and 17, the skill's `CHANGELOG.md`, and a session log of a full preflight at `6581a47a`, outside the repository, which ends with exit 0.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: an epic whose tickets all read `done` and that carries no `status: done` with a retrospective is reported, and so is a memlog line saying it closes.** This epic's memlog says it closes and its file says nothing. The product owner's rule offers the retrospective before a container closes (`board_closure` in `.agents/skills/bmad-agent-po/customize.toml`); nothing holds it.
2. **Automated check: both agent cards are governed for dead names.** `scripts/governance_currency_check.py:68-77` does not list the conda-forge card, which carries commands to run. A renamed task or script in it would red nothing.
3. **Automated check: the snapshot's two count tables are counted.** The currency test reads the frontmatter record only. The counts of section 6 are typed by hand. They match the rows today.
4. **Rule: the plan holds the review's verdict.** Neither plan has a `## Review` section. The reviews are named only in commit messages (`e2b5b1c1`, `0099238c`, `6581a47a`). The work they found was large: the findings table still read open for 132 of 145 rows, and 28 findings were corrected where the audit named them and wrong elsewhere (`0099238c`). The team memory already holds the rule for checking a fix lane (`fb61b518`).
5. **A claim that a harness can reach a page is proven by a run, or worded as what the files show.** The Outcome says a session on any named harness opens the card and the snapshot. No live run is recorded.
6. **An open finding in a snapshot table has a ledger row.** G-pixi-14 (ten station tasks call `pixi build`) and G-pixi-20 (`PIXI_PROJECT_ROOT` still read) read open, and G-pixi-17 waits for the operator. I found no deferred-work row for any of the three.

## Optional code follow-ups

- G-pixi-14 and G-pixi-20, as above.

## Verdict

`accepted-with-open-items`. Both Stories read `done`, and each item of SCRIBE-CAP-45's Success sentence is borne out: the snapshot, the card, the on-trigger entry, the map row and the record exist, and the record matches the pins. The two requirement lines of the epic file are the same as the initiative ticket's. The plan of 48.2 records the test red on a record one version behind and green on the tree in `cfe` and in `pyforge-guild`.

What a closure check has to weigh:

- **The epic is not closed.** Treat the memlog's "Epic 48 closes" as the record of the Stories' and the ledger row's close. The epic still needs the closure check, the operator's confirmation or a ruling that the words of 2026-12-23 are that confirmation, and then its `status`.
- **The currency check was not run today.** I compared the five values by reading.
- **"Every named harness" has no live run behind it**, and the card names four harnesses.
- **Three findings stay open or with the operator** (G-pixi-14, G-pixi-20, G-pixi-17) with no ledger row. Fixing them is outside this epic's scope by its own non-goal.
- **The test holds five values where Story 48.2 asks for four.** `conda-forge-pinning` was added by `e2b5b1c1` after review; the Story file was not changed.
- **No open ledger row of medium or higher severity names this epic.**

## Assumptions

- The verdict tables and counts of the snapshot were not re-derived from the audit's five verdict files, which are outside the repository.
- The session log of the preflight at `6581a47a` was read as evidence of that run only; it will not outlive the session's cache.
- No suite, gate or `pixi run` was run.
