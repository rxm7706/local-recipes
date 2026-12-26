---
type: epic
title: "Mason's oracle travels: a written public contract and a suite split by what it reads (spec-pyforge-mason CAP-5, CAP-7; relay of spec-pyforge-steward:CAP-175)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-5, MASON-CAP-7, MASON-REQ-60, MASON-REQ-61, MASON-REQ-62]
sources: []
companions: []
after: []
status: done
risk: low
---

# Mason's oracle travels: a written public contract and a suite split by what it reads (spec-pyforge-mason MASON-CAP-5, MASON-CAP-7; relay of spec-pyforge-steward:STEWRD-CAP-175)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date and decisions D1 and D2 of the cutover readiness plan.
Mason's suite is the rebuild's oracle on B: what it judges must be written down, and what it reads must travel. D1 writes
the public contract as a companion `contract.md` that a meta-test holds the code to; D2 splits the suite by the
`live_tree` marker steward and doctor already use (spec-pyforge-steward:STEWRD-CAP-175, ruling D4 of 2026-10-27). **HARD
boundaries:**
- No Mason or CFE behaviour changes.
- No recipe knowledge enters the contract or a test (MASON-CAP-7's deny-list); script names live in `cfe.py` alone (AD-3).
- No CFE file is edited: a mismatch on CFE's side is a `deferred:` row.
- No story here touches `pixi.toml` or a workflow: the two task halves and the trigger lists are steward requests
  (steward Stories 124.1 and 124.2).
- No test is deleted, skipped or re-marked to make a half pass.
- The three stories are `type: feature` with `flag-exempt: detector-or-gate` (doctor Story 55.4 is the precedent).

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date and decisions D1 and D2 of the cutover readiness plan.

## Requirements

- MASON-CAP-5: the CLI shell and output contract
- MASON-CAP-7: proving the seam holds, and closing the loop
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- MASON-REQ-60 (FR-60): Mason's suite shall fail when the CLI paths, environment variables, exit codes, error identifiers or MCP names differ between the code and `contract.md`. ← MASON-CAP-5
- MASON-REQ-61 (FR-61): Mason's suite shall split into a package half that reads only the package and a live-tree half that holds every repository-reading module. ← MASON-CAP-7, STEWRD-CAP-175
- MASON-REQ-62 (FR-62): Mason's adapters shall pass a wrapped script only options it declares, and name only scripts that exist at the resolved CFE root. ← MASON-CAP-7

## Done when

- Every story of this epic is done and requirements MASON-CAP-5, MASON-CAP-7 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
