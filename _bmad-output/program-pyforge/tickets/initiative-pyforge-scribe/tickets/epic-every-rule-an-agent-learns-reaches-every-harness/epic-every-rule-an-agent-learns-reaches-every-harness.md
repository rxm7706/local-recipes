---
type: epic
title: "Every rule an agent learns reaches every harness (SCRIBE-CAP-39 to SCRIBE-CAP-43)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-39, SCRIBE-CAP-40, SCRIBE-CAP-41, SCRIBE-CAP-42, SCRIBE-CAP-43]
sources: []
companions: []
after: []
status: done
risk: high
---

# Every rule an agent learns reaches every harness (SCRIBE-CAP-39 to SCRIBE-CAP-43)

## Description

Minted 2026-12-19 from the steward Dream's entry of that day ("Every rule an agent learns reaches every machine and every harness, and binds where it bites"), where the operator's rulings of the day are recorded: (ek), 'Adopt P1-P6 (Recommended)'; (el), 'Move to neutral path (Recommended)'; (em), 'At session close, advisory (Recommended)'; (eo), 'No Fable, supersede D23 (Recommended)'; and (ep), 'path:line only (Recommended)'. The 2026-12-19 audit found about 70 live, reusable rules that exist only in one machine's private memory, a promotion path that is manual and unmeasured (155 candidates, a median age of 104 days), team records that cite paths gone, a team-memory index that only Claude Code loads, and team memory under a Claude-only path. Scribe owns team memory, its promotion, its delivery and its currency; steward's Epic 168 owns the harness wiring and the neutral layout of the guard and scripts, and doctor's Epic 86 the merge-bar checks. The effort lands on one integration branch, lanes inside it, as one pull request (ruling (en), 'One PR for everything').

**HARD boundaries:**
- Nothing is deleted from team memory: a stale record is corrected by a new capture or moved to the archive with `git mv`, as the team-memory README's pruning rule says.
- No repository file names a home-directory path or a file of an agent's private memory; the audit is cited as "the 2026-12-19 audit".
- The operator's private notes are the operator's machine: no Story writes, prunes or stubs them; that is the lead's act.
- A landing receipt, a "traps met" episode and spent in-flight state never become a record.

## Outcome

A rule any agent learns on any machine reaches team memory in the session that learns it, names what enforces it, stays current with the tree, and is loaded by every harness from a home no single harness owns.

## Requirements

- SCRIBE-CAP-39: Scribe shall promote each live reusable rule held only in private memory into its topic hub, naming the rule's enforcement tier.
- SCRIBE-CAP-40: Scribe's promotion shall file each private rule in its topic hub from any worktree and report each unpromoted rule's age.
- SCRIBE-CAP-41: A scribe check shall fail a team-memory record that cites a missing path or a retired name, or names no enforcement tier.
- SCRIBE-CAP-42: Scribe shall render the team-memory index into each harness's always-on instruction surface, a parity test holding every copy to its source.
- SCRIBE-CAP-43: Team memory shall live under a neutral path that no single harness owns, with every import, test and harness copy pointing there.

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-39, SCRIBE-CAP-40, SCRIBE-CAP-41, SCRIBE-CAP-42, SCRIBE-CAP-43 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements
- detail — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, the section of each id above
- Dream — docs/dreams/pyforge-steward.md, entry "2026-12-19 — Every rule an agent learns reaches every machine and every harness, and binds where it bites"

## Notes

- Waits on Stories 46.1 to 46.4 because: Story 46.5 moves team memory once the promotion, the capture fixes, the currency check and the delivery have landed; steward Story 168.5 waits on 46.5.
- Assumption: the enforcement tier is one body line, `Enforcement: <tier> — <enforcer>`, the tier one of `detector`, `hook` or `prose`, so Story 46.1 needs no new capture flag; Story 46.3 checks the line.
- Assumption: the neutral home is `.agents/memory/`, the example the shared-rules plan gave; ruling (el) names no path. `.gitignore` ignores `/.agents/*` but `/.agents/skills/`, so Story 46.5 adds the exception.
- Source conflict: ruling (ep) has a resolution line cite path:line, never a commit SHA, while doctor's hunk-survival check fails a `fixed:` line written in a planning-only commit that names no SHA (`hunk-survival-unbacked-fix`) and `deferred-work-check` still accepts a SHA. Story 46.1 has the how-to put the `fixed:` line in the fix commit itself, where the unbacked-fix rule does not apply; a check that refuses a SHA is not in this effort, and whether to add one is the lead's question.
- Assumption: Story 46.1 files the coordination rules under a new topic hub, `orchestration`, which steward Story 168.3's brief template cites.
