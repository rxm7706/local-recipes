---
name: "a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu"
description: "A PR that adds a station capability carries the whole Dream-to-code chain before it merges"
metadata:
  type: feedback
---

A PR from a parallel agent that adds a station capability must carry the whole Dream-to-code chain before it merges: a dated entry on that station's Dream (docs/dreams/pyforge-<station>.md, never a new standalone Dream), the capability as a requirement line on the station's initiative ticket, written through bmad-agent-po after its memlog decision, a numbered Story under its natural epic, even a done one (the operator's ruling of 2026-10-04; doctor Story 41.5 lets the epic key reopen), the Story's plan with a surface naming paths that exist, the capability-ledger row and the id-map row the fold writes, a Surface reconcile line on the memlog of the owning initiative and of every co-governor the spec-surface detector names, and scoped stamps for exactly those initiatives (AGENTS.md, Pre-PR checklist items 5 and 6).

**Why:** found 2026-09-19 on PR #1507 and again on PR #1513 (AGENTS.md governance), when the chain was a Spec, a story spec and a ledger row; the BMAD v7 move of 2026-12-18 made it a requirement line, a Story and its plan.

**How to apply:** run detectors-ci before the PR; its chain-completeness, dream-chain and spec-surface rows judge the chain (`scripts/detectors.py`), and capability-ledger-check judges the ledger row. chain-completeness runs advisory until its count of FAIL findings is zero (operator ruling (ci) of 2026-12-17).

Enforcement: detector — chain-completeness, dream-chain, spec-surface
