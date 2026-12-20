---
type: epic
title: "The Cursor pilot runs under the same gates (spec-pyforge-steward CAP-186; CAP-159, CAP-165 and CAP-183 amended)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-69, STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-175, STEWRD-CAP-183, STEWRD-CAP-186]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Cursor pilot runs under the same gates (spec-pyforge-steward STEWRD-CAP-186; STEWRD-CAP-159, STEWRD-CAP-165 and STEWRD-CAP-183 amended)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date, "the gates bind every machine and every PR, and the Cursor pilot runs under them", on the operator's rulings D3, D8, D10, D14, D21, D22, D24 and D29 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 3 and 6, Phase 2). These are the prerequisites of the one Cursor pilot, a small real burn-down of warden or doctor after this PR merges: a revert-test for each fixed row, a receipt for a full preflight, two traps of the last burn-down closed, and Cursor's deny surface made whole. One PR with doctor Epic 77, steward Epic 155, scribe Epic 42 and marshal Epic 135.

**HARD boundaries:**
- `prove-row` works in a scratch worktree, writes no row and leaves nothing behind.
- The receipt is posted only by a full green run on a clean tree, never by a skip.
- A harness's live verification is written into marshal's dispatch profile for it (`hook_live_verified`) only from a live denial, and only by Story 156.5; a `session_denials` change is a governance act landed with its PR.
- A tracked MCP config lists no submission tool until that harness's MCP denial is live-verified (D10); for Cursor, Story 156.5's live MCP denial meets that, so `.cursor/mcp.json` lists the full set (D29).
- No `pixi add` and no `pixi update`; no hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date, "the gates bind every machine and every PR, and the Cursor pilot runs under them", on the operator's rulings D3, D8, D10, D14, D21, D22, D24 and D29 of 2026-11-29 (the Tier-3 gap analysis `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/HARNESS-PARITY-GAP-ANALYSIS.md`, sections 1, 3 and 6, Phase 2).

## Requirements

- STEWRD-CAP-69: host proxies; sidecar down is loud
- STEWRD-CAP-159: the preflight answers in under a minute
- STEWRD-CAP-165: the protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- STEWRD-CAP-183: one read-only verb says whether this machine can do desktop, container or pod work, from a tracked list of checks
- STEWRD-CAP-186: a fixed row's test is proved to fail without its fix
- MARSHL-CAP-306: an unattended dispatch runs only on a harness whose deny hook is live-verified
- MASON-CAP-25: MCP surface

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-69, STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-175, STEWRD-CAP-183, STEWRD-CAP-186 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 156` (ledger key `epic-156`: done).
