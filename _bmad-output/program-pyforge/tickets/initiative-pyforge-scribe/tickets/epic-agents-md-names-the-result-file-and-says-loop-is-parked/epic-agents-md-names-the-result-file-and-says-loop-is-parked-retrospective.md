---
epic: epic-agents-md-names-the-result-file-and-says-loop-is-parked
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: scribe Epic 49, `AGENTS.md` names the result file and says `loop` is parked

## Epic summary

- Tickets: one Story, 49.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (SCRIBE-REQ-29, SCRIBE-CAP-27), `## Done when` and `## Boundaries`.
- Commits: `12ff0cb1` to `d8f99a16`, with `20023342` marking the Story done; `12ff0cb1`, `d9f55b8e` and `d8f99a16` are ancestors of `1158e2b1` (pull request 20). The first review failed the Story and the second passed it.
- Sources checked: the epic file and its memlog; `tickets.toml`; the Story file and its result file with `## Review`; both untracked review reports; the two Dream entries of 2026-12-24 that carry the rulings; the initiative's requirement lines and deferred-work ledger; `AGENTS.md`.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Planner rule: a `verify` line that asks for "a search finds no line" names the search.** The first proof searched for the two words "only status" and recorded that no line said a plan holds a Story's only status. The review searched for a status being a plan's and found seven live lines (result file lines 28 to 32). The surfaces the fix round searched leave out `_bmad-output/` (result file lines 34 and 35), so the covered capability's own companion was not searched (first item under Verdict). Proposed: the line carries the command, and the surfaces it runs over, when the Story is minted, and they include the companion of each covered capability.
2. **Reviewer guidance: a question about rewording a rule lists the rules that point at it.** The first ruling covered two lines. The reworded item 2 pointed at behavioural guideline 6, which still named the plan alone, so the operator was asked a second time (result file lines 146 to 156).
3. **Automated check: a prose guard says which wordings it fails.** The second review's probe returned no finding for "A Story's plan holds its status." (result file line 232). The comment at line 2983 of `test_instruction_surface_parity.py` still says no live instruction line says a status is the plan's alone without naming the result file. No test holds the how-to or explanation pages to the status rule (result file lines 68 to 70). Proposed: the comment names the listed wordings and pages.
4. **Automated check: a BMAD upgrade that renames what a build writes lists the text that names the old file.** Since v7.3.0 a build of a Story with no plan writes a result file. `AGENTS.md` still named the plan alone (scribe's Dream entry), and so did several pages and two package READMEs (result file lines 43 to 52). Doctor Epic 88 had the same cause in code. Proposed: the upgrade's rehearsal searches instructions, pages and readers for the old name.
5. **Tool economy: a brief's check command is the pixi task.** The brief gave `python -m pyforge.doctor.sources governance-currency`, which exits 2 because that command has no such source (result file lines 216 and 217).

## Optional code follow-ups

- `.agents/memory/feedback/a-fix-forward-story-joins-its-done-epic.md:12` still says to "write its plan"; the second review noted it.
- `AGENTS.md:27`, a line of the `bmad:context` block, names only a plan. No ruling covered it (result file line 174); `bmad-project-context` owns the block.
- Two of the second review's minor findings no longer hold on the tree: `pyforge-marshal/README.md:44` lists `factory loop` as parked, and the on-trigger page names the result file as a source of record (`47a8a443`).

## Verdict

`accepted-with-open-items`.

- `Done when` 1, Story 49.1 done: holds.
- `Done when` 2, items 2 and 3: holds, read at `AGENTS.md` lines 8 and 9 in this run.
- `Done when` 3, the parity module passes and `governance-currency` exits 0: rests on the result file (`296 passed`, exit 0, lines 204 and 214) and on the second review's own run of the module. Not rerun here. `AGENTS.md` has changed since (`1e0100a1`), so a closure check should run both again.

What a closure check has to weigh:

- The companion of SCRIBE-CAP-27, which this epic covers, still says `AGENTS.md` names "each plan's own `status` as the only status" (`capabilities-pyforge-scribe.md` line 121), and no commit of Story 49.1 changed that file. `AGENTS.md` item 2 and guidelines 6 and 7 now say otherwise. Proposed: `bmad-agent-po` amends it before the close.
- The same companion's success clause names `_bmad/skf/config.yaml`, which does not exist; the parity module reads `_bmad/custom/config.toml` (line 666). `372fdd39` moved it, not this epic.
- The epic's Boundaries say "No rule of the file other than the two lines changes". The Story also reworded behavioural guidelines 6 and 7, on a second operator ruling ("Reword it too (Recommended)", the steward Dream's entry "The operator rules on what the reviews and the closure checks found"). The epic file and its memlog do not record that ruling, and Scribe's initiative memlog names guideline 6 on one line, the 2026-12-06 capability entry (line 458), which predates the ruling. Proposed: a memlog line, or the Boundaries line amended, before the close.
- The Story's commits fix none of the second review's findings (result file line 239); the one on the guards is item 3 above.
- The result file records `detectors-ci` exit 1 before the second ruling and no run after it (result file lines 132 and 219).
- The epic file carries no `status` key, though its ticket reads `done`.
- The two requirement copies in the epic file read as the initiative ticket's lines do. No deferred row naming this epic was found in Scribe's ledger.

## Assumptions

- The scope is the epic alone.
- The second ruling authorizes the two extra rewordings; it was read in the steward Dream and in the result file, not heard.
- No gate or test suite was run. The review reports are untracked files; their findings are cited as the result file records them.
