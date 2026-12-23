---
title: "170.2: the five BMAD-METHOD modules are installed at v7.3.0"
type: chore
ticket: 2
created: '2026-12-22'
status: done
story: 170-2-the-five-bmad-method-modules-are-installed-at-v7-3-0
spec: spec-pyforge-steward
difficulty: medium
covers: [STEWRD-CAP-210, STEWRD-REQ-77]
surface: [".agents/skills/**", ".claude/skills/**", ".devin/skills/**", ".cursor/rules/**", "_bmad/**", "skills-lock.json", "docs/governance/bmad-module-set.toml", "docs/reference/**", "scripts/**", "tests/scripts/**", "src/shared/packages/pyforge-steward/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/dreams/pyforge-steward.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 170.2 plan

## Intent

Install what the operator ruled on 2026-12-22: BMAD-METHOD's five modules at v7.3.0.

## Tasks

1. Add `bmad-distill` to the core-tools row and cite the ruling in the module set's comment.
2. Run the apply on this branch's committed tree and bring what it wrote onto the integration branch.
3. Regenerate the estate catalog, the skills catalog and the Cursor rules; prune the v6 planning-path baseline.
4. Fix the tests the rehearsal saw fail that this Story owns: the adoption register, the fresh-clone class path and the fold's lint count.
5. Record `Surface reconcile` lines and stamp each governing Spec, scoped.

## Verification

- `pixi run -e pyforge-guild skill-lock-check`
- `pixi run -e pyforge-guild detectors-ci`
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight`

## Result

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-210 — five modules at v7.3.0 | `docs/governance/bmad-module-set.toml` each `[[source]]` reads `ref = "v7.3.0"` at commit `8ab4695d` | read | pass |
| STEWRD-CAP-210 — bmad-distill added | `docs/governance/bmad-module-set.toml:49` `"bmad-distill"` in core-tools skills | read | pass |
| STEWRD-REQ-77 — lock | `skills-lock.json` records each of the five BMAD-METHOD modules' skills at `"ref": "v7.3.0"` (28 of its 55 rows; TEA, bmad-loop and Skill Forge keep their own refs) | `pixi run -e pyforge-guild skill-lock-check` | `skill-lock-check: ok` (exit 0) |
| catalogs | estate and skills catalogs regenerated; v6 baseline pruned (the Cursor rules this row once named left with marshal Story 141.2) | `pixi run --frozen -e pyforge-guild detectors-ci`, which runs `bmad-estate-check` and `llms-full-check` | exit 0 on 2026-12-23 |

## Review

Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes (pull request 12). Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
