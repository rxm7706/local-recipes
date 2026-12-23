---
title: "170.5: the deprecated build skills leave the estate"
type: chore
ticket: 5
created: '2026-12-23'
status: in-progress
story: 170-5-the-deprecated-build-skills-leave-the-estate
spec: spec-pyforge-steward
difficulty: medium
covers: [STEWRD-CAP-211, STEWRD-REQ-78]
surface: ["docs/governance/bmad-module-set.toml", "docs/governance/estate-skills.toml", "docs/governance/bmad-override-dispositions.toml", "skills-lock.json", ".agents/skills/**", ".claude/skills/**", ".devin/skills/**", ".cursor/rules/**", "_bmad/custom/**", "docs/reference/**", "src/shared/packages/pyforge-steward/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md", "docs/dreams/pyforge-steward.md", "docs/how-to/**", "docs-site/**", "scripts/**", "tests/scripts/**", "evals/**", ".agents/memory/**", "src/shared/packages/pyforge-doctor/**", "pixi.toml"]
---

# 170.5 plan

## Intent

Close the operator's 2026-12-23 ruling that no legacy skill stays: drop `bmad-build` and
`bmad-build-auto` from the estate though the v7.3.0 method module still ships them.

## Tasks

1. Write a steward meta-test that reds while either skill is in the module set, the lock, a harness
   skill dir or `_bmad/custom`; run it red first.
2. Remove both from the method source's `skills` list in `docs/governance/bmad-module-set.toml`.
3. Remove both lock rows from `skills-lock.json`.
4. Delete the real trees (`.agents/skills/bmad-build`, `.agents/skills/bmad-build-auto`), their
   `.claude/skills` and `.devin/skills` links, their `.cursor/rules/*.mdc`, and their
   `_bmad/custom/*.toml`.
5. Regenerate the lock-derived pages (`docs-skills-catalog`, `bmad-estate-check`, `llms-full-check`).
6. Move each reader of the two skills' files to `bmad-agent-dev`: doctor's Tier-3 writer map and its
   `scripts/` twin, the override dispositions and their test, the review eval, the team memory records and
   the live docs. Leave dated Dreams and memlogs as written.
7. Add the oracle-map row, regenerate the TEA matrix and the roadmap, and stamp each governing Spec scoped.

## Verification

- `pixi run -e pyforge-steward pyforge-steward-test`
- `pixi run -e pyforge-steward pyforge-steward-live-test`
- `pixi run -e pyforge-guild skill-lock-check`
- `pixi run -e pyforge-guild bmad-estate-check`
- `pixi run -e pyforge-guild bmad-override-check`
- `pixi run -e pyforge-doctor pyforge-doctor-live-test`
- `pixi run -e pyforge-guild llms-full-check`
- `pixi run -e pyforge-guild docs-currency-check`
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`
