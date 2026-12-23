---
title: "170.5: the deprecated build skills leave the estate"
type: chore
ticket: 5
created: '2026-12-23'
status: done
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

Built in two sessions on 2026-12-23: the first removed the two skills, the second moved their readers, closed the chain and fixed what an independent review found.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-211 — module set | `docs/governance/bmad-module-set.toml:59` the `method` row; its `skills` list names neither Build skill | `pixi run -e pyforge-guild skill-lock-check` | `skill-lock-check: ok`, exit 0 |
| STEWRD-REQ-78 — lock, skill folders, Cursor rules, `_bmad/custom` | `src/shared/packages/pyforge-steward/tests/meta/test_deprecated_build_skills_gone.py:24` takes the folders from `pyforge.steward.skill_tree`; `:58` holds `.cursor/rules/` | `pytest src/shared/packages/pyforge-steward/tests/meta/test_deprecated_build_skills_gone.py -m live_tree` | 10 passed; red first with one Cursor rule and one dangling `.devin/skills` link planted (2 failed) |
| the module set is the estate's choice | `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py:1729`: a skill a module's record lists and its row leaves out is not an absent skill | `tests/unit/test_provision_list_modules.py`; `python -m pyforge.steward provision --list-modules` | red first (1 failed), then 37 passed; `method installed` (it read `partial` before the fix, `installed` on `main`) |
| doctor's Tier-3 writer map | `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py:1381` the plan, `:1406` deferred work, `:1413` a run's result, `:1419` an epic build's result, `:1425` an unticketed spec; the same rows in `scripts/bmad_drift_check.py` | doctor `tests/unit/test_sources_factory.py`; `tests/meta/test_bmad_drift_tier3_marshal_shapes.py`; `tests/scripts/test_bmad_drift_check_tier3_classify.py` | 109 passed (two new cases red first); 15 passed; 54 passed |
| override dispositions | `docs/governance/bmad-override-dispositions.toml`: nine rows name `_bmad/custom/bmad-agent-dev.toml`, each with a `note` | `python scripts/bmad_override_check.py` | `clean: 8 overrides checked, 3 rendered, 37 disposition rows` |
| review eval | `evals/review-catches-planted-defect/driver.py:42` reads `bmad-review`'s edge-case lens | `pytest evals/review-catches-planted-defect/test_driver.py` | 9 passed; no paid twin run was made, so the lens is not yet measured |
| live callers | `.agents/skills/mason-feedstock-failure-remediation/SKILL.md:18`, `:27`; `.agents/skills/mason-feedstock-platform-expansion/SKILL.md:17`, `:23`; `docs/dreams/README.md:30`; `_bmad/custom/bmad-agent-pm.toml:15`; `_bmad/custom/bmad-agent-dev.toml:37` | `governance-currency`; `docs-currency`; scribe `tests/meta/test_team_memory_currency.py` | ok; exit 0; 112 passed |
| oracle map, TEA matrix, roadmap | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md:222` | `pyforge-steward-test`; `pyforge-steward-live-test` | exit 0; exit 0 (first run: 1 failed, a waiting row of `test_skill_path_filters.py` whose file names no harness path any more; row dropped) |
| `environment.yaml` | not changed | `pyforge steward provision --verify` | in sync with `pixi.toml` |
| full gate, before the review | head `20ea8a73`, clean tree | `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4` | exit 0, 53 of 53 lanes; the run on the final head is recorded on the pull request |

Left as they are: the installer-owned skills that still name the two (`bmod-method`'s record and help, `bmad-agent-po`'s board page, TEA's and bmad-loop's pages), which the lock holds byte for byte; the compiled `pyforge-marshal` skill, which a skill rebuild regenerates; `recipes/bmad-method-skills`, which still packages 7.2.1.

Not run here: the paid twin run of the review eval.

## Review

Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes (pull request 12). Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
