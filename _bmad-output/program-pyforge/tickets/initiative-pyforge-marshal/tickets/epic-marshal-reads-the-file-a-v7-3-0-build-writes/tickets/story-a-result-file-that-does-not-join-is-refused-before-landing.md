---
id: 8
type: story
title: "a result file that does not join is refused before landing"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-CAP-317, MARSHL-REQ-273, MARSHL-REQ-274, MARSHL-REQ-275]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # marshal launch, verification and landing; no command or option is added
context: ["docs/dreams/pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md", "AGENTS.md"]
surface: ["src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-marshal/tests/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml", "scripts/.spec-surface-baseline.json"]
---

# a result file that does not join is refused before landing

## Description

A 7.3 result file joins its Story only when `ticket` is the entry id or the leaf-file stem. Scribe Story 71.1 finished at `built`, verification passed, and landing refused with `MRS-DISP-072` because `ticket` was `scribe:71.1`. The Story reference `71.1` does not join either. Marshal names the entry id in the launch prompt, and verification and landing refuse a result that does not join.

A dispatch that looks finished and then cannot land is medium risk.

## Requirements

- **MARSHL-REQ-273 — launch id:** WHEN marshal launches a Story build, the launch prompt shall name that Story's entry id as the result file's `ticket` value.
- **MARSHL-REQ-274 — verify refuse:** WHEN a Story's result file does not join that Story, marshal's verification shall refuse the build.
- **MARSHL-REQ-275 — land refuse:** WHEN a Story's result file does not join that Story, marshal's landing shall refuse and name the `ticket` value `tickets.py` skipped.
- **MARSHL-CAP-317 — still joins:** WHEN a Story's result `ticket` is the entry id or the leaf-file stem, marshal shall verify and land that Story as it does now.
- **MARSHL-REQ-274 — skipped problem:** IF `tickets.py status` lists a skipped result file for the Story, THEN marshal's verification shall not report the build verified.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`, and the join rule that a result joins by entry id or leaf-file stem.
- Not in this Story: joining a Story reference such as `71.1`; recovering the hold-landing dispatches of 2026-12-29.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MARSHL-REQ-273 | a ticketed dispatch launch | the prompt names the entry id from `tickets.py find` | unit test of the launch prompt |
| MARSHL-REQ-274 | a result whose `ticket` is `scribe:71.1` or `71.1` | verification refuses the build | unit test that fails on the code as it stood |
| MARSHL-REQ-275 | landing that same result | landing refuses, names that `ticket` value, and opens no pull request | unit test that fails on the code as it stood |
| MARSHL-CAP-317 | a result whose `ticket` is the entry id or the leaf-file stem | the result still joins, and verification and landing proceed as now | unit test |
| MARSHL-REQ-274 skipped | `tickets.py status` lists the skipped result | verification does not report verified | unit test |

Verify: a test whose result `ticket` is a Story reference or a station-qualified key fails while verification still passes and landing says no plan joins, and passes after when verification refuses and landing names that `ticket` value; a result whose `ticket` is the entry id or the leaf-file stem still joins; marshal's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-317
- dream — docs/dreams/pyforge-marshal.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md, Currency reconciliation — 2026-12-29 (MARSHL-CAP-317)

## Notes

- Decision: 2026-12-29 — Operator: "we need to diagnose the issue and fix it too permanently - we cant be planning done, and then fail while implementing"
- Decision: 2026-12-29 — Operator approved Story 142.8 wording.
- Decision: 2026-12-29 — Story 142.8 joins done Epic 142 as a fix-forward Story.
