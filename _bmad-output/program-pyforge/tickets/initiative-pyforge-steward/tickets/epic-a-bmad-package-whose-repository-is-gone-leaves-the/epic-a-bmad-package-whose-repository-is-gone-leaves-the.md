---
type: epic
title: "A BMAD package whose repository is archived or gone leaves the suite and the estate (STEWRD-CAP-40, STEWRD-CAP-191)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-40, STEWRD-CAP-191]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: medium
refined: true
updated: 2027-01-01
---

# A BMAD package whose repository is archived or gone leaves the suite and the estate (STEWRD-CAP-40, STEWRD-CAP-191)

## Description

Minted 2027-01-01 from the station Dream's entry of that date, "A BMAD package whose repository is archived or gone leaves the suite and the estate". Seven packages are built from six repositories that are archived or answer 404, and ten installed skills came from one of them.

## Outcome

Everything the suite lists and everything the lock installs can be fetched again.

## Requirements

- STEWRD-CAP-40: `recipes/bmad-suite/suite-members.yaml` shall list every channel product by conda name, marking `deprecated: true` the packages removed from SelfExplainML.
- STEWRD-CAP-191: Every BMAD skill in the skill folders shall come from one tracked module set naming each source, its ref, its skills and its harnesses.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 249.1 | the seven packages and the ten skills leave | STEWRD-CAP-40, STEWRD-CAP-191 |

## Done when

- No row of the module set, the lock, the suite's list or steward's roster names an archived or missing repository.

## Boundaries

- Non-goal: the host's `mybmad` tile and its database schema, and the capability lines STEWRD-CAP-118 and STEWRD-CAP-124 to 126. The operator decides on them next.
- Non-goal: the recipes of `bmad-dashboard` and `mybmad-dashboard`, which hold the estate's own launcher code.
- Non-goal: the live packages that left the suite's active set earlier: `bmad-creative-intelligence-suite`, `bmad-labs-skills`, `bmad-autopilot` and `bmalph`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, STEWRD-CAP-40, STEWRD-CAP-191
- dream — docs/dreams/pyforge-steward.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "we should stop using the repositories that have been archived or gone -- we dont need to install them anymore - we should remove them from the suite so that its no longer part of our suite".
- Decision: 2027-01-01, operator: "we want bmad-eval-quality .. and we want to use bmad-module-skill-forge too and we will use bmad-loop". The three stay active members.
