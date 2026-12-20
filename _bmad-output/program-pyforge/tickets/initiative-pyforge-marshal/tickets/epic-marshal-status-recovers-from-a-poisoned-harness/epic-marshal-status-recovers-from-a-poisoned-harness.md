---
type: epic
title: "`marshal status` recovers from a poisoned harness run id (spec-marshal-status-harness-run-id-poisoning CAP-1..2)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-171, MARSHL-CAP-172]
sources: []
companions: []
after: []
status: done
risk: low
---

# `marshal status` recovers from a poisoned harness run id (spec-marshal-status-harness-run-id-poisoning CAP-1..2)

## Description

**Retroactive.** Both CAPs shipped by direct commit `e7039b9ee6` (2026-08-15) with no story
written, and both carry dated `verified:` lines from the 2026-09-11 sweep. This epic
documents what already exists; no new implementation. **This is a defect fix, not a
capability** — the commit subject is literally "fix status permanently blinding to a healthy
run after a launch poll timeout", and the Spec's own decomposition note records the
judgement: *"like its sibling Spec, no `epics.md` story owns it — but the code is live and
covered, so the value is `shipped`, not `ready`."*

## Outcome

Retroactive.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 39` (ledger key `epic-39`: done).
