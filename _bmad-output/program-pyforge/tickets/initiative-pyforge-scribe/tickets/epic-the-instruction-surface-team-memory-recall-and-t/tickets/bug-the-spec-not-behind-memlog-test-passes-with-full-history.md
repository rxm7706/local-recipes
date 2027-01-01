---
id: 13
type: bug
title: "the spec-not-behind-memlog test passes with full history"
parent: epic-the-instruction-surface-team-memory-recall-and-t
covers: [SCRIBE-CAP-35]
after: []
refined: true
hitl: false
risk: low
severity: P2
context: ["docs/dreams/pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/epic-the-instruction-surface-team-memory-recall-and-t.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
surface: ["src/shared/packages/pyforge-scribe/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/**", "docs/dreams/pyforge-scribe.md", "docs/dreams/pyforge-steward.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# the spec-not-behind-memlog test passes with full history

## Description

Scribe's `test_spec_not_behind_memlog` fails on origin/main `b7deed633` with full history. CI checks out two commits, so CI misses the failure. The steward initiative ticket is behind three memlog decisions of 2026-12-31.

## Reproduction

1. Check out origin/main `b7deed633` with full history.
2. Run `pixi run -e pyforge-scribe pytest src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`.
3. The test exits 1 and names three steward decision entries whose requirement and invariant lines have not changed.

## Cause Hypothesis

The steward initiative ticket has not followed those memlog decisions. A shallow CI clone does not see them.

## Acceptance Criteria

- **BUG-01 — full history:** WHEN the test runs with full history, it shall pass.
- **BUG-02 — live:** WHEN the live tree is judged with full history, Scribe shall report no ticket behind its memlog.
- **BUG-03 — no-change proof:** IF the test already passes with full history, THEN the implementer shall record that proof in the result file without editing this ticket.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-instruction-surface-team-memory-recall-and-t/epic-the-instruction-surface-team-memory-recall-and-t.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31
- test — src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py

## Notes

- Decision: 2026-12-31 — this bug is Wave 4 step 1b. It lands in the same PR as the other step 1 fixes.
- This planning PR follows later steward Constraints. After it lands, BUG-03 may already hold.
