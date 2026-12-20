---
title: '159.6: the rollback window closes and the factory environment composes no task feature'
type: chore
ticket: 6
created: '2026-12-03'
status: done
story: 159-6-the-rollback-window-closes-and-the-factory-environment-composes-no-task-feature
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - 'pixi.lock'
  - 'environment.yaml'
  - '.claude/hooks/pre-shell.py'
  - 'docs/governance/guild-roster.json'
  - 'tests/scripts/test_pre_shell_hook.py'
  - 'docs/foundry/capability-ledger.yaml'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-159-6-the-rollback-window-closes-and-the-factory-environment-composes-no-task-feature.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The Epic as minted held a rollback window: `local-recipes` would keep composing the task features from Story 159.2 to this Story, with a hook rule refusing any task another environment provides, and a later ruling would decide the environment's purpose.

**Approach:** The operator ruled one PR, the window closing in the same merge (ruling 17), and that `local-recipes` is the operator's personal lab (ruling 18). So the window opens and closes on the branch: `local-recipes` composes `interpreter`, `node`, `python`, `spec-kit`, `build`, `conda-smithy`, `shellcheck` and `local-recipes`, none of which carries a task, and sits outside every solve-group. No window refusal was built and the guard carries no window exemption, so neither has anything to delete; the older `guild-task-via-local-recipes` rule, its roster entry and its tests retire as dead text, since no Guild task resolves there. `[feature.local-recipes.dependencies]` keeps its name and its packages for the four readers that parse it. The capability-ledger row of STEWRD-CAP-187 is re-moded from `B-only` to `rebuild` (state `planned`, rule 10), this being the last Story that carries it.

Ledger key: `159-6-the-rollback-window-closes-and-the-factory-environment-composes-no-task-feature`. Type / Effort / Deps: chore / S / 159.5. Flag: none (`type: chore`).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-187, amended 2026-12-03 (rulings 17 and 18); no AD moves.

## Boundaries & Constraints

**Always:** `pixi.toml` keeps `local-recipes` and `[feature.local-recipes.dependencies]`; a change to `session_denials` lands with its matcher.

**Never:** shrink or edit the lab's dependency table (the operator's, ruling 18); hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** an environment that would compose task features for a window and a hook rule that refuses Guild tasks through it
**When** the environment composes no task feature and the dead rule retires
**Then** `pixi.toml` still defines `local-recipes` and `[feature.local-recipes.dependencies]`; `pixi task list -e local-recipes` lists no task, so `pixi run -e local-recipes <task>` finds none for every task another environment provides; the guard and the parity and edge checks stay green; the four readers of the dependency table pass unchanged
**And** the capability-ledger row of STEWRD-CAP-187 reads `rebuild`, state `planned`
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-187; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-03 entry, rulings 6, 14, 17 and 18.
- Epic: Epic 159 and its 2026-12-03 amendment.
- Ledger key: `159-6-the-rollback-window-closes-and-the-factory-environment-composes-no-task-feature`.
- Landing: one PR for Stories 159.1 to 159.6 (ruling 17).

## Verification

**Commands:**
- `pixi task list -e local-recipes` -- expected: no task listed.
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_pre_shell_hook.py tests/packaging/test_bmad_suite_full_feature.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild sbom-gaps-check` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from Epic 159 and its amendment; the window never reached `main` (ruling 17).
- 2026-12-03: status done after the independent review's fixes; the full-scope pr-preflight on the committed tree is the merge bar.

## Criteria from v6 epics.md (Story 159.6)

As an operator who ruled that `local-recipes` stays defined and nothing calls it,
I want its rollback window closed once the solve-group has landed,
So that the environment is a definition and not a place any task can run.

**Type:** chore • **Effort:** S • **Deps:** 159.5 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-187 (the window); FR-61; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `pixi.toml` (the `local-recipes` environment's feature list), `pixi.lock`, `environment.yaml`, `.claude/hooks/pre-shell.py`, `docs/governance/guild-roster.json`, `tests/scripts/test_pre_shell_hook.py`, the guard's exemption list from Story 159.1, `docs/foundry/sbom-gaps.md`
**Given** the environment still composes the task-carrying features for the rollback window (`guild-tasks` and `cfe-tasks`, and `grayskull` and `conda-smithy`, which carry `pypi`, `cran`, `pypi-v0`, `cran-v0` and `lint`), and the hook, generalised in Story 159.2, refuses any task run through it that another environment provides
**When** this Story merges, the window is over: the environment's feature list drops those four features (its own dependency table keeps their packages, since it repeats the `grayskull` and `conda-smithy` pins), the hook's refusal for a task that no longer resolves there is dropped as dead text, and the guard's window exemptions are deleted
**Then** `pixi.toml` still defines `local-recipes` and `[feature.local-recipes.dependencies]`; `pixi run -e local-recipes <task>` reports the task does not exist for each task another environment provides; the guard and the parity and edge checks stay green; the four readers of the dependency table pass unchanged
**And** shrinking the environment's dependencies is not in this Story: the operator rules on its purpose first (a rollback path, a personal lab or a reference list); the ledger row of STEWRD-CAP-187 is re-moded from `B-only` to `rebuild` (state `planned`, rule 10) in this change, the last Story that carries it
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-60` (FR-61). Restored on the evidence of `archive-v6/epics.md` line 11591, the archived Story 159.6's `**FR/AD:**` field: spec-pyforge-steward CAP-187 (the window); FR-61; no AD moves
