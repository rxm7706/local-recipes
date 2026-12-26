---
title: '14.6: The installer is driven on purpose, and a no-op apply is a refusal'
type: feature
ticket: 6
created: '2026-09-18'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent


## Boundaries & Constraints

**Always:**
- The contract is the story body in `tickets.toml` (Intent, Surface, Given/When/Then).
- Filename is exactly `spec-14-6-the-installer-is-driven-on-purpose-and-a-no-op-apply-is-a-refusal.md` (CHAIN-STANDARD §5).

**Never:**
- Do not mint a new story or change `tickets.toml` numbering.
- Do not hand-edit `sprint-status-ledger.yaml`.
- Do not touch `recipes/`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| And-clause from tickets.toml | when the story lands | an installer exit 0 that left zero changed paths is reported `ok=False` with failure-modes.md trap 12 named (the 2026-09-06 first apply was exactly that silent no-op), never a green. | n/a |

</intent-contract>

## Binding

Parent Spec capability: `named on the story in tickets.toml`.
Surface: `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py` (apply path), release catalogs
Ledger key: `14-6-the-installer-is-driven-on-purpose-and-a-no-op-apply-is-a-refusal`.
Ledger status at mint (unchanged): `done`.

## Epic excerpt


## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `0286066638` (2026-09-06, "feat(steward):
STEWRD-CAP-14 — the apply drives the installer on purpose and refuses a zero-diff exit 0 (Story 14.6)"). Ledger row
`14-6-the-installer-is-driven-on-purpose-and-a-no-op-apply-is-a-refusal: done`. **Verification:** the station's
`verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 14.6)

