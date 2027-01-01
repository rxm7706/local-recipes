---
id: 1
type: bug
title: "the orphan check treats oracle-map and contract as conventional folders"
parent: epic-the-orphan-check-treats-oracle-map-and-contract-as-folders
covers: [REQ-01, REQ-02, REQ-03]
after: []
refined: true
hitl: false
risk: low
severity: P2
context: ["docs/dreams/pyforge-doctor.md", "docs/dreams/pyforge-steward.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-orphan-check-treats-oracle-map-and-contract-as-folders/epic-the-orphan-check-treats-oracle-map-and-contract-as-folders.md"]
surface: ["src/shared/packages/pyforge-doctor/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/specs/**", "_bmad-output/projects/pyforge-doctor/implementation-artifacts/**", ".gitignore", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json"]
---

# the orphan check treats oracle-map and contract as conventional folders

## Description

Doctor's orphan check treats `oracle-map/` and `contract/` as ordinary folders. On steward the search times out and judges nothing.

## Reproduction

1. Run `pixi run -e pyforge-guild detectors-ci` on this tree.
2. `bmad-output-hygiene` reports `orphan-file-unevaluable` on steward.
3. The message is `git grep -a timed out after 30.0s`. The check judges no steward file.

## Cause Hypothesis

`oracle-map` and `contract` are missing from the conventional-directory set.

## Acceptance Criteria

- **BUG-01 — folders:** The orphan check shall treat `oracle-map` and `contract` as conventional directories.
- **BUG-02 — finish:** WHEN the orphan check runs on steward, it shall finish inside its 30 second search limit.
- **BUG-03 — judge:** WHEN the orphan check finishes, it shall judge the files it walked.
- **BUG-04 — no-change proof:** IF the steward search already finishes and judges, THEN the implementer shall record that proof in the result file without editing this ticket.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-orphan-check-treats-oracle-map-and-contract-as-folders/epic-the-orphan-check-treats-oracle-map-and-contract-as-folders.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-31

## Notes

- Decision: 2026-12-31 — this bug is Wave 4 step 1c. It lands in the same PR as the other step 1 fixes.
- The conventional-directory set lives in doctor's hygiene definitions.
