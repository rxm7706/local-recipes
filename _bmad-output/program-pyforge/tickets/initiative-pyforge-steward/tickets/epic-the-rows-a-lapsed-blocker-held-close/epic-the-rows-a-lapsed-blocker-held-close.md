---
type: epic
title: "The rows a lapsed blocker held close (spec-pyforge-steward CAP-5, CAP-166, CAP-175, CAP-179, CAP-182; spec-pyforge-unifying-strategy CAP-15, CAP-16)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-159, STEWRD-CAP-166, STEWRD-CAP-175, STEWRD-CAP-179, STEWRD-CAP-182]
sources: []
companions: []
after: []
status: done
risk: low
---

# The rows a lapsed blocker held close (spec-pyforge-steward STEWRD-CAP-5, STEWRD-CAP-166, STEWRD-CAP-175, STEWRD-CAP-179, STEWRD-CAP-182; spec-pyforge-unifying-strategy UNIFY-CAP-15, UNIFY-CAP-16)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date (the rows a lapsed blocker held close) on the operator ruling of 2026-11-25: "All 22 rows". Twenty-two open deferred-work rows across the ledgers carry a named blocker. For ten of them the blocker was the scope of the change that wrote the row, the 2026-11-10 cutover-readiness change, which landed as PR #2371; they are carried here, one story per kind of work: two modules that spell the layout (`DW-steward-123-2-2`), three package-data files that cite absorbed ids (`DW-steward-122-4-1`), the host's private import (`DW-steward-cutover-2026-11-10-3`), the personas' bare ids (`DW-steward-cutover-2026-11-10-10`), the Story lines of `epics.md` (`DW-steward-cutover-2026-11-10-9`), seven tests that run in no CI job (`DW-steward-cutover-2026-11-10-8`, `DW-steward-cutover-2026-11-10-12`, `DW-scribe-cutover-2026-11-10-2`), the missing durations files (`DW-steward-cutover-2026-11-10-11`) and seven atlas tasks in the recipe-factory feature (`DW-atlas-46-1-4`). Three more are atlas's own Epic 53. Stories 136.9 to 136.11 were added the same day on the operator ruling "lets address these too": a local preflight lane for the two steps of Story 136.6 (136.9), the six compiled station skills that cite the persona ids bare (`DW-steward-136-4-1`, 136.10) and the Story lines Story 136.5 left (`DW-steward-136-5-1`, 136.11).
**HARD boundaries:**
- Seven rows stay open with their blocker, by the operator ruling of 2026-11-25 "Leave them blocked": `DW-steward-121-2`, `DW-steward-121-3`, `DW-steward-cutover-2026-11-10-4`, `DW-steward-cutover-2026-11-10-5`, `DW-steward-cutover-2026-11-10-7`, `DW-atlas-46-1-3` and `DW-atlas-46-1-8`. No `blocked` key is flipped.
- No CI job, ci-surfaces row or budget is added (operator ruling of 2026-11-25: "No new lane"), and no dependency is added, moved or re-pinned.
- The session hook is not edited by an agent: `DW-steward-134-2-1` is the operator's act, on a patch this change hands over.
- A compiled station skill is written by its own tool (`skf-update-skill`), never by hand.
- No flag: each story restores what a capability or the chain standard already states.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date (the rows a lapsed blocker held close) on the operator ruling of 2026-11-25: "All 22 rows".

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-159: the preflight answers in under a minute
- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- STEWRD-CAP-179: the public contract is one companion, and a meta-test fails when the code has more
- STEWRD-CAP-182: one module names this root's layout and repository, and a test holds the rest of steward's source to it
- ATLAS-CAP-50: The deferred Vizro page inventory completes: the CIS
- ATLAS-CAP-69: the Vizro boards read the datasets the pipelines write
- SCRIBE-CAP-26: The compiled store remembers when it was built

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-159, STEWRD-CAP-166, STEWRD-CAP-175, STEWRD-CAP-179, STEWRD-CAP-182 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 136` (ledger key `epic-136`: done).
