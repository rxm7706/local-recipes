---
title: '159.3: lint reaches conda-smithy through pixi exec at one pin, and its stub follows the pinned version'
type: chore
ticket: 3
created: '2026-12-03'
status: done
story: 159-3-lint-reaches-conda-smithy-through-pixi-exec-at-one-pin-and-its-stub-follows-the-pinned-version
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - 'environment.yaml'
  - '.claude/skills/conda-forge-expert/scripts/validate_recipe.py'
  - '.claude/skills/conda-forge-expert/tests/_smithy_maintainer_stub.py'
  - '.claude/skills/conda-forge-expert/tests/conftest.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_stub_smithy_maintainer_lookups.py'
  - '.claude/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-159-3-lint-reaches-conda-smithy-through-pixi-exec-at-one-pin-and-its-stub-follows-the-pinned-version.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - .claude/skills/conda-forge-expert/SKILL.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `run_external_lint` found `conda-smithy` with `shutil.which`, which finds none in `cfe`, and ran it under a 60 s timeout whose expiry reported "ran: false", the same path as "not available". The offline stub written for conda-smithy 3.62.0 no longer stopped the linter's hints fetch in the CalVer line, and four stub tests imported `conda_smithy` in the test process, which `cfe` does not carry.

**Approach:** The pin is spelled once, as `CFE_CONDA_SMITHY_SPEC = "conda-smithy==2026.12.2"` in pixi.toml's `[feature.cfe-tasks.activation.env]`, exported to every environment that has the factory's tasks (`cfe` and the `no-default-feature` foundry unions). `validate_recipe.conda_smithy_spec()` reads the variable, else the manifest; `run_external_lint` runs `pixi exec --spec <pin> conda-smithy recipe-lint --conda-forge <dir>` under `LINT_TIMEOUT_S = 600`, and a timeout is a reported lint error with `ran: true`, never "not available". The `lint` task moves to `cfe-tasks` and runs the same child. The stub patches `conda_smithy.linter.utils._try_fetch_url_content_cached` (`stub_remote_lint_file`), and the six stub tests run their body in a `pixi exec --spec <pin> python -c` child that holds `conda_smithy`. A CFE meta-test fails on a second CalVer spelling of conda-smithy in tracked code or configuration (generated files, comments and prose excluded).

Ledger key: `159-3-lint-reaches-conda-smithy-through-pixi-exec-at-one-pin-and-its-stub-follows-the-pinned-version`. Type / Effort / Deps: chore / M / 159.2. Flag: none (`type: chore`).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-188; works with `spec-pyforge-mason`; no AD moves.

## Boundaries & Constraints

**Always:** the CFE edits land as a `retro(cfe):` commit that moves the skill's `CHANGELOG.md`; no suite request reaches GitHub.

**Never:** install `conda-smithy` in `cfe`; spell the pin twice; hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the lint leg finds no `conda-smithy` in `cfe` and a timeout reads as "not available"
**When** the lint child is `pixi exec --spec "$CFE_CONDA_SMITHY_SPEC" conda-smithy recipe-lint --conda-forge <dir>`, the pin is spelled once and guarded, the timeout is raised and reported, and the stub follows the pinned version in a child that holds `conda_smithy`
**Then** `pixi run -e cfe test-ci` exits 0 with the lint leg run; `validate` reports the linter's findings and never "not available"; the six stub tests and the two pin-once tests pass in `cfe`
**And** a cold `pixi exec` of the pinned linter is measured and named below
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-188; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-03 entry, ruling 3.
- Epic: Epic 159 and its 2026-12-03 amendment.
- Ledger key: `159-3-lint-reaches-conda-smithy-through-pixi-exec-at-one-pin-and-its-stub-follows-the-pinned-version`.
- Landing: one PR for Stories 159.1 to 159.6 (ruling 17).

## Verification

**Commands:**
- `pixi run --frozen -e cfe python -m pytest .claude/skills/conda-forge-expert/tests/unit/test_stub_smithy_maintainer_lookups.py .claude/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py -q` -- expected: exit 0.
- `pixi run --frozen -e cfe test-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from Epic 159 and its amendment. A cold `pixi exec --spec "conda-smithy==2026.12.2" conda-smithy --version` with an empty cache took 7.6 s and wrote about 1.0 GB of package cache; warm, 1.1 s. The first lint on a machine pays that once.
- 2026-12-03, the independent review (a fresh read-only session): the pin sat in the default feature's `[activation.env]`, which `pyforge-foundry-full` (it composes `cfe-tasks` with no default feature) never reads, so its `lint` ran `pixi exec --spec ""`. It moves to `[feature.cfe-tasks.activation.env]`; the pin-once test fails if it returns to the default feature (red first), `environment.yaml` drops the variable, and both `cfe` and `pyforge-foundry-full` export it. Docs that said `pixi run -e conda-smithy lint recipes/<name>` (a retired environment, and a task that takes no path) name `pixi run -e cfe validate <recipe.yaml>` and `pixi run -e cfe lint`.
- 2026-12-03: status done after the independent review's fixes; the full-scope pr-preflight on the committed tree is the merge bar.

## Criteria from v6 epics.md (Story 159.3)

As a maintainer whose recipe lint must match what conda-forge runs,
I want the lint leg to call `conda-smithy` through `pixi exec` at one exact pin, and the offline test stub to follow that pin,
So that `validate` reports the linter's findings in `cfe` and the suite makes no request to GitHub.

**Type:** chore • **Effort:** M • **Deps:** 159.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-188; FR-62; works with `spec-pyforge-mason`; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `.claude/skills/conda-forge-expert/scripts/validate_recipe.py`, `.claude/skills/conda-forge-expert/tests/_smithy_maintainer_stub.py`, `.claude/skills/conda-forge-expert/tests/conftest.py`, `.claude/skills/conda-forge-expert/tests/unit/test_stub_smithy_maintainer_lookups.py`, `pixi.toml` (the lint task's spec and the one place the pin is spelled)
**Given** `run_external_lint` finds `conda-smithy` with `shutil.which`, which finds none in `cfe`, and runs it under `timeout=60`, a timeout returning "ran: false", the same path that reports "not available"; the stub written for 3.62.0 does not stop the linter's hints fetch in 2026.11.6 (two of the six stub tests); four stub tests import `conda_smithy` in the test process, which `cfe` does not carry
**When** the lint child is `pixi exec --spec "conda-smithy==<pin>" conda-smithy recipe-lint --conda-forge <dir>`, the pin is spelled in one place and a test fails on a second spelling, the child's timeout is raised for the `pixi exec` path or the cold solve is warmed separately so a timeout is a reported failure and never "not available", the stub is ported to the pinned version, and the four in-process tests run in a lane that holds `conda_smithy`
**Then** `pixi run -e cfe test-ci` exits 0 with the lint leg run (about 40 s more than without it in the trial, warm); a recipe's `validate` reports the linter's findings and never "not available", a cold machine included; no suite request reaches GitHub, held by the trap tests that fail on one
**And** the CFE edits land as a `retro(cfe):` commit that moves the skill's `CHANGELOG.md`; a cold `pixi exec` solve is measured and named in the Story's evidence (it downloads the linter's own environment on the first lint of a machine)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-61` (FR-62). Restored on the evidence of `archive-v6/epics.md` line 11546, the archived Story 159.3's `**FR/AD:**` field: spec-pyforge-steward CAP-188; FR-62; works with `spec-pyforge-mason`; no AD moves
