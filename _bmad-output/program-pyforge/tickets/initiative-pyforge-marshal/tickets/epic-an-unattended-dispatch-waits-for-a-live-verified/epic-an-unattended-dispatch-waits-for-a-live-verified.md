---
type: epic
title: "An unattended dispatch waits for a live-verified hook (spec-pyforge-marshal CAP-306)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-306]
sources: []
companions: []
after: []
status: done
risk: low
---

# An unattended dispatch waits for a live-verified hook (spec-pyforge-marshal MARSHL-CAP-306)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date, "an unattended dispatch waits for a live-verified hook", on the operator's rulings D8, D9, D17 and D21 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 4 and 6, Phase 2 item 13b). Every station dispatches to Cursor by default, and on four of the six first-class harnesses the session hook fails open or is not registered. One PR with doctor Epic 77, steward Epics 155 and 156 and scribe Epic 42.

**HARD boundaries:**
- The gate reads marshal's own dispatch profiles; the `hook_live_verified` field is written only by the live-verification step (steward Story 156.5), and a repo overlay may clear it, never set it (AD-27).
- No new exit code: the refusal is `MRS-DISP-003`'s.
- The binary and authcheck walk and `--harness` precedence (MARSHL-CAP-165, MARSHL-CAP-246) are otherwise unchanged; an interactive session is not gated.
- `flag-exempt: detector-or-gate`; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date, "an unattended dispatch waits for a live-verified hook", on the operator's rulings D8, D9, D17 and D21 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 4 and 6, Phase 2 item 13b).

## Requirements

- MARSHL-CAP-306: an unattended dispatch runs only on a harness whose deny hook is live-verified

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-306 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 135` (ledger key `epic-135`: done).
