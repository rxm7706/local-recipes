---
title: '38.3: A permanent detector prevents recurrence'
type: feature
ticket: 3
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As a fleet operator, I want a later-added unmarked forward dependency caught in CI, So that recurrence costs a red check rather than a burned dev attempt plus review cycles.

**Approach:** See Surface / Given-When-Then in tickets.toml.

Ledger key: `38-3-a-permanent-detector-prevents-recurrence`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: feature / S / S-38.2.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-55` ← `spec-bmad-loop-forward-dependency-blindness CAP-3`.

## Acceptance Criteria

- Given the failure mode was discovered by burning compute When this story lands Then the detector self-registers (`detectors.py:227` → `("forward-dependency", "forward-dependency-check")`) and fails if a forward-dependent story is still `backlog` or `ready-for-dev` And it still reports on a red run, not only a green one

## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or change a plan's `status` by hand.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the failure mode was discovered by burning compute | this story lands | the detector self-registers (`detectors.py:227` → `("forward-dependency", "forwa | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 38.3 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `38-3-a-permanent-detector-prevents-recurrence: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 38.3)

As a fleet operator,
I want a later-added unmarked forward dependency caught in CI,
So that recurrence costs a red check rather than a burned dev attempt plus review cycles.

**Type:** feature • **Effort:** S • **Deps:** S-38.2 • **FR/AD:** spec-bmad-loop-forward-dependency-blindness CAP-3
**Given** the failure mode was discovered by burning compute **When** this story lands
**Then** the detector self-registers (`detectors.py:227` → `("forward-dependency",
"forward-dependency-check")`) and fails if a forward-dependent story is still `backlog` or
`ready-for-dev`
**And** it still reports on a red run, not only a green one
**Status:** done — shipped with S-38.1; re-homed into `pyforge.doctor.sources.deps` by
`2e24406414` (Story 6.9), old script deleted by `c698d4b1ad`. Verified 2026-09-11: live
sweep reports 1 measured / 0 partial / 7 no-dispatch / 0 unmeasured, none silently clean;
`test_sources_deps_forward_dependency.py` 24/24

## Covers

The entry covers `MARSHL-CAP-55`.
