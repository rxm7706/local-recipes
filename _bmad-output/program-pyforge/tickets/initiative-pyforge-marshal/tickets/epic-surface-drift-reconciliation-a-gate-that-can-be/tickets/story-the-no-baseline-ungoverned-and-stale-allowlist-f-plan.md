---
title: '13.3: The no-baseline, ungoverned and stale-allowlist findings are cleared'
type: chore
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

**Problem:** As the operator, I want the 27 mechanically-clearable findings dispositioned, So that what remains is only the drift that needs real judgment.

**Approach:** See Surface / Given-When-Then in tickets.toml.

Ledger key: `13-3-the-no-baseline-ungoverned-and-stale-allowlist-findings-are-cleared`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: change / M / S-13.1.

### Living CAP citations

- Cited from tickets.toml: FR-166

## Acceptance Criteria

- Given S-13.1's scoped stamp When the 24 `[no-baseline]` specs are registered Then each is stamped individually, and no `[drift]` finding disappears as a side effect — verified by diffing the finding set before and after And the two `[ungoverned]` files (`docs/governance/spec-pyforge-charter/{the initiative ticket,.memlog.md}`) are given a surface or an allowlist entry, with the choice recorded (this is the Spec's own open question — the Charter defines the chain this detector polices) And the `[stale-allowlist]` entry `pixi.toml` is removed And anything that cannot be honestly cleared is filed as deferred work with its reason, never suppressed

## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or change a plan's `status` by hand.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| S-13.1's scoped stamp | the 24 `[no-baseline]` specs are registered | each is stamped individually, and no `[drift]` finding disappears as a side effe | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 13.3 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `b3b2892297` (2026-08-08, "marshal 13.3 +
13.4: the spec-surface gate goes green, honestly"). Ledger row
`13-3-the-no-baseline-ungoverned-and-stale-allowlist-findings-are-cleared: done`. **Verification:** the station's
`verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 13.3)

As the operator,
I want the 27 mechanically-clearable findings dispositioned,
So that what remains is only the drift that needs real judgment.

**Type:** change • **Effort:** M • **Deps:** S-13.1 • **FR/AD:** FR-166

**Acceptance Criteria:**

**Given** S-13.1's scoped stamp
**When** the 24 `[no-baseline]` specs are registered
**Then** each is stamped **individually**, and no `[drift]` finding disappears as a side effect
— verified by diffing the finding set before and after
**And** the two `[ungoverned]` files (`docs/governance/spec-pyforge-charter/{the initiative ticket,.memlog.md}`)
are given a surface **or** an allowlist entry, with the choice recorded (this is the Spec's own
open question — the Charter defines the chain this detector polices)
**And** the `[stale-allowlist]` entry `pixi.toml` is removed
**And** anything that cannot be honestly cleared is filed as deferred work with its reason,
never suppressed

## Covers

The entry covers `MARSHL-REQ-188` (FR-166).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-CAP-237`. Restored: `MARSHL-CAP-237` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-188`, which Story 13.3 covers.
