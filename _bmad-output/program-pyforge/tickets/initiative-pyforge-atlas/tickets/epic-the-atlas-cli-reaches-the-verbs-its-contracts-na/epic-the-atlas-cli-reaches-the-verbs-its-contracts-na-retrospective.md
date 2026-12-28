---
epic: epic-the-atlas-cli-reaches-the-verbs-its-contracts-na
date: 2026-12-27
verdict: accepted
criteria: declared
headless: true
---

# Epic 33 retrospective

## Epic summary

`tickets.py status` on the epic folder: 33.1 `done`, 33.2 `done`, 33.3 `done`; no `pending_tickets`, no problem reported.
Covers ATLAS-CAP-9, ATLAS-CAP-74 and ATLAS-REQ-83. Sources checked: the three Stories' plans and 33.3's result file (its
`## Verification & AC Proof` and two `## Review` blocks), commits `3d58bbb9e`, `d4385a9f3`, `b5f4a831b` and `78fbdab91`, and
the initiative's `.memlog.md` entries of 2026-12-27.

## Environment improvements (proposed, ranked)

1. **Automated check: a station's process launch.** 33.3's first cut ran its re-run child with `subprocess.run`; only
   pyforge-core's `tests/meta/test_process_sole_ownership.py` reds that, and the Story's Suites row ran atlas's suites alone
   (33.3 result, Review 1, the high row; fixed in `b5f4a831b`). Proposed: a ruff `banned-api` entry for `subprocess` in each
   station package's config, allowing `pyforge.core.process`, so the station's own lint catches it.
2. **Automated check: a Story's covers inside its epic's.** Story 33.3 was minted under Epic 33 with the epic's covers left at
   ATLAS-CAP-9, and marshal's Story 71.2 the same way under Epic 71 (the two `.memlog.md` decisions of 2026-12-27 widening
   them). ticket-trace caught marshal's, not atlas's. Proposed: `tickets.py status` reports a Story id that its epic's
   covers do not hold.
3. **Automated check at mint: spec-lint.** ATLAS-REQ-83 was minted at 33 words and reached `detectors-ci` before spec-lint
   read it (the atlas `.memlog.md` decision of 2026-12-27 shortening it). Proposed: the PO mint flow runs spec-lint on the
   initiative ticket before it writes the memlog decision.
4. **No change: the stale cheat sheet.** `docs/reference/station-cheat-sheet.md` was stale at `3d58bbb9e` (33.3 result,
   Review 1); `docs-currency` already reds it, so a new rule would duplicate the check.

## Optional code follow-ups

- None for `bmad-agent-dev`.

## Verdict

Accepted. ATLAS-CAP-9's verbs are reachable from any directory (33.1, 33.2), and ATLAS-CAP-74 and ATLAS-REQ-83 hold: atlas
installs as its front alone with the engine the extra `kedro` (33.3 result, its acceptance rows and two reviews).

## Assumptions

- Headless: nothing above is applied; each proposal waits for the operator or a Story of its own.
