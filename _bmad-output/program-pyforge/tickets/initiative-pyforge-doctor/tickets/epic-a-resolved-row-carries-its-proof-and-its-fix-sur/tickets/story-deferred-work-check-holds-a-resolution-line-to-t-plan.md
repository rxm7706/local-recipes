---
title: '77.1: deferred-work-check holds a resolution line to the evidence its verdict needs'
type: feature
ticket: 1
created: '2026-11-29'
status: done
story: 77-1-deferred-work-check-holds-a-resolution-line-to-the-evidence-its-verdict-needs
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface:
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py'
  - 'src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py'
  - 'src/shared/packages/pyforge-doctor/tests/fixtures/chain/'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-pyforge-doctor/contract.md'
  - 'src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json'
  - '_bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-77-1-deferred-work-check-holds-a-resolution-line-to-the-evidence-its-verdict-needs.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - AGENTS.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `deferred-work-check` checks only `verified:` lines (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py:5038`, `verified_line_cites`; cutoff `VERIFIED_CITATION_CUTOFF = date(2026, 10, 2)` at `:4970`; the scan at `:5054` and `:5100`). Nothing reads a `resolution:` line. The burn-down of PR #2460 wrote 486 resolution lines dated 2026-11-29: 365 cite neither a path:line nor a commit, and only 39 carry a path:line or commit and a test name (measured by the gap analysis's `harness-parity-research/06-resolution_sizing.py`). The audit found 80 closures that cite no evidence at all.

**Approach:** Beside `_verified_citation_scan`, add a resolution-line scan with its own `RESOLUTION_CITATION_CUTOFF` (the landing date). Parse the verdict word after the date (`fixed:`, `already fixed:`, `obsolete:`, `duplicate of DW-<id>`, any other) and require its evidence, reusing `verified_line_cites` for the path:line and command forms and adding a commit-SHA form (10 to 40 hex characters) and a test-node form (a backticked `tests/...py::test_name` or `test_name`). For `duplicate of`, the target id must head an entry in a tracked ledger. A post-cutoff line that falls short is a FAIL finding `resolution-line-uncited` (registered in `contract.md` and the report schema); a pre-cutoff line is counted in the OK finding's suffix and evidence, as the grandfathered `verified:` lines are. Write the fixture cases first and watch them fail on the unchanged source.

Ledger key: `77-1-deferred-work-check-holds-a-resolution-line-to-the-evidence-its-verdict-needs`. Type / Effort / Deps: feature / M / —. Flag: `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green).

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-29, amended 2026-11-29 (the `resolution:` citation rule); no AD moves. The blocking step that runs this check in CI is steward Story 155.1's.

## Boundaries & Constraints

**Always:**
- Write each fixture case first and run it on the unchanged source: it must fail, and the exit code is recorded in the Spec Change Log.
- Reuse the public predicate `verified_line_cites`; one rule for writer and reader.
- Read every verdict from its exit code, never through a pipe.
- Run both suites of the station before each commit; read every verdict from its exit code, never through a pipe.
- Before a push: `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`; never `PYFORGE_PREFLIGHT_SKIP=1` on this branch.

**Never:**
- Never fail a line dated before the cutoff.
- Never rewrite a ledger row to make the check pass; a row that fails is fixed by its owning station's Story or reopened.
- Never import a station package beyond doctor's own.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `deferred-work-check` judges `verified:` lines by `verified_line_cites` and a cutoff, and reads no `resolution:` line, so 365 of the 486 resolution lines dated 2026-11-29 cite neither a path:line nor a commit
**When** a `resolution:` line dated on or after `RESOLUTION_CITATION_CUTOFF` (the landing date) is held to its verdict: `fixed:` a path:line or a commit SHA plus a test node; `already fixed:` a path:line or a commit SHA; `obsolete:` a path:line, a commit SHA or a backticked command with its exit code; `duplicate of DW-<id>` an existing target id plus one cited fact; any other verdict word one cited fact
**Then** a fixture ledger with a bare "re-checked against the tree" resolution line FAILs as `resolution-line-uncited`, naming the row, its verdict and what is missing, and the evidence-carrying lines of commit `7782858300` pass
**And** older resolution lines are grandfathered and counted in the OK finding, `deferred-work-check` exits 0 on `main`, and the doctor package and live-tree suites exit 0

- **AC1 — The fixture cases fail before and pass after.** Expected: exit 0 (and exit 1 on the unchanged source, recorded).

  ```bash
  pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py -q -k resolution
  ```

- **AC2 — Main stays green on its own ledgers.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild deferred-work-check
  ```

- **AC3 — The check code is in the contract.** Expected: prints 1 or more, exit 0.

  ```bash
  grep -c 'resolution-line-uncited' _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  ```

- **AC4 — Doctor's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-test
  ```

- **AC5 — Doctor's suites pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-doctor pyforge-doctor-live-test
  ```

- **AC6 — Lint and types pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild lint-types
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-doctor DOCTOR-CAP-29 (amended 2026-11-29); no AD moves.
- Dream: `docs/dreams/pyforge-doctor.md`, the 2026-11-29 entry "a resolved row carries its proof, and its fix survives the branch".
- Rulings: the operator's rulings of 2026-11-29, recorded in section 1 of the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md` (its section 6 names this item and its done-criteria).
- Epic: Epic 77, minted with this story.
- Ledger key: `77-1-deferred-work-check-holds-a-resolution-line-to-the-evidence-its-verdict-needs`.
- Landing: branch `harness-parity-gates`, one PR for Phases 1 and 2 (rulings D5 and D25); one writer at a time.
- Spec surface: every Spec that `spec-surface-check` names for a path this story moves gets its memlog line and a scoped stamp (AGENTS.md pre-PR checklist item 5).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-11-29: minted in the planning commit of branch `harness-parity-gates` from the station Dream's entry of that date and the operator's rulings it names. Status `draft` until the operator's planning review (ruling D4, Step 2) approves the chain; nothing is implemented.
- 2026-11-29: the operator approved the chain at the Step 2 planning review ("Chain approved", after the review fixes of commit c271e119fb); status `ready-for-dev`. The ledger key stays `backlog`: the story-spec ladder is not mapped onto the ledger (CHAIN-STANDARD § 4).
- 2026-11-30: implemented on branch `harness-parity-gates` (Step 3). Red first, on the unchanged `chain.py`: `pytest tests/unit/test_sources_chain_deferred_work.py -k resolution` exit 1 (24 failed) and AC1's `pytest tests/unit/test_live_sources_chain_deferred_work.py -k resolution` exit 1 (1 failed; the main-green case passes vacuously before the check exists). Green: both exit 0. AC2 `deferred-work-check` exit 0 (539 pre-cutoff resolution lines grandfathered); AC4 `pyforge-doctor-test` exit 0 (2847 passed); AC5 `pyforge-doctor-live-test` exit 0 (1546 passed). Status `in-review` until the independent code review (Step 4).
  - Where the cases live: the synthetic fixture cases are in the package half, `test_sources_chain_deferred_work.py`, because `tests/meta/test_package_half_is_the_oracle.py` requires an unmarked module to name every check code. AC1's live-tree file holds the two cases that read the repository: the audit commit's 80 evidence lines (copied into `tests/fixtures/chain/resolution-lines-7782858300.txt`) and `main`'s own ledgers.
  - The cutoff is 2026-11-30. Measured with the shipped rule, 373 of the lines dated 2026-11-29 would fail. Undated resolution lines are neither failed nor counted, as undated `verified:` lines are.
  - `fixed:` needs a path:line or SHA plus a test node. A full test node also matches the `path::symbol` form, so the location is judged on the text with every test node taken out: one test node is not two citations. A test file without a node is not a node.
  - A `duplicate of` target is looked up in every station's tracked ledger. When a ledger cannot be read, no target is judged, so a partial id set never reports a target as missing.
  - One of the 80 audit lines is a real catch: steward `DW-FU-7-2-2` reads `duplicate of DW-FU-10-2-3`, and no tracked row has that heading. `DW-FU-10-2-3` was the Tier-3 id of steward `DW-10-2-3`, a different finding, before promotion. The line is dated 2026-11-29, so it is grandfathered. Story 42.2 carries a steward row for it. No ledger line was rewritten.
  - `report-schema.json` is unchanged. Its `check` is an open string with no list of codes, and `verified-line-uncited` is not listed there either. The code is registered in `contract.md`.
  - The doctor live suite also showed a chain gap: the chain's three new CAPs (doctor DOCTOR-CAP-102, steward `spec-pyforge-steward:STEWRD-CAP-186`, marshal `spec-pyforge-marshal:MARSHL-CAP-306`) had no rows in `docs/foundry/capability-ledger.yaml` (`test_capability_ledger_reports_no_fail_on_the_regenerated_ledger`). The rows were added by `pyforge steward cutover plan --append`, mode `rebuild`, defaulted 2026-11-30.
- 2026-11-30: status `done`, the last commit before the PR (the team record `flip-the-story-to-done-before-asking-to-merge`): the ledger key is promoted through the Tier-3 feed and `sprint-ledger-sync`, the epics.md Status line reads done, and the station's TEA matrix lists the story. The independent code review (Step 4) still judges it; a failed review sends it back to `in-progress` with its failures recorded here.
- 2026-11-30: `detectors-ci`'s cap-citation reds this file's bare cross-project citations in the change log above; they now read `spec-pyforge-steward:STEWRD-CAP-186` and `spec-pyforge-marshal:MARSHL-CAP-306`.

## Criteria from v6 epics.md (Story 77.1)

As an operator reading a closed deferred-work row,
I want its resolution line to cite the file, the commit or the command that proves it,
So that a closure no one can check fails the pull request that wrote it.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-doctor DOCTOR-CAP-29 (amended 2026-11-29); no AD moves
**Flag:** `flag-exempt: detector-or-gate` (a check that judges; a gated gate is a silent green)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_deferred_work.py`, `src/shared/packages/pyforge-doctor/tests/fixtures/chain/`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`, `src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json`
**Spec:** `planning-artifacts/specs/spec-77-1-deferred-work-check-holds-a-resolution-line-to-the-evidence-its-verdict-needs.md`
**Given** `deferred-work-check` judges `verified:` lines by `verified_line_cites` and a cutoff, and reads no `resolution:` line, so 365 of the 486 resolution lines dated 2026-11-29 cite neither a path:line nor a commit
**When** a `resolution:` line dated on or after `RESOLUTION_CITATION_CUTOFF` (the landing date) is held to its verdict: `fixed:` a path:line or a commit SHA plus a test node; `already fixed:` a path:line or a commit SHA; `obsolete:` a path:line, a commit SHA or a backticked command with its exit code; `duplicate of DW-<id>` an existing target id plus one cited fact; any other verdict word one cited fact
**Then** a fixture ledger with a bare "re-checked against the tree" resolution line FAILs as `resolution-line-uncited`, naming the row, its verdict and what is missing, and the evidence-carrying lines of commit `7782858300` pass
**And** older resolution lines are grandfathered and counted in the OK finding, `deferred-work-check` exits 0 on `main`, and the doctor package and live-tree suites exit 0
**Status:** done
