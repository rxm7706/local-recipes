---
title: '143.2: Where a station''s MCP code lives is one rule, and where each station keeps state is one page'
type: chore
ticket: 2
created: '2026-11-26'
status: done
story: 143-2-where-a-station-s-mcp-code-lives-is-one-rule-and-where-each-station-keeps-state-is-one-page
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/tests/meta/test_mcp_placement.py'
  - 'docs/reference/station-state.md'
  - 'docs/map.yaml'
  - 'docs/MAP.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Every portal ships the mounted MCP face, and two base packages also hold server code; no rule says which case is which. Where each station keeps state is written in no one place.

**Approach:** Amend canopy:AD-5 with a placement clause that states what the tree already does, and hold it with a live-tree test in steward's suite. Write `docs/reference/station-state.md` from a read of each station's stores and register it in the docs map. Unify nothing.

Ledger key: `143-2-where-a-station-s-mcp-code-lives-is-one-rule-and-where-each-station-keeps-state-is-one-page`.

### Living CAP citations

- spec-pyforge-unifying-strategy:UNIFY-CAP-4 (realized, no text change).
- canopy:AD-5 (amended 2026-11-26).

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never move MCP code or unify a store here.

## Acceptance Criteria

**Given** MCP placement has no stated rule and station state has no page
**When** canopy:AD-5 gains the placement clause, the test is added, and the page is written and registered
**Then** the test fails on a missing or second portal face, an undeclared base-package server, or an undeclared portal import; the page classifies each store
**And** no code moves

- **AC1 — The placement test passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_mcp_placement.py -q -m live_tree
  ```

- **AC2 — The docs map is consistent.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-guild docs-map-hygiene-check
  ```

</intent-contract>

## Review (2026-11-26)

Independent review by a fresh reviewer running `bmad-review`, given the diff and the stated intent only. Applied from the review: the placement test now reads `from pyforge import x` and import strings and finds a face at any depth; it still reads the face file alone, so an import made by a sibling portal module is not seen (warden's `tasks.py` imports its station by design). The state page was wrong on three points and is corrected: atlas's locks are a live guard in a sibling directory and are not derived; `atlas.duckdb` does not follow the data root; marshal's journals are in the project's Tier-3 store, not the loop home.

## Criteria from v6 epics.md (Story 143.2)

As someone adding a station, or backing one up,
I want one rule for where MCP code lives and one page for where each station keeps state,
So that I do not have to read eight packages to learn either.

**Type:** docs • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-unifying-strategy:UNIFY-CAP-4 (the service faces; realized, no text change); canopy:AD-5 (amended 2026-11-26: the placement clause)
**Flag:** none (`spec-feature-flag-governance` Q1: a decision written down, a test that holds it, and a reference page)
**Surface:** `src/shared/packages/pyforge-steward/tests/meta/test_mcp_placement.py`, `docs/reference/station-state.md`, `docs/map.yaml`, `docs/MAP.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/architecture-pyforge-steward-2026-07-25/architecture-pyforge-steward-2026-07-25.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/oracle-map.md`
**Spec:** `planning-artifacts/specs/spec-143-2-where-a-station-s-mcp-code-lives-is-one-rule-and-where-each-station-keeps-state-is-one-page.md`
**Given** canopy:AD-5 says each station's MCP app is mounted from its portal, two base packages also hold server code with no rule saying why, and no page says where each station keeps state
**When** canopy:AD-5 gains a placement clause, a live-tree test holds it, and `docs/reference/station-state.md` is written and registered
**Then** the test fails when a station has no portal face or two, when a base package outside the declared two ships an `mcp/` package, or when a portal face other than atlas's imports its station; and the page names each station's stores as a record or derived, with what rebuilds or backs each up
**And** no code moves, and the docs map lists the new page
**Status:** done
