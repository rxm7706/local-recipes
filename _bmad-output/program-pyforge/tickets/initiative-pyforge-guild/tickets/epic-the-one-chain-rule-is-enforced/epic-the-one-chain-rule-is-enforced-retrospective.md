---
epic: epic-the-one-chain-rule-is-enforced
date: '2026-12-24'
verdict: rejected
criteria: declared
headless: true
---

# Retrospective: guild Epic 4, the one-chain rule

## Epic summary

- Tickets: fourteen entries, 4.1 to 4.14, all `done` (`tickets.py trace` lists a plan for each with no missing id). No pending ticket. The epic file carries no `status` key.
- Criteria: declared, the epic file's `## Outcome`, `## Requirements` (CHNSTN-CAP-1 to 3 and 5 to 11; CAP-4 is dropped by ruling (dy)) and `## Done when`. The ten lines are the same as the initiative ticket's lines 59 to 61 and 63 to 69.
- Sources checked: the epic file, `tickets.toml`; the review and result sections of the fourteen station plans; `CHAIN-STANDARD.md`; `capabilities-pyforge-guild.md`; `one_chain.py`; the initiative tickets' frontmatter; the steward and guild memlogs; steward Story 166.4's plan; the deferred-work ledgers.
- No epic `.memlog.md` exists. The clone's history starts at `ca9c1759`; the commits the plans cite (`065f73c9b5`, `a0a7f38713`, `fcb7f234fe`) are not in it.

### What holds

- `gather_chain_sprawl` judges initiative tickets' Specs after doctor 83.3, so CAP-1, 2 and 10's lock and exemption survived the v7 move. Called on this tree it returned two `ok` exempt rows and no failure.
- `gather_fr_without_cap` returned one `ok` and six advisory title-overlap warnings. `gather_fold_complete` returned only `ok`.
- CAP-7: the steward memlog's entries of 2026-09-16 and 2026-09-17 name all eight station Specs and the standard.

### What does not

- **The chain standard describes the v6 tree** (CAP-9 and the Outcome's "the chain standard says what is true"). Its hierarchy puts each station under `_bmad-output/projects/pyforge-<s>/planning-artifacts/` with a `SPEC.md`, story specs `spec-<E>-<S>-<slug>.md` and `epics.md` (lines 65-72). Its sequence runs `bmad-spec` (line 139). Lines 200 and 298 name `scripts/bmad-switch`. None of `bmad-spec`, `scripts/bmad-switch` or `_bmad/custom/bmad-prd.toml` exists. The page says it wins over any artifact that disagrees. Its frontmatter's last update is 2026-11-11.
- **CAP-6 as written is not true.** It says each of the eight `spec-pyforge-<s>` Specs reads `ready` and stays there. Those folders exist only under `archive-v6/`, and all eight initiative tickets read `in-progress`. Entries 4.8 and 4.9 cover the line with marshal's capability markers and stale-name test; neither checks a Spec's status.
- **CAP-8's line still says "sharding live".** The mechanism was dropped with CAP-4. Steward 166.4's plan states that entries 4.6 and 4.7 do not prove that leg.
- **CAP-3's "numbered from 1 with no gaps"**: entries 4.4 and 4.5 are a re-key reader and a text restore. Neither names a check of the numbering.

### Reviews

| Entry (Story) | Review record in its plan |
| --- | --- |
| 4.1, 4.2, 4.4 (doctor 25.1 to 25.3) | none: each result was rebuilt from git on 2026-09-20, "no run record survived", and that git history is gone |
| 4.8, 4.9, 4.11 (marshal 114.1, 114.2, steward 120.3) | no review section |
| 4.3, 4.5 | one line each, the same text: independent reviews, FAIL then PASS |
| 4.6, 4.7, 4.10, 4.12, 4.13, 4.14 | reviewed |

4.1 is the only evidence for CAP-1, 2 and 10, so their mechanism has no readable review. The reviews that ran mattered: 4.6's applied thirteen arrow corrections on the operator's ruling, and 4.13's found a stale archive copy could stand in for a live Dream.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: a governance page names things that exist.** `governance-currency` does this for `AGENTS.md`. Proposed: it reads `CHAIN-STANDARD.md` too.
2. **Planning guidance: a layout move lists the pages and requirement lines it falsifies.** The v7 move retired the Specs, the sprint ledger and two skills, and CAP-6's line, CAP-8's line and the standard kept the old names. Proposed: a move's story carries a search for each retired name over the initiative tickets and governance pages as an acceptance criterion.
3. **Automated check: a cover is judged by name only.** `cover_problems` returned empty while CAP-6's covers check something else. Proposed: each guild entry's `verify` names the command that proves the covered line.
4. **Automated check: a done plan with no review record.** The same proposal as on Epic 3.
5. **Planning guidance: a history reset.** A plan whose only verification record is "see the landing commit" lost it on 2026-12-20. Proposed: a result section always records the verdict and the command, not only a SHA.

## Optional code follow-ups

- `DW-steward-164-4-9`: doctor's board reader still matches a bare `CAP-(\d+)`.

## Verdict

`rejected`. The two `## Done when` lines hold: each entry names a station Story and cites a done plan, and `cover_problems` returned an empty list. CHNSTN-CAP-6 as written and the Outcome's clause on the chain standard do not hold, and I found no human decision that accepts either.

A closure check will have to weigh:

- The chain standard against the v7 tree. It needs a rewrite or a decision that it is history.
- CAP-6, CAP-8's "sharding live" and CAP-3's numbering clause. A line change goes through `bmad-agent-po` with a memlog decision. The guild entry for CAP-6 should be judged on what it checks.
- The missing reviews of doctor 25.1 to 25.3, marshal 114.1 and 114.2 and steward 120.3.
- Open medium rows on the same mechanisms: `DW-steward-164-4-9` and `DW-marshal-114-3-1` (about 290 capabilities name no proving test). Open low: `DW-doctor-egm-2026-11-05-2` (no check of the `ready` and `shipped` markers the standard requires), `DW-doctor-egm-2026-11-05-3`, and `DW-marshal-139-15-2` and `-139-17-8` (old paths and the launcher still named).
- No requirement copy differs from the initiative ticket.

## Assumptions

- The scope is the epic alone.
- An initiative ticket's `status` was read as the v7 successor of a station Spec's status. If CAP-6 is instead retired with the Specs, that is the operator's call.
- The brief says to run no gate. I called the three `one_chain.py` gather functions and `cover_problems` directly in Python, read only, and report what they returned. No gate task and no suite was run.

## Since this retrospective (2026-12-24)

The chain standard was brought to the v7 tree in doctor Story 89.3, recorded here as an entry, and CHNSTN-CAP-6 was reworded. A later closure check, by a session that had written neither this file nor the work, gave CLOSE, SCOPE TO CONFIRM, and the operator closed the epic on 2026-12-24 with "Close all 13".
