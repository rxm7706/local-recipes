---
title: Marshal's capabilities become named, typed tools
type: feature
ticket: 1
created: '2026-08-23'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
warnings: []
baseline_revision: 0c9c17ecb5
---

<intent-contract>

## Intent

**Problem:** Marshal's factory capabilities are CLI-first and not exposed as a governed, typed tool surface (FR-153); clone-surviving registration exists via `marshal init`'s rendered `.mcp.json` (FR-154 mechanism already covered) but capabilities are not named tools with typed args and structured answers.

**Approach:** Add a `pyforge/marshal/mcp/` (or tools) module that exposes marshal CLI capabilities as named tools with typed arguments and structured answers, registered per-home via the existing rendered `.mcp.json` pattern — never a machine-absolute hand edit.

## Acceptance Criteria

- Marshal capabilities are exposed as named tools with typed arguments and structured answers (FR-153).
- Per-home registration uses the existing rendered `.mcp.json` pattern from `marshal init` — no machine-absolute hand edits (FR-154).
- Fixture-covered; does not claim FR-155/156 parity gates (Story 18.2).

## Boundaries & Constraints

**Never:** Implement Story 18.2 parity/coverage gates. Never hand-edit absolute paths into `.mcp.json`. Never `scripts/bmad-switch`. Finalize marshal ledger only.

</intent-contract>

## Code Map

- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/mcp/` (or tools module) — named typed tools
- Existing `marshal init` rendered `.mcp.json` registration pattern
- Unit/meta tests under `pyforge-marshal/tests/`

## Verification

- `pixi run --frozen -e pyforge-marshal` relevant unit/meta tests green
- Tool registration survives clone pattern (fixture)
- CI: detectors, linter, package tests

## Auto Run Result

Status: done
PR: https://github.com/rxm7706/local-recipes/pull/668
Merge SHA: 657c6bbe1ea80539805633808057a67b48d62968
Tests: `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests -q -m "not slow"` — 5840 passed, 12 deselected

## Criteria from v6 epics.md (Story 18.1)

**Type:** feature • **Effort:** L • **Deps:** none • **FR/AD:** FR-153, FR-154 (mechanism already covered — marshal init's rendered .mcp.json) — realizes spec-agent-tool-surface CAP-1, CAP-2
**Surface:** new `pyforge/marshal/mcp/` (or tools module), rendered per-home registration
**Given** marshal's CLI surface **Then** its capabilities are exposed as named tools with
typed arguments and structured answers, registered per-home via the existing rendered
`.mcp.json` pattern — never a machine-absolute hand edit.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-21`, `MARSHL-CAP-22`, `MARSHL-REQ-175` (FR-153) and `MARSHL-REQ-176` (FR-154). Restored: `MARSHL-CAP-21` from `archive-v6/epics.md` line 3254 (Story 18.1's `**FR/AD:**` line: `spec-agent-tool-surface CAP-1`); `MARSHL-CAP-22` from `archive-v6/epics.md` line 3254 (Story 18.1's `**FR/AD:**` line: `CAP-2`); `MARSHL-REQ-175` from `archive-v6/epics.md` line 3254 (Story 18.1's `**FR/AD:**` line: `FR-153`); `MARSHL-REQ-176` from `archive-v6/epics.md` line 3254 (Story 18.1's `**FR/AD:**` line: `FR-154`).
