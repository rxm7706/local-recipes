---
title: "Story 10-1: Restore atlas dependency completeness"
type: feature
ticket: 1
created: "2026-07-27"
status: done
recovery_tier: 3
recovery_source: "tickets.toml"
recovery_date: "2026-08-04"
---

<!-- RECOVERED 2026-08-04 Tier 3 (tickets.toml-derived Intent + ACs). Promote to full spec after initial stories land. -->

## Intent
Ensure all 31/31 shipped story specs are promoted to tracked _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/; audit tooling that flagged 'missing' specs.

## Acceptance Criteria

- All 32 original specs (2 originals + 30 tickets.toml regenerated) are in _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/
- Epic 10 stories 10-1..10-6 have spec files
- Dashboard gap-count reflects reality (not nested the initiative ticket dirs miscounted as story specs)

## Notes
This spec was recovered from tickets.toml after Epic 10 was added (2026-07-27) post-atlas's initial 2026-07-25 reconciliation. Promote to full narrative spec + ACs matrix once implementation begins.

## Verification

**Commands:**
- `pixi run -e pyforge-atlas kedro-test` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).
- `pixi run -e pyforge-atlas kedro-catalog-check` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `5d9e598c2c` (2026-08-15, "Story 10.1:
bmad-method-version-drift Source (ATLAS-CAP-1)"); also `d50fa325b1` (2026-08-08, "herald: Story 10.1/10.3/10.6 —
notice storage, redirects, lifecycle"). Ledger row
`10-1-restore-atlas-dependency-completeness-so-the-suite-can-collect: done`. **Verification:** the station's
`verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `shipped` → `done` (ledger row `10-1-restore-atlas-dependency-completeness-so-the-suite-can-collect: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 10.1)

As the operator,
I want the pyforge-atlas package to declare every module it imports,
So that the test suite collects at all.

**Acceptance Criteria:**

**Given** a resolved `pyforge-atlas` environment
**When** `kedro-test` runs
**Then** collection completes with zero import errors.

- **Findings:** AUD-ATLAS-010, AUD-ATLAS-013.
- **Mode:** DEV (direct).
- **Verify gate:** `kedro-test` collects.
- **Depends on:** none (BLOCKER — everything else in the epic waits on it).
- **DELIVERED (2026-07-27):** 15 runtime dependencies declared from an AST-derived
  import inventory in `pixi.toml` + `pyproject.toml`. `boring_semantic_layer` was
  deliberately EXCLUDED as PyPI-only (no conda-forge feedstock) and is carried as a
  known gap rather than silently vendored. 17 collection errors → 781 passed.
