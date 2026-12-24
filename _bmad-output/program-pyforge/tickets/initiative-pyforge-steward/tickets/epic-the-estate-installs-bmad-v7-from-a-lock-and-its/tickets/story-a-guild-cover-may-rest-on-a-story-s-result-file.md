---
id: 20
type: story
title: "a guild cover may rest on a Story's result file"
parent: epic-the-estate-installs-bmad-v7-from-a-lock-and-its
covers: [STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200]
after: []
refined: false
hitl: false
risk: low
flag-exempt: detector-or-gate   # the test that judges the guild's covers
---

# a guild cover may rest on a Story's result file

## Description

Steward's test of the guild's covers asks that each guild entry name the station Story that built the work and cite that Story's plan, by a path that ends in `-plan.md`, which must exist and read done. A Story built under BMAD v7.3.0 has a result file and no plan, so a guild entry can never record one. The test reads a result file as it reads a plan.

## Requirements

Verify: a guild entry that names a station Story and cites that Story's done result file passes the test, by a case that fails on the test as it stood; an entry that cites a result file which does not read done, or names no station Story, still fails; the entries the test passes today still pass

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/epic-the-estate-installs-bmad-v7-from-a-lock-and-its.md
