---
title: "170.5: the deprecated build skills leave the estate"
type: chore
ticket: 5
created: '2026-12-23'
status: in-review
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

## Result

Built in two sessions on 2026-12-23: the first removed the two skills, the second moved their readers and closed the chain.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-211 — module set | `docs/governance/bmad-module-set.toml:59` the `method` row; its `skills` list names neither Build skill | `pixi run -e pyforge-guild skill-lock-check` | `skill-lock-check: ok`, exit 0 |
| STEWRD-REQ-78 — lock, skill folders, Cursor rules, `_bmad/custom` | `src/shared/packages/pyforge-steward/tests/meta/test_deprecated_build_skills_gone.py:24` takes the folders from `pyforge.steward.skill_tree`; `:58` holds `.cursor/rules/` | `pytest src/shared/packages/pyforge-steward/tests/meta/test_deprecated_build_skills_gone.py -m live_tree` | 10 passed; red first with one Cursor rule and one dangling `.devin/skills` link planted (2 failed) |
| doctor's Tier-3 writer map | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1381`, `:1406`, `:1413` and the same rows of `scripts/bmad_drift_check.py` | `pyforge-doctor-test`; `pyforge-doctor-live-test`; `pyforge-doctor-scripts-test` | each exit 0 |
| override dispositions | `docs/governance/bmad-override-dispositions.toml`: nine rows name `_bmad/custom/bmad-agent-dev.toml`, each with a `note` | `python scripts/bmad_override_check.py` | `clean: 8 overrides checked, 3 rendered, 37 disposition rows` |
| review eval | `evals/review-catches-planted-defect/driver.py:42` reads `bmad-review`'s edge-case lens | `pytest evals/review-catches-planted-defect/test_driver.py` | 9 passed; no paid twin run was made |
| oracle map, TEA matrix, roadmap | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:222` | `pyforge-steward-test`; `pyforge-steward-live-test` | first run: 1 failed of 2,612 (`test_skill_path_filters.py`, a waiting row whose file no longer names a harness path); row dropped, the module then 16 passed |
| live docs and team memory | `docs/reference/agents-md-on-trigger.md`, `docs/how-to/cut-over-to-bmad-v7.md`, three records under `.agents/memory/` | `governance-currency`; `docs-currency`; scribe `test_team_memory_currency.py` | ok; exit 0; 112 passed |
| `environment.yaml` | not changed | `pyforge steward provision --verify` | in sync with `pixi.toml` |

Not run here: the paid twin run of the review eval, and scribe's 20 Postgres tests, which need the local cluster (`scribe-pg-up`).

## Review

Independent review is owed in another session. This build does not mark `done`.
