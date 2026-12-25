---
epic: epic-the-charter-s-constants-have-one-home
date: '2026-12-24'
verdict: rejected
criteria: declared
headless: true
---

# Retrospective: guild Epic 1, the Charter's constants have one home

## Epic summary

- Tickets: one entry, 1.1 (doctor Story 21.4), `done` (`tickets.py status` on the epic folder: total 1, done 1). No `built` row and no pending ticket. The epic file carries no `status` key.
- Criteria: declared, the epic file's `## Outcome`, `## Requirements` (GLDCHR-CAP-3) and `## Done when`. The requirement line is the same as the initiative ticket's line 42.
- Sources checked: the epic file, `tickets.toml` and the entry's plan; doctor Story 21.4's plan with its review log; `capabilities-pyforge-guild.md` § GLDCHR-CAP-3; `initiative-pyforge-guild.md` lines 42 and 75; `docs/governance/guild-roster.json`; the station-list code named below; steward Story 166.4's plan, which wrote this epic; the deferred-work ledgers.
- No epic `.memlog.md` exists. The clone's history starts at `ca9c1759` (a snapshot of 2026-12-20), so no commit that built the Story can be read.

What the work showed: the one entry covers one reader. Doctor Story 21.4 derived `CONSTITUTIVE` in `chain.py` from the roster, and its review of 2026-09-10 recorded four findings, none patched. The capability asks for every reader. Its success text says the roster is the sole declaration and a hardcoded copy of `stations` anywhere "is a finding on sight". The station list is still typed by hand in at least these places:

| Copy | Compared with the roster by a test |
| --- | --- |
| `src/shared/packages/pyforge-core/src/pyforge/core/roster.py:25` | yes, `test_roster_matches_the_guild_roster.py:30-32` |
| `scripts/coverage_gate.py:48` | none found |
| `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py:422` | no; `test_dispatch_verification_live_tree.py:1632-1644` compares it with `coverage_gate.py` |
| `src/shared/packages/django-pyforge/src/django_pyforge/events/constants.py:90` | none found |
| `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_budget.py:26` | none found |
| `src/shared/packages/pyforge-steward/src/pyforge/steward/frames.py:64` | none found |
| `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py:57` (the file imports core's list at line 51) | none found |
| `scripts/worktree_sweep.py:120` | none found |

The one-time move tools `scripts/bmad_v7_fold.py`, `bmad_v7_convert.py` and `bmad_v7_verify.py` each hold one more. Core's copy is a recorded design (its docstring: in-process code has no path to the JSON file). I found no decision that accepts the others.

Two further gaps in the same place:

- Doctor reads the stations partly from core's copy and not from the roster (`chain.py:61`, `one_chain.py:72`), where the Outcome says doctor reads each value from the roster.
- `_CONSTITUTIVE_FALLBACK` (`chain.py:112`) holds `pyforge-charter` alone. The roster's `guild_dreams` holds four slugs (`guild-roster.json:46-51`). With the roster unreadable, doctor would report the other three guild Dreams as needing a station. The plan of 21.4 said the fallback must stay aligned if the roster value ever changes. It was not.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a literal copy of a roster list.** No detector I found reports one, so the capability's "finding on sight" has no finder. Proposed: a check that reads tracked Python with `ast` and reds a literal whose string members equal a roster list, with a short named allow-list (core's copy, the finished move tools).
2. **Automated check: a fallback equals the value it falls back from.** Proposed: one test that `_CONSTITUTIVE_FALLBACK` equals the roster's `guild_dreams`, or the fallback goes and an unreadable roster reports cannot-evaluate.
3. **Automated check: a cover is judged by name only.** `test_guild_covers_name_enforcing_work.py` checks that an entry names a station Story and cites that Story's done plan. It does not run or read the mechanism. Proposed: each guild entry's `verify` names the command that proves the capability, and closing an epic runs it.
4. **Planning guidance: one entry for an "every reader" capability.** The evidence table in steward 166.4's plan covered this line from one Story. Proposed: the product owner's flow asks, for a line with "every", which check holds it for readers added later.
5. **Automated check: a container with done tickets and no `status`.** `.claude/skills/bmad-agent-po/references/board.md:57` says `status` is absent only until the first ticket starts. All four guild epic files lack it. Proposed: `story-status-check` reports it.

## Optional code follow-ups

- Point the seven hand copies at `pyforge.core.roster.STATIONS`, or at the roster file where the code is repo-rooted.
- Align or remove `_CONSTITUTIVE_FALLBACK`.

## Verdict

`rejected`. The two `## Done when` lines hold: the entry names doctor Story 21.4 and cites its done plan, and `cover_problems` from the steward test returned an empty list on this tree. The declared requirement and the Outcome do not hold, for the copies above, and I found no human decision that accepts them.

A closure check will have to weigh:

- Whether this epic closes on its `Done when` alone, as a record of a cover, or on GLDCHR-CAP-3 as written. The operator's ruling of 2026-12-24 closes epics whose Stories all read done; the override is the operator's, with the copies in view.
- The initiative ticket's line 75, which says a hardcoded copy is a finding on sight.
- No open deferred row of medium or higher severity names this epic, and I found none that tracks the copies. If the epic closes, the gap has no owner until a row or a Story is written.
- No requirement copy differs from the initiative ticket.
- Steward 166.4's plan, which wrote this epic and its entry, has no `## Review` section. It mentions one review finding (L3).

## Assumptions

- The scope is the epic alone.
- The strict reading of the retrospective skill was taken: a declared requirement is judged, not only `Done when`.
- The list of copies comes from text searches for one-line and tuple or set literals. A copy written another way would be missed, so the list is a floor.
- I called `cover_problems` directly in Python, with bytecode writing off. No gate and no suite was run.

## Since this retrospective (2026-12-24)

The copies this retrospective rejects the epic for were taken up in doctor's Epic 89: Stories 89.1 and 89.5, recorded here as entries 1.2 and 1.3, and bug 89.7. A later closure check, by a session that had written neither this file nor the work, gave CLOSE, SCOPE TO CONFIRM, and the operator closed the epic on 2026-12-24 with "Close all 13".
