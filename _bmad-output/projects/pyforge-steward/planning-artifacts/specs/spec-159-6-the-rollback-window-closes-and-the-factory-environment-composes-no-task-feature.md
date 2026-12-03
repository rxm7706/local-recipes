---
title: '159.6: the rollback window closes and the factory environment composes no task feature'
type: 'chore'
created: '2026-12-03'
status: 'done'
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
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The Epic as minted held a rollback window: `local-recipes` would keep composing the task features from Story 159.2 to this Story, with a hook rule refusing any task another environment provides, and a later ruling would decide the environment's purpose.

**Approach:** The operator ruled one PR, the window closing in the same merge (ruling 17), and that `local-recipes` is the operator's personal lab (ruling 18). So the window opens and closes on the branch: `local-recipes` composes `interpreter`, `node`, `python`, `spec-kit`, `build`, `conda-smithy`, `shellcheck` and `local-recipes`, none of which carries a task, and sits outside every solve-group. No window refusal was built and the guard carries no window exemption, so neither has anything to delete; the older `guild-task-via-local-recipes` rule, its roster entry and its tests retire as dead text, since no Guild task resolves there. `[feature.local-recipes.dependencies]` keeps its name and its packages for the four readers that parse it. The capability-ledger row of CAP-187 is re-moded from `B-only` to `rebuild` (state `planned`, rule 10), this being the last Story that carries it.

Ledger key: `159-6-the-rollback-window-closes-and-the-factory-environment-composes-no-task-feature`. Type / Effort / Deps: chore / S / 159.5. Flag: none (`type: chore`).

### Living CAP citations

- spec-pyforge-steward CAP-187, amended 2026-12-03 (rulings 17 and 18); no AD moves.

## Boundaries & Constraints

**Always:** `pixi.toml` keeps `local-recipes` and `[feature.local-recipes.dependencies]`; a change to `session_denials` lands with its matcher.

**Never:** shrink or edit the lab's dependency table (the operator's, ruling 18); hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** an environment that would compose task features for a window and a hook rule that refuses Guild tasks through it
**When** the environment composes no task feature and the dead rule retires
**Then** `pixi.toml` still defines `local-recipes` and `[feature.local-recipes.dependencies]`; `pixi task list -e local-recipes` lists no task, so `pixi run -e local-recipes <task>` finds none for every task another environment provides; the guard and the parity and edge checks stay green; the four readers of the dependency table pass unchanged
**And** the capability-ledger row of CAP-187 reads `rebuild`, state `planned`
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-187; no AD moves.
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
