---
title: "170.1: the BMAD upgrade removes a skill its target retires"
type: chore
ticket: 1
created: '2026-12-22'
status: ready-for-dev
story: 170-1-the-bmad-upgrade-removes-a-skill-its-target-retires
spec: spec-pyforge-steward
difficulty: medium
covers: [STEWRD-CAP-209, STEWRD-REQ-76]
surface: ["src/shared/packages/pyforge-steward/src/pyforge/steward/**", "src/shared/packages/pyforge-steward/tests/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/dreams/pyforge-steward.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 170.1 plan

## Intent

Close the gap the rehearsal of 2026-12-22 found: the v7.3.0 apply stopped at its lock check because the Skills CLI's remove took only the harness links of the two retired skills.

## Tasks

1. Write a test that plants a retired skill (folder, two links, lock row) and runs the apply's remove step; run it red.
2. After the Skills CLI's remove, delete each retired skill's folder, links and lock row, and name each in the report.
3. Prove a kept skill is untouched and the lock check passes on the planted tree.
4. Run both halves of the steward suite in `-e pyforge-steward`.

## Verification

- `pixi run -e pyforge-steward pyforge-steward-test`
- `pixi run -e pyforge-steward pyforge-steward-live-test`
