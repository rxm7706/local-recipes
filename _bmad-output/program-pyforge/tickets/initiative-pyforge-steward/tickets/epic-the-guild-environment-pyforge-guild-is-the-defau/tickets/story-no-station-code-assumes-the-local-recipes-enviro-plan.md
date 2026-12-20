---
title: '63.6: No station code assumes the local-recipes environment at runtime'
type: feature
ticket: 6
created: '2026-09-20'
status: done
baseline_revision: '7f5584a2e49412b4fe9ee000d8f8b1760d024c4b'
final_revision: 'pending — the merge commit of the fleet/agents-md-mod PR (#1551)'
review_loop_iteration: 1
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** only `pyforge-guild` exists at runtime (operator ruling 2026-09-20), yet station code shells to `pixi run -e local-recipes …` and reads `.pixi/envs/local-recipes/…`: marshal `cli/watch.py` (bmad-loop list/status), `core/gate.py` (`platform-ci-local`), `adapters/scribe_cli.py` (fallback bin); herald `deck_pipeline.py`, `sync_all.py` (`deck-export`, `deck-facts`, `deck-trio`); steward `provision.py` (bmad-builder skills share dir), `upgrade.py` (bin on PATH), `suite.py` (probe fallback). Each works only on a machine that happens to carry the 10 GB recipe-factory env.

**Approach:** every shelled task is reachable from `pyforge-guild` — registered in `guild-tasks` with its deps in `[feature.pyforge-guild.dependencies]`, each dep named with the task that needs it — steward's own lookups read the Guild env's `share/` and `bin/`, and a steward meta-test scans every station's `src/` for `-e local-recipes` / `.pixi/envs/local-recipes` and lists offenders. Marshal 46.12 and herald 25.1 fix their own shell-outs; until they land the guard names exactly those files.

## Boundaries & Constraints

**Always:**
- `pyforge-guild` stays the bare minimum: the size delta is reported and every added dep is justified by a named task
- The guard is a test in steward's suite (the Guild env is steward's), never a second detector
- Steward's provisioner reads share dirs from the Guild env; test fixtures stage `.pixi/envs/pyforge-guild/share/…`

**Never:**
- Do not move a task by copying its pins — reference the existing feature deps
- Do not fix marshal's or herald's code here (one-chain-per-station; the guard's allowlist names them until their stories land)

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| every shelled task | `pixi run -e pyforge-guild deck-export\|deck-facts\|deck-trio\|platform-ci-local\|wasm-build\|bmad-loop list` | runs (or reports its own precondition), never "task not found" | n/a |
| guard, before 46.12 / 25.1 | station src scan | offenders = the marshal and herald files, listed by path:line | fail |
| guard, after | station src scan | zero offenders | pass |
| steward provisioner | Guild env share dir present | skills provisioned from `.pixi/envs/pyforge-guild/share/…` | refuses naming the path when absent |

</intent-contract>

## Binding

Parent Spec capability: `spec-pyforge-steward STEWRD-CAP-152`.
Surface: `pixi.toml` (`guild-tasks`, `[feature.pyforge-guild.dependencies]`), `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py`, `upgrade.py`, `suite.py`, `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py` (new), the steward provision/upgrade test fixtures.
Ledger key: `63-6-no-station-code-assumes-the-local-recipes-environment-at-runtime`.
Minted 2026-09-20 from `epics.md` so `marshal factory dispatch` can resolve this file.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (station policy verify command; MRS-GATE-010 binds the dispatch gate to this Success signal and reads it from the primary tree's tracked spec, so it is declared here before dispatch).

**Manual checks:**
- `pixi run -e pyforge-guild <task>` for each shelled task; `du -sh .pixi/envs/pyforge-guild` before and after, reported in the Auto Run Result.

## Review Triage Log

### 2026-09-20 — hand-driven pass (operator: "why didn't we do this in #1551")
  - `[high]` `[patch]` `provision.py` read the bmad-builder / labs / TEA share trees from `.pixi/envs/local-recipes` (`_LOCAL_RECIPES_ENV_RELATIVE_PATH`), `upgrade.py` prepended `.pixi/envs/local-recipes/bin` to PATH and shelled `-e local-recipes bmad-drift-check`, `suite.py` fell back to the factory env's bin, `bootstrap.py` bootstrapped a clone with `local-recipes` by default. All repointed at `pyforge-guild`; the legacy constant name kept as an alias for callers.
  - `[high]` `[patch]` the release catalog (`data/bmad_core_releases/6.12.0.yaml`) named the skf packaged source under `local-recipes`; `bmad-module-skill-forge` was pinned only there. Pinned in the Guild's linux-64 target (mirrors the factory's platform-scoped pin); catalog repointed.
  - `[medium]` `[patch]` four tasks station code shells to (`deck-export`, `deck-facts`, `deck-trio`, `platform-ci-local`) lived in `[feature.local-recipes.tasks]`; moved to `guild-tasks`, `pyforge-herald` added to the Guild feature for the two that import `pyforge.herald.stamps`. Guild size 849 → 934 MB (herald's playwright/pillow/python-pptx/lxml + skill-forge), each dep named with the task that needs it.
  - `[medium]` `[patch]` no guard existed. `tests/meta/test_no_station_assumes_local_recipes.py`: AST scan of every station's `src/` string constants — argv pairs, `.pixi/envs/local-recipes` paths, `-e local-recipes` / `pixi install -e local-recipes` messages; docstrings, schema `urn:` ids, the GitHub slug and the cutover-root name exempt; a self-test pins the rule.
  - `[low]` `[patch]` 11 steward test fixtures staged the factory path; repointed. Two how-tos and the script header named `-e local-recipes` for the moved tasks; repointed (they still run under `local-recipes`, which composes `guild-tasks`).

## Auto Run Result

**Status:** done
**Summary:** every shelled task is reachable from `pyforge-guild`; steward's lookups read the Guild env; the guard lists zero offenders across all ten packages (marshal 46.12 and herald 25.1 landed in the same PR).
**Verification:** `pyforge-steward-test` 1593 passed (guard 12 incl. the self-test); `pixi run -e pyforge-guild deck-export|deck-facts|deck-trio|platform-ci-local -- --help` each run; `llms-full-check` clean; `environment.yaml` in sync; `pyforge-station-tests` — see the PR body.
**Files changed:** see Binding, plus `bootstrap.py`, `data/bmad_core_releases/6.12.0.yaml`, `docs/how-to/presentation-deck.md`, `docs/how-to/recipe-testing-and-builds.md`, `scripts/platform-ci-local.sh` (header).
**Residual risks:** the Guild grew 85 MB; an operator on macOS/Windows has no skf source in the Guild (the package is linux-64 only, as in the factory env) — `steward upgrade` reports it, as before.
**Follow-up review recommendation:** false

## Criteria from v6 epics.md (Story 63.6)

**Type:** feature • **Effort:** M • **Deps:** S-63.5 • **FR/AD:** `spec-pyforge-steward` STEWRD-CAP-152 • cross-station: marshal 46.12 and herald 25.1 own their shell-outs; this story owns the Guild side and the guard
**Surface:** `pixi.toml` (`guild-tasks` gains `deck-export`, `deck-facts`, `deck-trio`, `platform-ci-local`, `wasm-build` and the bmad-loop probes' tasks, with their deps in `[feature.pyforge-guild.dependencies]`; the size delta reported), `src/shared/packages/pyforge-steward/src/pyforge/steward/provision.py`, `upgrade.py`, `suite.py` (the `.pixi/envs/local-recipes` lookups read the Guild env's `share/` and `bin/`), `src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py` (new: every station's `src/` scanned for `-e local-recipes` / `.pixi/envs/local-recipes`), the affected steward tests' fixtures.
**Given** the 2026-09-20 audit: marshal `cli/watch.py`, `core/gate.py`, `adapters/scribe_cli.py`; herald `deck_pipeline.py`, `sync_all.py`; steward `provision.py`, `upgrade.py`, `suite.py` all reach `local-recipes`, an env that does not exist at runtime
**When** every shelled task is reachable from `pyforge-guild` and the guard scans every station's `src/`
**Then** `pixi run -e pyforge-guild <task>` works for each; the guard lists exactly the marshal and herald offenders until 46.12 / 25.1 land, then zero
**And** `pyforge-guild` stays the bare minimum — each added dep is named with the task that needs it; `pyforge-station-tests` green
**Status:** done
**Outcome (2026-09-20):** landed in PR #1551 with marshal 46.12 and herald 25.1 — see the tracked spec's Auto Run Result.
