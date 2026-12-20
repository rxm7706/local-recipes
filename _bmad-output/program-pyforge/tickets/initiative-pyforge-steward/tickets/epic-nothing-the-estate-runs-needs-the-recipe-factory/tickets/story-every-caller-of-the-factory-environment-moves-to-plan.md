---
title: '159.4: every caller of the factory environment moves to cfe or the Guild, and the dead tasks retire'
type: chore
ticket: 4
created: '2026-12-03'
status: done
story: 159-4-every-caller-of-the-factory-environment-moves-to-cfe-or-the-guild-and-the-dead-tasks-retire
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - '.github/workflows/cfe-regression-net.yml'
  - '.github/workflows/pyforge-station-tests.yml'
  - '.github/workflows/substrate-nightly.yml'
  - '.cursor/mcp.json'
  - '.agents/mcp_config.json'
  - '.claude/tools/conda_forge_server.py'
  - '.claude/hooks/pre-shell.py'
  - 'docs/governance/guild-roster.json'
  - 'docs/governance/machine-readiness.yaml'
  - 'scripts/ensure-cfe-env.sh'
  - 'scripts/load-env.sh'
  - 'scripts/fleet_scan.py'
  - 'scripts/spec_surface_allowlist.txt'
  - 'evals/review-catches-planted-defect/driver.py'
  - '_bmad/custom/bmad-review.toml'
  - 'recipes/copilot-cli/update.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/fresh_clone.py'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py'
  - 'src/shared/packages/django-pyforge/src/django_pyforge/station_cli.py'
  - '.claude/skills/conda-forge-expert/** (scripts, tests, guides, reference, SKILL.md above its Version History, MANIFEST.yaml, install.py)'
  - '.claude/skills/pyforge-steward/0.1.7/ (re-anchored skill)'
  - 'archive/src/sentinel/, archive/conf/base/knowledge.yml (moved from src/sentinel/ and conf/base/)'
  - 'docs/how-to, docs/tutorials, docs/reference, docs/explanation pages that named the environment; generated pages regenerated'
  - '.claude/memory/ records that named the environment'
  - 'station tests that pinned the old literals'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-159-4-every-caller-of-the-factory-environment-moves-to-cfe-or-the-guild-and-the-dead-tasks-retire.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** On the branch's base, the guard of Story 159.1 found 118 active references to `local-recipes` in 57 tracked files: the CFE regression net's CI job installed it, two tracked MCP configs launched the recipe server in it, the evals driver, `fleet_scan.py`, a hard-coded `gh` path, `recipes/copilot-cli/update.py`, `_bmad/custom/bmad-review.toml` and `bootstrap_data.py` invoked it, `verify-env` hard-coded it and imported `conda_smithy`, and two readiness rows named it. Ten Guild-type tasks, the Kedro prototype's four tasks and `test-packaging` sat in its table; 11 of the 15 `wiki-*` tasks pointed at modules `src/sentinel` does not have. The capability texts said recipe work runs there.

**Approach:** Every caller names `cfe` or the Guild. The tracked MCP configs launch the server with `pixi run --frozen -e cfe`; `cfe-regression-net` installs and runs `test-ci` in `cfe` with no disk-freeing step; `verify-env` (renamed `scripts/ensure-cfe-env.sh`) checks `cfe` without a `conda_smithy` probe, and `steward estate verify` prefers `cfe` for it; the readiness rows name `cfe`. Nine Guild-type tasks move to `guild-tasks`; the Kedro tasks and `test-packaging` (description corrected) move to the `pyforge-atlas` feature; the `wiki-*` tasks are removed and `src/sentinel` is archived with them (ruling 19). The hook's `guild-task-via-local-recipes` rule and its roster entry retire (ruling 17: `local-recipes` composes no task feature). Pre-existing breaks the move exposed are fixed in place: the recipe server's `migrate_to_v1` answers with gotcha G84 and starts no process (feedrattler takes a feedstock name and opens a pull request; it cannot convert a local recipe); doctor's and steward's resurrected-task checks read any feature's task table, not only the old one; the platform worker gives a station CLI the prefix its executable lives in, so a recipe build finds the pinning; the substrate nightly takes codegraph from the Guild's lock. Prose that named the environment is swept for accuracy, generated pages are regenerated, the CFE portable installer targets `cfe-tasks`, and the steward skill follows its moved citations as 0.1.7. The amended capability texts are rendered on the operator's approval in session ("Approve all", 2026-12-03).

Ledger key: `159-4-every-caller-of-the-factory-environment-moves-to-cfe-or-the-guild-and-the-dead-tasks-retire`. Type / Effort / Deps: chore / L / 159.2, 159.3. Flag: none (`type: chore`).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-187 and STEWRD-CAP-188, and the amendments of STEWRD-CAP-5, STEWRD-CAP-41, STEWRD-CAP-43, STEWRD-CAP-151, STEWRD-CAP-161, STEWRD-CAP-165 and STEWRD-CAP-183 rendered by this Story (STEWRD-CAP-7 needs none); no AD moves.

## Boundaries & Constraints

**Always:** each caller names `cfe` or the Guild; the guard's exemptions name only files that cite the environment on purpose, each with its reason; every new test is shown red first.

**Never:** write the operator's `~/.claude.json` (the operator re-points its two entries, `gemini` and `conda_forge_server`); hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** 118 active references in 57 files, the tasks above in the factory's table, and capability texts that send recipe work to `-e local-recipes`
**When** each caller names `cfe` or the Guild, the tasks move or retire, `src/sentinel` is archived, the prose is swept and the generated pages follow
**Then** the guard exits 0 with seven named exemptions; no workflow installs `local-recipes`; `cfe-regression-net` runs the full net in `cfe` with no disk-freeing step; `pixi run -e pyforge-guild <task>` resolves each moved Guild-type task and `pixi run -e pyforge-atlas <task>` each moved atlas task; a test fails when a `wiki-*` task returns; `pixi run -e cfe verify-env` exits 0
**And** the amended capability texts are rendered under the operator's approval; the CFE edits land as `retro(cfe):` commits
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-187 and STEWRD-CAP-188, with the amendments above; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-03 entry, rulings 7 to 9, 12, 17 to 19 and 21.
- Epic: Epic 159 and its 2026-12-03 amendment.
- Ledger key: `159-4-every-caller-of-the-factory-environment-moves-to-cfe-or-the-guild-and-the-dead-tasks-retire`.
- Landing: one PR for Stories 159.1 to 159.6 (ruling 17).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py -q` -- expected: exit 0.
- `pixi run --frozen -e cfe verify-env` -- expected: exit 0.
- `pixi run --frozen -e cfe python -m pytest .claude/skills/conda-forge-expert/tests/unit/test_migrate_to_v1_refuses_a_local_recipe.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_dashboard_drift.py -q` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from Epic 159 and its amendment. New tests shown red first: the feedrattler fallback (1 red), the resurrected-task checks (3 red each in doctor and steward), the platform worker's prefix (1 red), `steward estate verify` preferring `cfe` (red with the fix reverted). The guard reads zero offenders with seven named exemptions.
- 2026-12-03, the independent review (a fresh read-only session): the draft's `migrate_to_v1` fallback handed feedrattler a local path, which can only 404 or act on a same-named feedstock outward; reverted to G84's answer with no process (test red first; an accidental cut of the server's `ATLAS_*` constants, made while editing, was restored and the module's names checked). In-process pinning readers read `sys.prefix`, not the shell's `$CONDA_PREFIX` (red first). Doctor's and steward's resurrected-task checks parse the manifest, so an inline key or a target's task counts (4 red first each). Three tests that read the old shapes follow: herald's site environment (a table since the solve-group), atlas's vizro task (no `local-recipes` task table) and the packaging test that pinned the removed `DEFAULT_GH`. The Kedro regenerator keeps the committed `dag.drawio` when `graphviz2drawio` is absent instead of deleting it (shown by a run in `pyforge-atlas`). The atlas chain's currency follows atlas's manifest motion: a retro for 2026-11-12 to 2026-12-03 and truth-up notes on its PRD, spine and epics.
- 2026-12-03: status done after the independent review's fixes; the full-scope pr-preflight on the committed tree is the merge bar.

## Criteria from v6 epics.md (Story 159.4)

As an operator who wants zero active callers of the 9.3 GB environment,
I want every workflow, tracked config, script and governance row that invokes it moved to `cfe` or the Guild, and the tasks nothing can run retired,
So that nothing the estate runs invokes `local-recipes` and the guard's baseline reaches empty.

**Type:** chore • **Effort:** L • **Deps:** 159.2, 159.3 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-187 and spec-pyforge-steward STEWRD-CAP-188, and the amendments they owe to STEWRD-CAP-5, STEWRD-CAP-7, STEWRD-CAP-41, STEWRD-CAP-43, STEWRD-CAP-151, STEWRD-CAP-161, STEWRD-CAP-165 and STEWRD-CAP-183, rendered by this Story; FR-61, FR-62, FR-38 and FR-57 follow; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `.github/workflows/cfe-regression-net.yml`, `.cursor/mcp.json`, `.agents/mcp_config.json`, `.claude/tools/conda_forge_server.py`, `evals/review-catches-planted-defect/driver.py`, `scripts/fleet_scan.py`, `scripts/ensure-local-recipes-env.sh`, `src/shared/packages/pyforge-steward/src/pyforge/steward/estate_verify.py`, `docs/governance/machine-readiness.yaml`, `src/shared/packages/pyforge-steward/tests/meta/test_machine_readiness_data.py`, `.claude/skills/conda-forge-expert/scripts/bootstrap_data.py`, `.claude/skills/conda-forge-expert/tests/unit/test_bootstrap_data.py`, `recipes/copilot-cli/update.py`, `_bmad/custom/bmad-review.toml`, `scripts/conda-forge-packaging-inventory-operations_ot_identity.py`, `src/shared/packages/pyforge-steward/tests/meta/test_tracked_mcp_configs.py`, `.claude/skills/conda-forge-expert/tests/meta/test_skill_md_consistency.py`, `tests/scripts/test_fleet_picture_baseline_drift_attention.py`, `docs/how-to/pixi-tasks.md` and `docs/reference/environments.md` (regenerated by `scripts/docs_pixi_tasks.py` and `scripts/docs_environments.py`), `AGENTS.md`, the CFE skill's docs and `.claude/skills/mason-feedstock-failure-remediation/SKILL.md` that name the environment, `pixi.toml` (the Guild-type tasks to `guild-tasks`, the Kedro prototype's four tasks and `test-packaging` to the `pyforge-atlas` feature, the 15 `wiki-*` tasks removed), `docs/foundry/sbom-gaps.md`
**Given** one CI job installs `local-recipes`; two tracked MCP configs launch the recipe server in it; the evals driver, `fleet_scan.py`'s fallback, a hard-coded `gh` path, `recipes/copilot-cli/update.py` and `_bmad/custom/bmad-review.toml` (which tells reviewers to run `tea-test-review` through it) invoke it; `steward estate verify` runs `verify-env`, whose script hard-codes the environment's name and imports `conda_smithy`, which `cfe` does not carry; `bootstrap_data.py` spawns `pixi run -e local-recipes <task>` eight times and `machine-readiness.yaml` names the environment in two rows (the `mcp-conda-forge-server` row and the `cfe-data` remedy); several tests pin those literals; Stories 158.3, 158.4 and 158.5 (blocked) will each add a tracked MCP config that launches `conda_forge_server` (`.codex/config.toml`, the root `.mcp.json`, `.devin/mcp_config.json`); 11 of the 15 `wiki-*` tasks point at modules `src/sentinel` does not have, and `test-packaging`'s description cites `openpyxl` that no file under `tests/packaging` mentions; and the capability texts named in FR/AD say recipe work runs in `-e local-recipes`
**When** each caller names `cfe` or the Guild, `verify-env` verifies `cfe` (its environment-name test changes and its `conda_smithy` probe goes, since `cfe` carries none), the nine of ten Guild-type tasks that need no factory libraries run from `guild-tasks`, the Kedro prototype's four tasks and `test-packaging` run from the `pyforge-atlas` feature with the description corrected, the `wiki-*` tasks are removed, `wiki-test` included (scribe rules on `src/sentinel` and on where its four tests run), `google-cloud-bigquery` stays a recorded fat-only pin, the pinned tests and the generated pages follow, each of those three configs names `cfe` when it lands (or joins this Story's Surface), the prose that names the environment is swept for accuracy, and the guard's baseline is emptied
**Then** the guard of Story 159.1 exits 0 with an empty baseline, apart from the named window-rule exemptions Story 159.6 removes; no workflow installs the environment and `cfe-regression-net` runs the full net in `cfe` on push to `main` and on dispatch with no disk-freeing step; `pixi run -e pyforge-guild <task>` works for each moved Guild-type task and `pixi run -e pyforge-atlas <task>` for each moved atlas task; a test fails when a `wiki-*` task returns; `steward estate verify` passes with `verify-env` against `cfe`
**And** the operator re-points the two entries of `~/.claude.json` once `cfe` exists, and an agent writes none (STEWRD-CAP-187); the amended capability texts are rendered under the operator's approval in session; the CFE edits land as `retro(cfe):` commits
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-56` (FR-57), `STEWRD-REQ-60` (FR-61) and `STEWRD-REQ-61` (FR-62). Restored on the evidence of `archive-v6/epics.md` line 11561, the archived Story 159.4's `**FR/AD:**` field: spec-pyforge-steward CAP-187 and spec-pyforge-steward CAP-188, and the amendments they owe to CAP-5, CAP-7, CAP-41, CAP-43, CAP-151, CAP-16
