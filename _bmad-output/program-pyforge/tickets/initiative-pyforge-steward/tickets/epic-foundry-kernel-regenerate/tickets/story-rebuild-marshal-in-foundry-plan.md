---
title: 'Rebuild marshal in foundry'
type: feature
ticket: 4
created: '2026-09-13'
status: done
context: []
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** Launch needs one real dispatch on the foundry remote, not a
folded marshal tree.

**Approach:** Regenerate `pyforge marshal` cursor-native dispatch (CLI +
MCP). Thin oracle plus one foundry-remote dispatch. Extra `MRS-DISP-*`
wait for 44.14.

## Boundaries & Constraints

**Always:**
- Verb remains `pyforge marshal`.
- `cutover_root` stays `local-recipes`.

**Never:**
- Never fold `src/shared/packages/pyforge-marshal`.
- Never claim the kernel is debt-free.

</intent-contract>

## Acceptance Criteria

1. One marshal dispatch against the foundry remote is green.
2. STEWRD-CAP-1 marshal slice is green.
3. `cutover_root` is still `local-recipes`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `aee221edae` (2026-09-13, "Mark foundry Story 54.4 and epic-54 done."). Ledger row `54-4-rebuild-marshal-in-foundry: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-foundry-kernel-regenerate/tickets/story-rebuild-marshal-in-foundry-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/sprint-status-ledger.yaml`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 54.4)

As a platform operator,
I want `pyforge marshal` regenerated in foundry with cursor-native
dispatch, CLI and MCP,
So that one foundry-remote dispatch proves the kernel.

**Type:** feature • **Effort:** L • **Deps:** S-54.3 • **FR/AD:** spec-foundry-regenerate-not-fold
STEWRD-CAP-4; fnd:CUTOVR-CAP-11
**Given** foundry steward is green **When** this story lands **Then** one
marshal dispatch against the foundry remote plus the STEWRD-CAP-1 marshal slice
are green
**And** `MRS-DISP-*` corners not in the thin list stay on local-recipes
until 44.14
**And** `pyforge.cutover_root` is still `local-recipes`
**And** the STEWRD-CAP-1 marshal cases have an A/B row that is not `diverge` (`ab-sync.md`)
**Status:** done
