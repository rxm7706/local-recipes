---
id: 8
type: story
title: "a status file that does not join is refused before landing"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-CAP-317, MARSHL-REQ-273, MARSHL-REQ-274, MARSHL-REQ-275, MARSHL-REQ-276]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # marshal launch, verification and landing; no command or option is added
context: ["docs/dreams/pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md", "AGENTS.md"]
surface: ["src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-marshal/tests/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml", "scripts/.spec-surface-baseline.json"]
---

# a status file that does not join is refused before landing

## Description

A 7.3 status file, a `-plan.md` or a `-result.md`, joins its Story only when `ticket` is the entry id or the leaf-file stem. Scribe Story 71.1 finished at `built`, verification passed, and landing refused with `MRS-DISP-072` because `ticket` was `scribe:71.1`. The Story reference `71.1` does not join either. Marshal names the entry id in the launch prompt, and verification and landing refuse a status file that does not join.

A dispatch that looks finished and then cannot land is medium risk.

## Requirements

- **MARSHL-REQ-273 — launch id:** WHEN marshal launches a Story build, the launch prompt shall name that Story's entry id as the status file's `ticket` value.
- **MARSHL-REQ-274 — verify refuse:** WHEN a Story's status file does not join that Story, marshal's verification shall refuse the build.
- **MARSHL-REQ-275 — land refuse:** WHEN a Story's status file does not join that Story, marshal's landing shall refuse to land.
- **MARSHL-REQ-276 — land name:** WHEN marshal's landing refuses an unjoined status file, marshal's landing shall name the `ticket` value `tickets.py` skipped.
- **MARSHL-CAP-317 — still joins verify:** WHEN a Story's status `ticket` is the entry id or the leaf-file stem, marshal's verification shall read that status file.
- **MARSHL-CAP-317 — still joins land:** WHEN a Story's status `ticket` is the entry id or the leaf-file stem, marshal's landing shall read that status file.
- **MARSHL-REQ-274 — skipped problem:** IF `tickets.py status` lists a skipped status file for the Story, THEN marshal's verification shall not report the build verified.

## Invariants & Boundaries

- Must not change: the join rule that a status file joins by entry id or leaf-file stem.
- Not in this Story: joining a Story reference such as `71.1`; recovering the hold-landing dispatches of 2026-12-29.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MARSHL-REQ-273 | a ticketed dispatch launch | the prompt names the entry id from `tickets.py find` | unit test of the launch prompt |
| MARSHL-REQ-274 | a `-plan.md` or `-result.md` whose `ticket` is `scribe:71.1` or `71.1` | verification refuses the build | unit test that fails on the code as it stood |
| MARSHL-REQ-275 | landing that same status file | landing refuses to land | unit test that fails on the code as it stood |
| MARSHL-REQ-276 | landing that same status file | landing names that `ticket` value | unit test that fails on the code as it stood |
| MARSHL-CAP-317 verify still joins | a `-plan.md` or `-result.md` whose `ticket` is the entry id or the leaf-file stem | marshal's verification reads that status file and does not refuse | unit test |
| MARSHL-CAP-317 land still joins | a `-plan.md` or `-result.md` whose `ticket` is the entry id or the leaf-file stem | marshal's landing reads that status file | unit test |
| MARSHL-REQ-274 skipped | `tickets.py status` lists the skipped status file | verification does not report verified | unit test |

Verify:

- MARSHL-REQ-273: a launch-prompt test asserts the prompt holds the entry id returned by `tickets.py find` for the Story under dispatch.
- MARSHL-REQ-274: a verification test red-fails on the code as it stood for a status file whose `ticket` is `scribe:71.1` or `71.1`, and passes after when verification refuses the build.
- MARSHL-REQ-275: a landing test red-fails on the code as it stood for that status file, and passes after when landing refuses to land.
- MARSHL-REQ-276: a landing test passes after when landing names the `ticket` value `tickets.py` skipped.
- MARSHL-CAP-317 verify still joins: a verification test on a status file whose `ticket` is the entry id or the leaf-file stem shows verification reads it and does not refuse.
- MARSHL-CAP-317 land still joins: a landing test on a status file whose `ticket` is the entry id or the leaf-file stem shows landing reads it.
- Marshal's two suites exit 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-317
- dream — docs/dreams/pyforge-marshal.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md, Currency reconciliation — 2026-12-29 (MARSHL-CAP-317)

## Notes

- Decision: 2026-12-29 — Operator: "we need to diagnose the issue and fix it too permanently - we cant be planning done, and then fail while implementing"
- Decision: 2026-12-29 — Operator approved Story 142.8 wording.
- Decision: 2026-12-29 — Story 142.8 joins done Epic 142 as a fix-forward Story.
- Decision: 2026-12-29, operator: 'yes to the form fixes'. REQ-275 splits; still-joins splits; architecture is in context.
- Decision: 2026-12-29, operator: 'yes from my side - you confirm and proceed - Plan-file scope waits on your yes.' Refuse checks cover a `-plan.md` or a `-result.md`. The file name keeps the minted slug.
- Paths kept for the builder: `_bmad/method/scripts/tickets.py`.
