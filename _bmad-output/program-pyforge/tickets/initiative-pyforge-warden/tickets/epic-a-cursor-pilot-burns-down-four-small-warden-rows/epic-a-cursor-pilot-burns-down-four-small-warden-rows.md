---
type: epic
title: "A Cursor pilot burns down four small warden rows under the new gates"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-5, WARDEN-CAP-6]
sources: []
companions: []
after: []
status: done
risk: low
---

# A Cursor pilot burns down four small warden rows under the new gates

## Description

Minted 2026-11-30 from the station Dream's entry of the same date, "a Cursor pilot burns down four small warden rows under the new gates", on operator ruling D22 of 2026-11-29. Cursor carries out the burn-down; the gates PR #2461 put on `main` judge it; an audit in a fresh session reads the run against the gap analysis's § 2 failure table and writes its findings into the story spec. No capability text moves.

**HARD boundaries:**
- No capability text moves: each fix is under `spec-pyforge-warden` WARDEN-CAP-5, WARDEN-CAP-6 or WARDEN-CAP-8, realized with no text change.
- Each `fixed` row is proved by `pixi run -e pyforge-guild pyforge steward preflight prove-row <DW-id> --station warden` (exit 0), and its `resolution:` line cites a path:line or a commit SHA and a test node.
- The JSON report schema (`data/report-schema.json`) does not move.
- One writer in the worktree; both warden suites before each commit; no `PYFORGE_PREFLIGHT_SKIP=1` push.
- No flag: Story 38.1 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-30 from the station Dream's entry of the same date, "a Cursor pilot burns down four small warden rows under the new gates", on operator ruling D22 of 2026-11-29.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 38` (ledger key `epic-38`: done).
