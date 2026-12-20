---
type: epic
title: "eval-quality joins the suite and the reviewer gets measured (spec-bmad-eval-quality CAP-1 CAP-2)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-7, STEWRD-CAP-8]
sources: []
companions: []
after: []
status: done
risk: low
---

# eval-quality joins the suite and the reviewer gets measured (spec-bmad-eval-quality CAP-1 CAP-2)

## Description

`eval-quality` (bmad-code-org) becomes a `bmad-suite` member the suite's way, and one Behavioral Evaluation Contract proves — with a planted `file:line` defect and a catch rate — that the review layer bmad-loop relies on actually looks. Dream: `docs/dreams/bmad-eval-quality.md`; Spec: `spec-bmad-eval-quality` (`packaging.md`, `pilot-contract.md`). Story 45.2 is `blocked` until the operator flips it: every trial spends Claude budget (`--max-budget-usd`), and the pilot is a measurement of the reviewer, never a PR gate.

## Outcome

`eval-quality` (bmad-code-org) becomes a `bmad-suite` member the suite's way, and one Behavioral Evaluation Contract proves — with a planted `file:line` defect and a catch rate — that the review layer bmad-loop relies on actually looks.

## Requirements

- STEWRD-CAP-7: Suite membership
- STEWRD-CAP-8: Pilot contract `review-catches-planted-defect`

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-7, STEWRD-CAP-8 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 45` (ledger key `epic-45`: done).
