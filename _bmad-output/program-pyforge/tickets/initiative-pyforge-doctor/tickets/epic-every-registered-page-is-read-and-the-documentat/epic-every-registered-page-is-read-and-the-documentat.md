---
type: epic
title: "Every registered page is read, and the documentation currency checks fail (spec-pyforge-doctor CAP-84)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-84, DOCTOR-CAP-113, DOCTOR-REQ-42]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every registered page is read, and the documentation currency checks fail (spec-pyforge-doctor DOCTOR-CAP-84)

## Description

Minted 2026-11-17 from the station Dream's entry of the same date, *the full documentation refresh*, on the operator's ruling ("one PR, fold into docs, do all phases - do in parallel"). At main `33c96fd0bb` all eight documentation detectors exit 0, yet 17 of the 19 stamped authored pages warn stale, 38 authored pages carry no stamp and are skipped, the workflow inventory names 9 of 18 workflow files, and thirteen operator pages sit under package `docs/` directories outside the registry. Stories 59.1 to 59.6 refresh the shelf in parallel, Story 59.7 makes the detector fail what it used to skip or warn, and Story 59.8 closes the registry, the stamps and the chain once, last, and holds the PR bar.
**HARD boundaries:**
- A page is stamped only after its claims were checked against the tree; what could not be executed here is listed, never stamped as verified.
- A generated page and the generated section of `MAP.md` are written by their generators, never by hand; a compiled station skill is audited, never hand-edited.
- A page another station owns is refreshed as documentation only: no station's code, CLI or capability moves, and a reference in a Spec, memlog, epic or Dream stays as written.
- Every spec-surface stamp is scoped, never bare, and runs once, last (Story 59.8).

## Outcome

Minted 2026-11-17 from the station Dream's entry of the same date, *the full documentation refresh*, on the operator's ruling ("one PR, fold into docs, do all phases - do in parallel").

## Requirements

- DOCTOR-CAP-84: Doctor shall judge every mapped page generated, authored-and-verified or a pointer, and red the pull request whose change invalidates a page.
- DOCTOR-CAP-113: WHEN a source's last touch is a root commit, Doctor's docs-currency source shall read the source as current.
- DOCTOR-REQ-42: Doctor's docs-currency source shall read a source touched only by a root commit as current.

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-84, DOCTOR-CAP-113, DOCTOR-REQ-42 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 59` (ledger key `epic-59`: done).
- Decision: 2026-12-20: Story 59.9 (DOCTOR-CAP-113, DOCTOR-REQ-42) joins this epic, the epic of the documentation-currency checks, as a fix-forward Story of a done epic (operator ruling 2026-10-04); the epic reads in-progress until Story 59.9 reads done, and its CAP-84 line is restated from the initiative's own text so the linter, which skipped it while done, passes it.
