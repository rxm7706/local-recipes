---
type: epic
title: "Every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged (spec-pyforge-steward CAP-166)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-166]
sources: []
companions: []
after: []
status: done
risk: low
---

# Every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged (spec-pyforge-steward STEWRD-CAP-166)

## Description

Minted 2026-10-12 from the station Dream's entry of that date (ci pause control plane), its plan
`docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md`, and the operator's rulings Q1–Q8 (all the plan's recommended
answers). Two repository variables paused three jobs, about twenty-five jobs had no switch, six workflows sat disabled
in the GitHub UI with no recorded reason, `preflight_ci` could not read a `vars.*` term, and nothing listed or judged
any of it; the Pages deploy stayed stuck in `waiting` from 2026-10-06 to 2026-10-12 unseen. STEWRD-CAP-166 / FR-39. **HARD
boundaries:**
- Every outward write (`gh variable set|delete`, enabling or disabling a workflow) runs only through `steward ci
  pause|resume --yes`, operator-invoked; no story's tests or verify commands make a live write.
- No job loses its existing `if:` condition: the rendered fragment is a conjunction in front of it, and
  `workflow_dispatch` ignores every pause.
- The six existing variable names stay (ruling Q7); no required-status-checks ruleset is added (ruling Q6); runtime
  feature flags and the recipe-build workflows do not change.
- Steward reaches `gh` by subprocess (AD-1) and owns its exit codes (AD-8). Doctor, Herald and Marshal read `steward
  ci status --json` from their own chains and never import `pyforge.steward`.

## Outcome

Minted 2026-10-12 from the station Dream's entry of that date (ci pause control plane), its plan `docs/intake/ci-pause-control-plane/PLAN-2026-10-12.md`, and the operator's rulings Q1–Q8 (all the plan's recommended answers).

## Requirements

- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-166 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 99` (ledger key `epic-99`: done).
