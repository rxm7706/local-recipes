---
title: '159.5: the environments that can share a solve do, with pyarrow 25, and a parity check and an edge list hold it'
type: 'chore'
created: '2026-12-03'
status: 'done'
story: 159-5-the-environments-that-can-share-a-solve-do-with-pyarrow-25-and-a-parity-check-and-an-edge-list-hold-it
spec: spec-pyforge-steward
difficulty: 'hard'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # the parity and edge checks judge; a gated gate is a silent green
surface:
  - 'pixi.toml'
  - 'pixi.lock'
  - 'environment.yaml'
  - 'src/shared/packages/pyforge-atlas/pixi.toml'
  - 'src/shared/packages/pyforge-atlas/pyproject.toml'
  - 'scripts/lock_parity_check.py'
  - 'scripts/solve_group_edge_check.py'
  - 'docs/foundry/solve-group-edge.yaml'
  - 'docs/foundry/sbom-gaps.md'
  - 'docs/foundry/capability-ledger.yaml'
  - 'docs/dreams/pyforge-doctor.md'
  - 'tests/scripts/test_lock_parity_check.py'
  - 'tests/scripts/test_solve_group_edge_check.py'
  - 'tests/scripts/test_pyforge_ci_is_stdlib_only.py'
  - 'tests/scripts/scripts-lib-test.txt'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-159-5-the-environments-that-can-share-a-solve-do-with-pyarrow-25-and-a-parity-check-and-an-edge-list-hold-it.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `pixi.toml` had no solve-group, so 54 package names drifted among the environments the trial grouped first, and what the type gate checked, a station suite tested and a dispatch ran were different libraries. `vuln-db` asked for `pyarrow >=25.0.0` while atlas and the factory asked for 24.

**Approach:** 31 environments carry `solve-group = "estate"` (the 26 of the first trial, `cfe`, and the five the deep trial of 2026-12-03 added: `platform-ci-test`, `mcp-host`, `platform-object-storage`, `bmad-ui` and `bmad-suite-full`); `platform-dev` and `python-agent-platform` solve in `platform` (ruling 22). Every `pyarrow` floor is `>=25.0.0`, atlas's package manifest and `pyproject.toml` together. Two repo detectors hold it: `scripts/lock_parity_check.py` reads `pixi.lock` and fails when a package resolves to two versions inside a group on linux-64, osx-arm64-min or win-64, or when a named platform is absent; `scripts/solve_group_edge_check.py` holds `docs/foundry/solve-group-edge.yaml` to the environments outside `estate` that pixi.toml derives, each with a reason and an owner. The lock moved by `pixi lock` alone, once.

Ledger key: `159-5-the-environments-that-can-share-a-solve-do-with-pyarrow-25-and-a-parity-check-and-an-edge-list-hold-it`. Type / Effort / Deps: chore / L / 159.4. Flag: `flag-exempt: detector-or-gate`.

### Living CAP citations

- spec-pyforge-steward CAP-189, amended 2026-12-03 (ruling 22, the deep trial); works with CAP-151 and CAP-167, fnd:CAP-12 and fnd:CAP-13; no AD moves.

## Boundaries & Constraints

**Always:** the lock is rewritten once, in the same change as the manifest, with `environment.yaml` regenerated; the edge list is derived, never kept by hand.

**Never:** lower a pin or add a hold to make the solve pass; open an upstream row (ruling 20: both stay drafted); hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** no solve-group, 54 drifting package names and two `pyarrow` floors
**When** the environments that solve with the union share `estate`, the platform pair shares `platform`, the floors are 25, and the parity and edge checks read the lock and the manifest
**Then** the parity check exits 0 on the branch for linux-64, osx-arm64-min and win-64 and exits 1, naming the package and the environments, on a planted lock where one member differs and on a named platform absent from the lock; the edge check exits 1 for an outside environment with no row, for a row naming an inside one, for a wrong group, for a row with no reason or owner, and for an unknown upstream id; the list equals the five environments pixi.toml derives; every station suite and live-tree half, `lint-types`, the Platform CI suite, the coverage gates and the docs-site and Pages build pass on the new lock in a full-scope `pr-preflight`
**And** the stale `pyarrow-core` 25 note in the doctor Dream is corrected by a dated addendum; the capability-ledger row of CAP-189 is re-moded from `B-only` to `rebuild` (state `planned`, rule 10) in this change
</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward CAP-189; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-03 entry, rulings 2, 4, 5, 20 and 22, and its realization note.
- Epic: Epic 159 and its 2026-12-03 amendment.
- Ledger key: `159-5-the-environments-that-can-share-a-solve-do-with-pyarrow-25-and-a-parity-check-and-an-edge-list-hold-it`.
- Landing: one PR for Stories 159.1 to 159.6 (ruling 17).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-guild lock-parity-check` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild solve-group-edge-check` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild python -m pytest tests/scripts/test_lock_parity_check.py tests/scripts/test_solve_group_edge_check.py -q` -- expected: exit 0.
- `pixi lock --check` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from Epic 159 and its amendment. `lock-parity-check` reads "no package at two versions inside estate (31), platform (2) on linux-64, osx-arm64-min, win-64"; `solve-group-edge-check` reads five environments outside `estate`.
- 2026-12-03, the independent review (a fresh read-only session): an unparseable lock, or one that is not a mapping, now exits 2 with a message instead of a traceback (2 red first); path-built `conda_source` entries are documented as not compared (no version in their locator, one source path).
- 2026-12-03: status done after the independent review's fixes; the full-scope pr-preflight on the committed tree is the merge bar.
