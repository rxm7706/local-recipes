---
epic: epic-herald-s-pages-facts-and-checks-read-the-ticket
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: herald Epic 74, herald's pages, facts and checks read the ticket tree

## Epic summary

- Tickets: seven Stories, 74.1 to 74.7, all `done` (`tickets.py status` on the epic folder: total 7, done 7). No `built` row and no pending ticket. Only 74.6 has a story file; the other six have their criteria in `tickets/tickets.toml`, their plans and the initiative's `archive-v6/epics.md`.
- Criteria: declared, the epic file's `## Requirements` (lines 69 to 79) and `## Done when` (line 83).
- Names used below: "plan 74.n" is that Story's `-plan.md` under `tickets/`; "the lead's notes" are a session file of the completion effort of 2026-12-18, kept outside the repository and tracked nowhere in it.
- Reviews: plans 74.1 to 74.5 and 74.7 each carry a "Reviews and `done`" section (74.3 was sent back on one line; 74.2 and 74.5 had two rounds). Plan 74.6 records CHANGES and one fix round; the re-review's report reads PASS, no high and no medium.
- Read on 2026-12-24, read-only: `tickets.py trace` on herald's initiative is clean (131 ids declared, 1 parked, none uncovered); `scripts/deck_currency.py --root . --json` reads `drifted` with 16 findings, all on the scribe deck (11 cite `.claude/memory`, 4 cite `.claude/scripts`, 1 verb list is stale). Plan 74.6 and its re-review read `current`. No suite, gate or site build was run.
- Sources checked: the epic file and `tickets.toml`; the story file of 74.6 (in part); plan 74.6 and each other plan's review section and open entries; the ledger rows of this epic; `capabilities-pyforge-herald.md` (the sections of the seven capabilities, by search; CAP-66's run text read); `archive-v6/epics.md` § Story 74.5; `_bmad/skf/config.yaml`; the ten `published.json` files; the lane's review reports and the lead's notes.
- Not readable: the clone's history starts at the sanitized snapshot `ca9c1759` of 2026-12-20, so the commits that built these Stories were not read.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: an act a person owes is a ticket, not a paragraph.** Story 74.6 requires that a person review the run once before it lands (story file line 62), and HERALD-CAP-66 says a refresh run is reviewed once by a human and starts with the hand merge (`capabilities-pyforge-herald.md` line 274). Plan 74.6 says the hand merge was not run (line 175) and lists six readings for the reviewing person (line 161). The run landed in pull request 2564, merged on 2026-12-19, and the lead's notes of that day still list "review 74.6 refresh run" as an operator act (lines 153 and 207). No ledger row or ticket holds the review, the six readings or the left finding L3. The Story reads `done`. Proposed: an operator act a requirement names gets its own `hitl` ticket or ledger row, and the Story does not reach `done` while it is open.
2. **Automated check: a plan at `done` carries its final review verdict.** Plan 74.6 ends at CHANGES and the fix round (line 192). The re-review's PASS is in a session file only, and no line says who marked the Story `done`. Proposed: `story-status-check` reports a `done` plan with no passing verdict in it.
3. **Automated check: a current output that names a retired skill.** `presentations/pyforge-marshal/src/marp/pyforge-marshal-executive-summary-2026-09-15.md:66` and `src/slides/fragments/11-one-method-its-modules.html` still present `bmad-build-auto` as current. The wording test's retired names are a fixed list (story file line 136) and the currency check does not report it. Proposed: both read the estate's retired-skill names.
4. **Planning: a criterion on a generated file is read against the generator's configuration.** Story 74.5 requires the `SKF` block of `AGENTS.md` to give the skill's root under `.agents/skills/` (`archive-v6/epics.md` line 3797). Skill Forge writes `.claude/skills/` by configuration (`_bmad/skf/config.yaml:27`), so the export could not meet it. The lead read the criterion as holding (plan 74.5, lines 159 to 161), and `AGENTS.md:162` still reads `.claude/skills/pyforge-herald/`. Proposed: the operator rules config or criterion, and the product owner checks a criterion on generated output against its generator when the Story is minted.
5. **Automated check: the lane's bar runs the tests that read a changed script.** Story 74.3 removed an import and a test in `tests/scripts/` failed; the review found it (plan 74.3, its review section). Plan 74.6 then found three reds in steward's trigger-map test on a herald test, on its base (line 180). Proposed: a lane that changes a root script or adds a test that reads the repository runs `tests/scripts` and the cross-station ratchets.
6. **Reviewer guidance: a count is never pinned from the thing it counts.** A review's mutant survived because herald's list of checked files was not pinned, and the next pin was derived from the same tuple (plan 74.2, its review section; DW-herald-74-2-3, fixed by Story 75.3). Proposed: one line in the review brief.

No line of `AGENTS.md` other than the root in item 4 was found stale by this epic's work.

## Optional code follow-ups

- The scribe deck's sources cite two paths the tree does not hold, and its verb list is stale.
- Four ledger rows of this epic stay open, all `low` and each with a written reason (ledger lines 2129, 2165, 2189 and 2201). No `medium` or higher row is open.

## Verdict

`accepted-with-open-items`. Every Story is `done`; the eleven requirement copies in the epic file equal the initiative ticket's lines; no `(unbuilt; Story 74.n)` tag is left on the initiative ticket; the tests the entries name exist. Story 74.7's operator skill-check is answered: ruling (dd) records that its validation half passed (`docs/dreams/pyforge-steward.md` lines 12814 and 12815).

What a closure check has to weigh, the first above the rest:

1. **HERALD-CAP-66 for the run of 74.6:** no record of the one human review, and the hand merge was not run. The capability's mechanisms exist, which is why this file does not read `rejected`. If the closure check reads the two acts as part of "HERALD-CAP-66 holds", the verdict is `rejected` until the operator does them or waives them. The operator's word is needed either way.
2. Ruling (bi) leaves republishing the ten posters to the operator once the currency check reads `current`. Each poster's `sha256` in `published.json` differs from its source today, and the check reads `drifted`.
3. Story 74.5's root criterion is unmet, accepted by the lead under a standing word and not by the operator (item 4).
4. HERALD-CAP-46 and HERALD-CAP-60 (the dossier's counts and the fleet board) rest on the plans' and reviewers' runs; I ran neither the tests nor the site build.

## Assumptions

- The scope is the epic alone; Epic 75's triage of this epic's ledger rows was read as a source.
- The review reports and the lead's notes are session files and may not outlive a cleanup, so what this file takes from them is restated here.
- The posters' state was judged from `published.json`; nothing was fetched from claude.ai.
- The currency check is advisory and was run once, read-only, as evidence.
