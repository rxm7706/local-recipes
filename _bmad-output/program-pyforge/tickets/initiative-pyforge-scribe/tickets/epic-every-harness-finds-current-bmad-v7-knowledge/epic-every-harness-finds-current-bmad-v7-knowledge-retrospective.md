---
epic: epic-every-harness-finds-current-bmad-v7-knowledge
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: scribe Epic 47, every harness finds current BMAD v7 knowledge

## Epic summary

- Tickets: three Stories, 47.1 to 47.3, all `done` (`tickets.py status` on the epic folder: total 3, done 3). No `built` row and no pending ticket. Story 47.1 went to `built` and marshal marked it `done` (`7f51d794`); 47.2 and 47.3 moved from `in-review` to `done` at the closeout (`fca047e5`).
- Criteria: declared. `## Done when` asks for the three Stories done and SCRIBE-CAP-44 holding.
- Read on 2026-12-24 at `dab3ff93`: the operating card `docs/reference/bmad-v7-agent-card.md`; the field-guide index; the boot section of `docs/how-to/configure-your-coding-agent.md` (from line 167); the pointers to the card at `docs/reference/agents-md-on-trigger.md:192` and in `agent-instruction-notes.md`; the card's and the index's rows in `docs/map.yaml`; snapshot sections 16 and 17; no `graphify` or `cocoindex` skill under `.agents/skills/`; `recipes/bmad-method/recipe.yaml` at `7.3.0`. The card's three version statements match the estate catalog.
- Sources checked: the epic file, its `.memlog.md`, the three Story files, two plans and one result file, `git log`, the capabilities companion, doctor's and steward's ledgers.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: both agent cards are governed for dead names.** `scripts/governance_currency_check.py:68-77` lists the documents it reads, and the BMAD card is not among them. The independent reviews of 47.2 and 47.3 found the card and the snapshot sending a reader to a `spec_lint.py` that v7.3.0 does not ship, and the snapshot's first line sending agents to rows that named retired skills (the two `## Review` sections). A check that reads the card's commands would have met the first of these. `docs-currency` judges whether a listed source moved, not what the page says.
2. **Automated check: a Story does not reach `done` while a command of its Verification has no recorded result.** The plan of 47.1 names `docs-map-hygiene-check`, `skill-lock-check` and `docs-currency-check` (lines 32 to 34), and its Result records none of the three. The plan of 47.2 names `detectors-ci`, and its rows do not include it.
3. **Automated check: a build that ends `in-review` leaves its Result.** The build sessions of 47.2 and 47.3 left none; the rows were written afterwards ("The build session left no Result" in the plan of 47.2; "left this file with its frontmatter only" in the result of 47.3).
4. **A claim that a harness can reach a page is proven by a run, or worded as what the files show.** The Outcome says a session on any named harness can load the card and the boot how-to. No live probe ran (the plan of 47.1, lines 42 to 44), and the how-to's table reads "not yet run" for all seven harnesses (its lines 159 to 165). The runs are steward Story 168.6's, which reads `built`.
5. **Rule: the plan holds the review's verdict.** Commit `c725621a` says an independent review of 47.1 passed; its plan has no `## Review` section.
6. **Automated check: an epic whose tickets have started carries a `status`** (`.agents/skills/bmad-agent-po/references/board.md:57`). This epic file has none, and its description still says "BMAD 7.2.1 is already installed" (line 17).

## Optional code follow-ups

- DW-doctor-2026-12-23-1: `spec-surface` hashes raw worktree bytes, so a worktree with CRLF files can pass locally and fail in CI. It was found on the landing of this epic's work.
- `AGENTS.md` still says a plan holds a Story's only status and offers `spin`. That is held by the epic minted on 2026-12-24, "`AGENTS.md` names the result file, and says `spin` is parked", and is not part of this one.

## Verdict

`accepted-with-open-items`. The three Stories read `done`. Each item of SCRIBE-CAP-44's Success sentence is borne out by a file: the dated addenda, the card, the field-guide index, the how-to section, the pointers on the on-trigger page and the notes page, the `docs/map.yaml` rows, and no vendor skill. The two requirement lines of the epic file are the same as the initiative ticket's.

What a closure check has to weigh:

- **"Every harness" rests on where the files are, not on a session that was seen to load them.** Story 47.1 recorded that no live probe ran, for any harness, and none is recorded since. The Success sentence asks for files and pointers, so it is met; the Outcome's "a session on any named harness can load" is not proven. What Story 47.1 did check is that the `bmad` skill sits in three harness folders and that `scribe recall` and `codegraph` answer.
- **The card names four harnesses** (Claude, Cursor, Copilot, Devin) in its opening line. `AGENTS.md` also lists Gemini CLI, Antigravity and Codex; the card names those three only where it says which skill tree they read.
- **Open ledger row of medium severity that names this epic:** DW-doctor-2026-12-23-1, whose `source_spec` is Story 47.3. Its owner is doctor, and no Done-when line depends on it.
- **The card still sends a reader on to `.claude/docs/`** for snapshot section 17. A session does not need it to load the card or the how-to.
- **Review records:** 47.2 and 47.3 each hold a short review note; 47.1 holds none.
- **Checks not recorded:** the three of 47.1 and `detectors-ci` for 47.2. I ran none of them.
- **No test of their own:** the three Stories write documentation and a recipe version (`test-architecture.md` reads "none observed" for 47.1 and 47.2).

## Assumptions

- The scope is the epic alone. The recipe's build and hash were not checked again; the result file of 47.3 says its reviewer matched them.
- "Named harness" was read as the harnesses the Dream entry of 2026-12-22 and the card name, with `AGENTS.md`'s longer list noted above.
- No suite, gate, probe or `pixi run` was run.
