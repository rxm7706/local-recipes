---
title: '64.2: PyForge publishes its Frame conformance profile'
type: chore
ticket: 2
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

**Problem:** §7 requires every implementation to publish a profile and PyForge has none

**Approach:** the profile states all ten §7 items for the in-repo reader (reads Markdown, writes none, resolves no composition, `visibility` is declared intent, `specification: draft-mcandrew-frame-spec-00`) and declares under §9 that no trust configuration exists yet

## Boundaries & Constraints

**Always:**
- The contract is the story body in `tickets.toml` (Intent, Surface, Given/When/Then).
- Filename is exactly `spec-64-2-pyforge-publishes-its-frame-conformance-profile.md` (CHAIN-STANDARD §5).

**Never:**
- Do not mint a new story or change `tickets.toml` numbering.
- Do not hand-edit `sprint-status-ledger.yaml`.
- Do not touch `recipes/`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| §7 requires every implementation to publish a profile and PyForge has none | this story lands | the profile states all ten §7 items for the in-repo reader (reads Markdown, writes none, resolves no composition, `visibility` is declared intent, `specification: draft-mcandrew-frame-spec-00`) and d… | fail loud; never silent skip |
| And-clause from tickets.toml | when the story lands | upstream `validate_frame.py --check-profile` at the pinned SHA accepts it via `frame-upstream-check` | n/a |

</intent-contract>

## Binding

Parent Spec capability: `named on the story in tickets.toml`.
Surface: `docs/foundry/frames/conformance-profile.yaml`, `docs/foundry/frames/README.md` § Conformance profile.
Ledger key: `64-2-pyforge-publishes-its-frame-conformance-profile`.
Ledger status at mint (unchanged): `done`.

## Epic excerpt

**Type:** docs • **Effort:** S • **Deps:** S-64.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-6 (d); Constraint STEWRD-CAP-6
**Surface:** `docs/foundry/frames/conformance-profile.yaml`, `docs/foundry/frames/README.md` § Conformance profile.
**Given** §7 requires every implementation to publish a profile and PyForge has none
**When** this story lands
**Then** the profile states all ten §7 items for the in-repo reader (reads Markdown, writes none, resolves no composition, `visibility` is declared intent, `specification: draft-mcandrew-frame-spec-00`) and declares under §9 that no trust configuration exists yet
**And** upstream `validate_frame.py --check-profile` at the pinned SHA accepts it via `frame-upstream-check`
**Status:** backlog

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `7d4b6ed6ba` (2026-09-16, "steward: open
STEWRD-CAP-5 (pyforge-guild env) and STEWRD-CAP-6 (Frame draft re-grounding); land 64.1+64.2"). Ledger row
`64-2-pyforge-publishes-its-frame-conformance-profile: done`. **Verification:** the station's `verify_commands` ran in
the landing session; the durable record here is git only — see the landing commit(s) above. **Follow-up review
recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 64.2)

**Type:** docs • **Effort:** S • **Deps:** S-64.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-6 (d); Constraint STEWRD-CAP-6
**Surface:** `docs/foundry/frames/conformance-profile.yaml`, `docs/foundry/frames/README.md` § Conformance profile.
**Given** §7 requires every implementation to publish a profile and PyForge has none
**When** this story lands
**Then** the profile states all ten §7 items for the in-repo reader (reads Markdown, writes none, resolves no composition, `visibility` is declared intent, `specification: draft-mcandrew-frame-spec-00`) and declares under §9 that no trust configuration exists yet
**And** upstream `validate_frame.py --check-profile` at the pinned SHA accepts it via `frame-upstream-check`
**Status:** done
