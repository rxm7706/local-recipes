---
title: '46.2: The canonical context bundle is digest-pinned'
type: feature
ticket: 2
created: '2026-09-18'
status: done
flag:
  key: pyforge.marshal.context_bundle_digest
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "the context bundle is rendered without a digest pin, as today"
  cleanup: 90 days after ON in every environment (Q4)   # retrofit block (spec-feature-flag-governance CAP-7, operator ruling R6 of 2026-10-26): the key joins the tree when this story builds
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As an operator running mixed harnesses, I want a canonical, digest-pinned context bundle extending Story 28.8's declaration half, So that every harness opens on identical bytes and prefix stability — the only portable cache — holds across Claude, Cursor, Copilot, Gemini, and Devin.

**Approach:** the 28.8 context-declaration surface extended to a canonical bundle with a recorded digest; a compare surface two harnesses can be checked against.

Ledger key: `46-2-the-canonical-context-bundle-is-digest-pinned`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: feature / M / —.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-192 (story slice MARSHL-CAP-192(b) of the reminted MARSHL-CAP-192). Fold remint: `spec-marshal-token-economy` CAP-19 → MARSHL-CAP-192 (`spec-marshal-token-economy` absorbed).
- Living: `spec-pyforge-marshal MARSHL-CAP-192` ← `spec-marshal-token-economy CAP-19`.

## Acceptance Criteria

- Given two harnesses on the same commit When each assembles its opening context Then the bundles compare byte-identical by digest And a drift in either assembly is a named finding, not a silent divergence

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.
- Do not cite absorbed `spec-marshal-token-economy` CAP-19..24 as living numbers; use MARSHL-CAP-192..197.
- Do not flip the parent Dream to `realized` (benchmark artifact is the realized-guard).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| two harnesses on the same commit | each assembles its opening context | the bundles compare byte-identical by digest | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 46.2 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding added 2026-09-19).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding added 2026-09-19).

## Spec Change Log

- 2026-11-10 -- frontmatter `status` `backlog` -> `done` (marshal Story 114.1, the cutover-readiness audit's story-spec drift): the ledger key has read `done` since 2026-09-24 (`0ba6c15cff`); the landing left this spec behind. No contract change.

## Criteria from v6 epics.md (Story 46.2)

As an operator running mixed harnesses,
I want a canonical, digest-pinned context bundle extending Story 28.8's
declaration half,
So that every harness opens on identical bytes and prefix stability — the only
portable cache — holds across Claude, Cursor, Copilot, Gemini, and Devin.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-marshal-token-economy CAP-19(b)
**Surface:** the 28.8 context-declaration surface extended to a canonical bundle
with a recorded digest; a compare surface two harnesses can be checked against.
**Given** two harnesses on the same commit
**When** each assembles its opening context
**Then** the bundles compare byte-identical by digest
**And** a drift in either assembly is a named finding, not a silent divergence
**Status:** done
