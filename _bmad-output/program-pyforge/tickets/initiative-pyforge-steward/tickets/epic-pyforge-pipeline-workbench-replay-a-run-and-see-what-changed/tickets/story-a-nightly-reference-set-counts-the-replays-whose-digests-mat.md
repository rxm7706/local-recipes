---
id: 9
type: story
title: "A nightly reference set counts the replays whose digests match"
parent: epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed
covers: [PPLWKB-CAP-20, E07-M1]
okrs: [OKR-4]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [5, 7, '174.27', '176.21']
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product
---

# A nightly reference set counts the replays whose digests match

## Description

A set of deterministic pipelines is run and replayed each night, and the share of replays whose outputs match stands on record with a cause for each miss.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the count, with a planted pipeline that answers differently, pass (this Story's part of `P0-002`); the set holds the deterministic pipelines that the answer to the open question names, each run against the same recorded answers of its outside sources; each night each one is run and replayed, and the share of replays whose output digests equal the original's stands on record (OKR-4, band proposed); each replay that does not match is listed with its cause, and one miss without a cause fails the release; before the release is called done, at least 95 % of them match and every miss is explained (gate `QG-011`, proposed); the administrator page counts the real replays that matched; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed/epic-pyforge-pipeline-workbench-replay-a-run-and-see-what-changed.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section OKRs, the row OKR-4, and *What the bands rest on*
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Invariants and decisions, `pyforge-pipeline-workbench:AD-33`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section How this design aims at the OKRs
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section NFR Test Coverage Plan, *Measures: each OKR of the first release by a harness*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, `QG-011`

## Notes

- Unknown: the epic's owner names the deterministic pipelines of the reference set, as the row of OKR-4 leaves it to `E07`
- The administrator page is `E21`'s, in release Watch; it shows the count of replays from the facts that this Story records.
- Stories of other epics that this one names: 174.27, *The reference project answers from a recording, on the host and here*; 176.21, *The reference project's pipelines run here, and the equal ones are counted*.
