---
title: '40.1: One canonical tickets.toml, with landed story identity preserved'
type: chore
ticket: 1
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As a fleet operator, I want `epics-genesis-installer.md` merged into one `tickets.toml` and archived rather than deleted, with every already-landed story key unchanged, So that the second epics document stops existing without rewriting delivered history.

**Approach:** See Surface / Given-When-Then in tickets.toml.

Ledger key: `40-1-one-canonical-epics-md-with-landed-story-identity-preserved`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / M / —.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-115` ← `spec-genesis-installer-name-retirement CAP-1`.

## Acceptance Criteria

- Given a second epics document existed alongside the canonical one When this story lands Then one `tickets.toml` remains and the old file is archived, not deleted And every `status=done` key is identical after the rewrite; only backlog-only epics are free to be restructured

## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| a second epics document existed alongside the canonical one | this story lands | one `tickets.toml` remains and the old file is archived, not deleted | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 40.1 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `40-1-one-canonical-epics-md-with-landed-story-identity-preserved: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 40.1)

As a fleet operator,
I want `epics-genesis-installer.md` merged into one `tickets.toml` and archived rather than
deleted, with every already-landed story key unchanged,
So that the second epics document stops existing without rewriting delivered history.

**Type:** docs • **Effort:** M • **Deps:** — • **FR/AD:** spec-genesis-installer-name-retirement CAP-1, CAP-8
**Given** a second epics document existed alongside the canonical one **When** this story
lands **Then** one `tickets.toml` remains and the old file is archived, not deleted
**And** every `status=done` key is identical after the rewrite; only backlog-only epics are
free to be restructured
**Status:** done — shipped `a135cee4fc` (2026-08-08), whose own body records *"MARSHL-CAP-122 PASS:
all 59 `done` keys byte-identical to the pre-rewrite snapshot"*. **MARSHL-CAP-122 remains `partial:`
in the Spec** — the 2026-09-11 sweep did not re-derive the pre-rewrite snapshot, which
*"isn't preserved as a companion artifact"*, so today's ledger is consistent with the claim
holding rather than independently re-proven byte-for-byte

## Covers

The entry covers `MARSHL-CAP-115` and `MARSHL-CAP-122`.
