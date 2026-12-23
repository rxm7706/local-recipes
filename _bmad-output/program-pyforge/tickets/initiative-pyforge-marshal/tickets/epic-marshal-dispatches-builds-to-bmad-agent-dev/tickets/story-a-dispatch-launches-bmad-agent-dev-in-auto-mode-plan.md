---
title: "141.1: a dispatch launches bmad-agent-dev in auto mode"
type: chore
ticket: 1
created: '2026-12-22'
status: ready-for-dev
story: 141-1-a-dispatch-launches-bmad-agent-dev-in-auto-mode
spec: spec-pyforge-marshal
difficulty: hard
covers: [MARSHL-CAP-313, MARSHL-REQ-266]
surface: ["src/shared/packages/pyforge-marshal/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**", "docs/dreams/pyforge-marshal.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 141.1 plan

## Intent

Move marshal's dispatch to the skill BMAD v7.3.0 builds with, by the operator's ruling of 2026-12-22.

## Tasks

1. Write tests for the launch text, the result-file status and the live callers; run them red.
2. Change the adapter's launch text, the plan template path, the retrieval override name and `marshal watch`'s label.
3. Gloss history where it names the old skill; rewrite none of it.
4. Run both halves of the marshal suite in `-e pyforge-marshal`.

## Verification

- `pixi run -e pyforge-marshal pyforge-marshal-test`
- `pixi run -e pyforge-marshal pyforge-marshal-live-test`
