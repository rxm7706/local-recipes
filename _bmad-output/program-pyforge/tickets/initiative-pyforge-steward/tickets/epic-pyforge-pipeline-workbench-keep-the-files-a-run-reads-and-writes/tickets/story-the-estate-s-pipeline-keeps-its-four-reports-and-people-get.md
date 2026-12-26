---
id: 10
type: story
title: "The estate's pipeline keeps its four reports, and people get from a figure to its run"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [PPLWKB-CAP-9, PPLWKB-CAP-11, E19-M1, E19-M2, E19-M3]
okrs: [OKR-10, OKR-13, OKR-14]
invariants: [INV-3, INV-19]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: [4, 5, 6, 7, 9, '176.21']
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The estate's pipeline keeps its four reports, and people get from a figure to its run

## Description

People of the estate look for the run behind five figures and walk the pages of the epic, once `seed_gaps` has read its four uploaded files here and left a version of each of its four reports. What they find is fixed in this Story.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a session or a walk finds a fault, and each fix made here comes with a test (this Story's part of `P1-001` and `P0-003`); `seed_gaps` reads the four uploaded files and leaves a new version of each of its four reports, with no changed line in the project's nodes or catalog; the reference harness counts, at each release, which of the 12 pipelines, nodes unchanged, write the same outputs here as on the host against the same recorded answers, and the count stands on record with the reason for each that does not (OKR-10, band proposed); a signed record of the watched sessions, in `evidence/<commit>/reviews/` of the product's folder, which the operator commits (ruling 113), with commit, date, pages and result, says whether 8 of 10 people, given a figure and a date and with no help from the person who made it, name the run behind it within 3 minutes (OKR-13, band proposed, `EXPERIENCE.md`, *Testing with Outside People*); the same record gives the minutes from five figures to the runs that made them, taken again before each release that adds a way out (OKR-14, band proposed); while the estate is the only user, what the sessions show is a finding and fails no build; in the record of each of these runs, each dataset that the run read or wrote outside the store, the class *Outside* of `pyforge-pipeline-workbench:AD-21` and an attached folder, is marked as unpinned; people walk every page of the epic by keyboard, and that walk leaves a signed record of the same form in the same place; the screen-reader walks with NVDA and with VoiceOver, the two pairs of the test design, are waived for release Run under ruling 109 and are due at release Watch; the scan of those pages, in both themes, finds nothing, they work with scripts off, live updates excepted, no request leaves them for another origin and the build check on the tokens passes; `pixi run check-record`, the command of 174.33, exits 0 on both records; `pixi run test`, the task of 174.1 in the product's folder, exits 0 at the commit that the record names; once a fault has given this Story a test, `pixi run test 178.10` exits 0 too, and a run that then collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E19: Keep the files a run reads and writes, Done when
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the rows OKR-10, OKR-13 and OKR-14 and What counts while the estate is the only user
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-3 and INV-19
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section The reference project
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E19
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Test Coverage Plan, P0-003 and P1-001
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-006`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Run: E19
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, the tokens and section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Testing with Outside People, the task of the figure and the date
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Accessibility Floor

## Notes

- Unknown: The operator says who of the estate looks for the runs behind the five figures and walks the pages, and signs both records.
- Kept files ship in release Run with the warning that no personal data may be put in until its removal is decided (ruling 112). The question for counsel stays open and stops no Story of release Run.
- The reference project keeps DuckDB 2.0.1 with Ibis 12.0.0, as its floors and the lock have them, and nothing changes for the trials (ruling 104).
- Decision: 2026-12-25 — ruling 109 of `docs/dreams/pyforge-pipeline-workbench.md`: "No screen-reader walk in release Run; dated waiver, due at the next release." The operator owns the waiver; its reason, in the lead session's reading of the answer, is that the operator has no Windows or Mac machine to walk on in release Run; it expires at release Watch. The question about the two machines has left the Unknown line.
