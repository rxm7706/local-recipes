---
epic: epic-the-fold-script-writes-a-new-capability-s-id-map
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: steward Epic 167, the fold script writes a new capability's id-map row

## Epic summary

- Tickets: one Story, 167.1, `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket. The Story has a plan and no Story file (`file: null`).
- Criteria: declared, the epic file's `## Requirements` (`STEWRD-CAP-201`) and `## Done when` (`epic-the-fold-script-writes-a-new-capability-s-id-map.md:30-34`).
- Sources checked: the epic file, `tickets/tickets.toml` and the plan; `scripts/bmad_v7_fold.py`; `test_bmad_v7_fold.py` (names and positions); `docs/foundry/capability-id-map.yaml` and `capability-ledger.yaml`; `docs/how-to/one-chain-station-ops.md`; steward's `.memlog.md` and `deferred-work-ledger.md`. The epic has no `.memlog.md`.
- Commits: the commits the plan cites for the build (for example `e22f0eb7ea`, `3d9f1d5542`) are not in this repository, whose history starts at the reset snapshot `ca9c1759` of 2026-12-20.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a `done` plan can hold no review record at all.** 167.1's plan says it was handed to review at `in-review` (`:101-102`). It has no review section, finding or verdict, and I found none in steward's memlog, the Dream or the team memory. Proposed: `tickets.py mark ... done` refuses a plan with no `## Review` section that states the verdict.
2. **Brief: a migration that becomes a file's only writer ships the way to add to it.** The fold left `bmad_v7_fold.py` as the only writer of the id map, the session hook refused a hand edit, and the script wrote rows only from unfolded Specs. Two Doctor capabilities could not land until this Story (the plan's Intent). Proposed: the plan of a conversion or fold states how the next item is added.
3. **Tool economy: a new capability's side files are found one red gate at a time.** The live gates asked for an `oracle-map.md` row, a regenerated `test-architecture.md` and a regenerated roadmap (the plan, `:144-146`); Story 169.1 met a like list the next day. Proposed: one steward task that writes every file a new capability and Story need, or a check that names them all at once.
4. **Automated check: a correction was removed from the memlog to keep a test green.** Scribe's behind-its-memlog test refused a companion-only correction entry, and the branch dropped it (the plan, `:147-149`). Proposed: that test ignores an entry marked as bookkeeping.
5. **Navigation: the epic's description points at a folder that moved.** It cites `.claude/memory/feedback/a-fix-forward-story-joins-its-done-epic.md` (`:16`); the file is under `.agents/memory/feedback/`. Proposed: `bmad-agent-po` re-points it when the epic closes.

The epic file has no `status:` key although its Story is `done`. Steward Epic 171's retrospective (item 2) already proposes the check.

## Optional code follow-ups

None.

## Verdict

`accepted-with-open-items`. `## Done when` holds: Story 167.1 is `done`, and `STEWRD-CAP-201` is borne out by what I read at `dab3ff93`. Its id-map row is at `capability-id-map.yaml:2011` and its ledger row at `capability-ledger.yaml:6573`; the writer is `append_rows` (`scripts/bmad_v7_fold.py:1257`), its cases start at `test_bmad_v7_fold.py:1735`, and the how-to names the command (`one-chain-station-ops.md:51`). Measured on 2026-12-24, all 1,001 capability lines of the nine initiative tickets are named in the id map, those minted since the fold included.

What a closure check has to weigh:

- No review of the Story is recorded (item 1), and the implementer's plan is the only account of the build.
- The plan says the capability's ledger row was set to `B-only` (`:122`); it reads `rebuild`, `planned`, with a note citing rule 10 of `modes.md`, which is what that rule says for a built capability. The plan's line was not updated.
- Not re-run here: the fold tests, both steward suites and `pyforge steward cutover plan --check` (the plan records exit 0 for each).

The epic's requirement line matches the initiative ticket's (`initiative-pyforge-steward.md:330`). Open deferred rows that name the epic: none found.

## Assumptions

- The scope is this epic alone.
- The id-map measurement is a name lookup of each capability line's id, not the cutover check.
- No gate and no suite ran.
