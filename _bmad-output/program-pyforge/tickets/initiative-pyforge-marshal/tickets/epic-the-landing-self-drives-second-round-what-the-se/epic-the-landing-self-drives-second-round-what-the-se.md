---
type: epic
title: "The landing self-drives, second round — what the second autonomous drain still needed a human for (spec-pyforge-marshal CAP-249..256)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-249, MARSHL-CAP-250, MARSHL-CAP-251, MARSHL-CAP-252, MARSHL-CAP-253, MARSHL-CAP-254, MARSHL-CAP-255, MARSHL-CAP-256, MARSHL-CAP-257, MARSHL-CAP-258, MARSHL-CAP-259, MARSHL-CAP-260, MARSHL-REQ-201, MARSHL-REQ-202, MARSHL-REQ-205, MARSHL-REQ-207, MARSHL-REQ-208]
sources: []
companions: []
after: []
status: done
risk: low
---

# The landing self-drives, second round — what the second autonomous drain still needed a human for (spec-pyforge-marshal MARSHL-CAP-249..256)

## Description

Minted 2026-09-19 from the station Dream's "2026-09-18 (later)" Realization-log entry (`docs/dreams/pyforge-marshal.md`,
Dream-append-first per `one-chain-per-station`). With Epic 50 draining under its own fixes, doctor 27.1–27.5, herald
24.1–24.3 and marshal 50.1–50.5 all landed themselves the same day — 17 `marshal factory dispatch` landings on
claude/sonnet — and the next set of human acts is different in kind from the first: a green branch suite that was not a
green merge (50.4 vs doctor 27.5, hand-composed `1a5895317f`), a landing record written into the worktree's Tier-3 twin
that finalize never saw (50.4, promoted by hand in #1488), an operator `git pull` before every campaign cycle, a `blocked`
session landed as `done` (doctor 27.3, PR #1476), a silent MRS-DISP-043, a `marshal watch` reading August's paused loop,
and a mint branch that poisoned a key (`doctor/27-4-mint`, PR #1477). Each story below closes one of them, measured on
the run journals and PRs named in the Dream entry, plus the two banner-parser deferrals 50.5's own review raised
(DW-FU-50-5, DW-FU-50-6 severity high). **Epics 48 and 49 remain reserved holes** (steward's `Story 48.N:` / `Story 49.N:`
subjects, renumber-never-exclude). The eighth human act — `pyforge-core-test` has no CI lane — is `spec-pyforge-core`
MARSHL-CAP-8/MARSHL-CAP-9 and is Epic 52, not re-implemented here.
**HARD boundaries:** the supervisor still observes from outside and never trusts self-report; git stays the sole authority
for merged facts (marshal materialises the merge-tree, never performs the merge); one harness seam; no new gate and no
second verdict owner; the primary checkout is moved only when it is a clean `main`.
**Serial dispatch order (surface-overlap matrix, `cli/dispatch.py` and `dispatch_land.py` are the hubs):**
51.8 → 51.2 → 51.3 (landed hollow; re-minted as 51.9) → 51.6 → 51.9 → 51.1 → 51.4 → 51.5 → 51.7; schedule 51.6 after Epic 52's Story 52.1 has merged (both touch `cli/watch.py` — a merge-order note, not a `Deps:` entry, so `forward-dependency` stays green).

**Closed 2026-09-20.** Thirteen stories minted (51.1–51.13; 51.3 landed hollow and was re-minted as 51.9), all `done`: 51.1–51.9 from the 2026-09-18 (later) entry; 51.10–51.13 from the 2026-09-20 (night) entry, found while draining. Every story landed through `marshal factory dispatch` except 51.10/51.12/51.13 (hand-driven the same night, operator ruling 00:40Z). Residue carried forward, not left behind: `DW-FU-50-4` stays open (51.7's amendment no longer claims it); the retro (`epic-51-retrospective`) is owed.

## Outcome

Minted 2026-09-19 from the station Dream's "2026-09-18 (later)" Realization-log entry (`docs/dreams/pyforge-marshal.md`, Dream-append-first per `one-chain-per-station`).

## Requirements

- MARSHL-CAP-249: verification sees the merge result
- MARSHL-CAP-250: the landing record follows the session's write, not the primary's directory
- MARSHL-CAP-251: the campaign reads the ledger it just promoted
- MARSHL-CAP-252: a blocked or hollow outcome never lands
- MARSHL-CAP-253: MRS-DISP-043 speaks for an uncatalogued model
- MARSHL-CAP-254: `marshal watch` follows the engine that is actually driving the station
- MARSHL-CAP-255: landing evidence is intent-scoped, not just station-scoped
- MARSHL-CAP-256: the banner-skip family is complete
- MARSHL-CAP-257: the watch's marshal-status probe is executable and proven against the real interpreter
- MARSHL-CAP-258: a session that halts blocked with its verdict uncommitted is a blocked outcome, not an operator stop
- MARSHL-CAP-259: a dispatch-only checkout still has fleet rows
- MARSHL-CAP-260: the watch reads the dispatch verdict in the supervisor's own vocabulary
- MARSHL-REQ-201 (FR-201): `dispatch land` shall materialise the merge result with `git merge-tree --write-tree origin/main <head>`, so verification sees it ← MARSHL-CAP-249
- MARSHL-REQ-202 (FR-202): `dispatch_land_finalize` shall read the dispatch worktree's `implementation-artifacts/` as a discovery source for the landing record ← MARSHL-CAP-250
- MARSHL-REQ-205 (FR-205): The fails-safe guard `MRS-DISP-043` shall fire for a model that is catalogued under no provider ← MARSHL-CAP-253
- MARSHL-REQ-207 (FR-207): Only the landing-evidence shapes that marshal mints for a landing shall mark a key merged ← MARSHL-CAP-255
- MARSHL-REQ-208 (FR-208): The banner-skip family, including both copies of `_skip_leading_banner`, shall tolerate leading whitespace and a BOM ← MARSHL-CAP-256

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-249, MARSHL-CAP-250, MARSHL-CAP-251, MARSHL-CAP-252, MARSHL-CAP-253, MARSHL-CAP-254, MARSHL-CAP-255, MARSHL-CAP-256, MARSHL-CAP-257, MARSHL-CAP-258, MARSHL-CAP-259, MARSHL-CAP-260 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 51` (ledger key `epic-51`: done).
