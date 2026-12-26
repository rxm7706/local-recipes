---
story: 33.15
spec: cursor-native-tier-map
status: done
type: chore
ticket: 15
---

# Story 33.15 — The tier map names Cursor models before any unattended drain

Implements `spec-cursor-native-tier-map` CAP-1 and CAP-2. Executor is this
Cursor IDE. Do not `marshal factory drain` this story.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `ca927971a2` (2026-09-13, "Merge pull
request #1328 from rxm7706/marshal-33-15"). Ledger row
`33-15-the-tier-map-names-cursor-models-before-any-unattended-drain: done`. **Verification:** the station's
`verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 33.15)

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-cursor-native-tier-map CAP-1, CAP-2 • spec-dispatch-tier-routing-fails-safe CAP-1 (unchanged)
**Surface:** the eight `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/marshal-policy.toml` files; `spec-cursor-native-tier-map/`
**difficulty:** medium
**Given** harness_preference is `["cursor"]` and the maps still say bare `sonnet`/`opus` after the 2026-09-12 fail-safe revert
**When** this story lands
**Then** every easy/medium/heavy stage is an inline table `{ harness = "cursor", model = "…" }` with model in `{composer-2.5, composer-2.5-fast, grok-4.6}`; stations that already carry a Cursor cost catalog also declare `grok-4.6` from the 2026-08-30 snapshot
**And** no bare Cursor model string remains in those maps
**And** existing provider-mismatch tests stay green
**And** this story is implemented from Cursor (this IDE), not via `marshal factory drain`

## Covers

The entry covers `MARSHL-CAP-78`.
