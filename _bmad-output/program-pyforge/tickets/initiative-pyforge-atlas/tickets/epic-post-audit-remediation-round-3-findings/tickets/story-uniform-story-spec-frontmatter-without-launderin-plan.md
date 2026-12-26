---
title: "Story 10-3: Uniform story-spec frontmatter + recovery documentation"
type: feature
ticket: 3
created: "2026-07-27"
status: done
recovery_tier: 3
recovery_source: "tickets.toml"
recovery_date: "2026-08-04"
---

<!-- RECOVERED 2026-08-04 Tier 3 (tickets.toml-derived Intent + ACs). Promote to full spec after initial stories land. -->

## Intent
Standardize frontmatter across all recovered/promoted specs (origin source, recovery tier, date); update CLAUDE.md example.

## Acceptance Criteria

- All story specs carry consistent YAML frontmatter (title, type, created, status, recovery source)
- CLAUDE.md 'story-specs-are-durable' section documents all 3 tiers + provenance comment format
- Warden exemplar is current and documented

## Notes
This spec was recovered from tickets.toml after Epic 10 was added (2026-07-27) post-atlas's initial 2026-07-25 reconciliation. Promote to full narrative spec + ACs matrix once implementation begins.

## Verification

**Commands:**
- `pixi run -e pyforge-atlas kedro-test` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).
- `pixi run -e pyforge-atlas kedro-catalog-check` — expected: pass (this station's own verify suite; backfilled generically, no per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `10-3-uniform-story-spec-frontmatter-without-laundering-provenance: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `shipped` → `done` (ledger row `10-3-uniform-story-spec-frontmatter-without-laundering-provenance: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 10.3)

As a maintainer,
I want the story specs to carry consistent frontmatter,
So that they are machine-readable — without rewriting recovered originals.

**Acceptance Criteria:**

**Given** 32 story specs, 12 of them verbatim recovered originals
**When** frontmatter is applied
**Then** the 20 authored specs are uniform
**And** the 12 recovered originals keep their original form, with the exception documented.

- **Findings:** AUD-ATLAS-045 (decision), AUD-ATLAS-048.
- **Mode:** DEV (direct).
- **Verify gate:** spec-surface check.
- **Depends on:** I0.
- **DELIVERED (2026-07-27):** the audit's blanket `status: shipped` stamp was REVERSED
  for the 12 recovered originals — provenance over uniformity, per
  `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/README.md`. Rewriting a verbatim recovered artifact to satisfy a
  linter destroys the only evidence of what was actually written. Catalog-entry counts
  corrected 73 → 86 in spec-2-2/spec-3-6.
