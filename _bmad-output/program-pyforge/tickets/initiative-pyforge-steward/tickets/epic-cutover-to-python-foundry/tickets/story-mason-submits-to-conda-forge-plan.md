---
title: '44.9: Mason submits to conda-forge'
type: feature
ticket: 9
created: '2026-09-18'
status: blocked
flag:
  key: pyforge.steward.cutover_mason_submit
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "A stays the root of record; mason's submit targets stay as today (dry-run without --yes)"
  cleanup: 90 days after ON in every environment (Q4)   # retrofit block (spec-feature-flag-governance CAP-7, operator ruling R6 of 2026-10-26): the key joins the tree when this story builds
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `submit` targeting staged-recipes or the bot fork and `update` targeting the feedstock maintainer-edit path from foundry

**Approach:** an agent-opened PR never targets `local-recipes`.

## Boundaries & Constraints

**Always:**
- The contract is the story body in `epics.md` (Intent, Surface, Given/When/Then).
- Filename is exactly `spec-44-9-mason-submits-to-conda-forge.md` (CHAIN-STANDARD §5).

**Never:**
- Do not mint a new story or change `epics.md` numbering.
- Do not hand-edit `sprint-status-ledger.yaml`.
- Do not touch `recipes/`.
- Do not flip ledger key `44-9-mason-submits-to-conda-forge` off `blocked` (operator confirmation required).
- Do not dispatch outward Foundry/archive/conda-forge work without operator confirmation.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| the submit path **When** an agent submits **Then** the target is staged-recipes or the bot fork, never `local-recipes` (asserted in a test on the submit path),… | an agent submits **Then** the target is staged-recipes or the bot fork, never `local-recipes` (asserted in a test on th… | the target is staged-recipes or the bot fork, never `local-recipes` (asserted in a test on the submit path), and feedstock updates use the maintainer-edit path | fail loud; never silent skip |

</intent-contract>

## Binding

Parent Spec capability: `fnd:CUTOVR-CAP-6`.
Surface: named on the story in epics.md
Ledger key: `44-9-mason-submits-to-conda-forge`.
Ledger status at mint (unchanged): `blocked`.
Minted 2026-09-18 from `epics.md` so `marshal factory dispatch` can resolve `spec-44-9-mason-submits-to-conda-forge.md`.

## Epic excerpt

As a platform operator,
I want `submit` targeting staged-recipes or the bot fork and `update` targeting the feedstock maintainer-edit path from foundry,
So that an agent-opened PR never targets `local-recipes`.

**Type:** feature • **Effort:** M • **Deps:** S-44.6, S-44.8 • **FR/AD:** fnd:CUTOVR-CAP-6 • fnd:AD-4, fnd:AD-9, fnd:AD-11 • CLAUDE.md Rule 1 / Rule 2 (Mason)
**Outward (`fnd:AD-9`):** opens pull requests against conda-forge — held `blocked`; dispatched only on the operator's explicit confirmation.
**Given** the submit path **When** an agent submits **Then** the target is staged-recipes or the bot fork, never `local-recipes` (asserted in a test on the submit path), and feedstock updates use the maintainer-edit path

## Criteria from v6 epics.md (Story 44.9)

As a platform operator,
I want `submit` targeting staged-recipes or the bot fork and `update` targeting the feedstock maintainer-edit path from foundry,
So that an agent-opened PR never targets `local-recipes`.

**Type:** feature • **Effort:** M • **Deps:** S-44.6, S-44.8 • **FR/AD:** fnd:CUTOVR-CAP-6 • fnd:AD-4, fnd:AD-9, fnd:AD-11 • CLAUDE.md Rule 1 / Rule 2 (Mason)
**Outward (`fnd:AD-9`):** opens pull requests against conda-forge — held `blocked`; dispatched only on the operator's explicit confirmation.
**Given** the submit path **When** an agent submits **Then** the target is staged-recipes or the bot fork, never `local-recipes` (asserted in a test on the submit path), and feedstock updates use the maintainer-edit path

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-6`. Restored on the evidence of `archive-v6/epics.md` line 2887, the archived Story 44.9's `**FR/AD:**` field: fnd:CAP-6 • fnd:AD-4, fnd:AD-9, fnd:AD-11 • CLAUDE.md Rule 1 / Rule 2 (Mason)
