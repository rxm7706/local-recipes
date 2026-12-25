---
type: epic
title: "The conda-forge-expert skill loads a short body (MASON-CAP-38)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-38, MASON-REQ-65]
sources: [docs/dreams/pyforge-mason.md]
companions: []
after: []
risk: high
refined: true
---

# The conda-forge-expert skill loads a short body (MASON-CAP-38)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "The conda-forge-expert skill loads a short body, and its upstream snapshot's check leaves the skill". `SKILL.md` of conda-forge-expert is 5,026 lines, ten times what the skill standard advises, and a harness loads all of it each time the skill is used. This epic keeps a short body and moves every other part to a file the body names, with no rule changed or lost.

## Outcome

A session that uses the skill loads a body it can read whole, and opens a part only when the task needs it.

## Requirements

- MASON-CAP-38: Mason shall keep the conda-forge-expert skill's body within the size the skill standard advises, with every rule in a file the body names.
- MASON-REQ-65 (FR-65): Mason shall keep the conda-forge-expert skill's body within the size the skill standard advises, with every rule in a file the body names. ← MASON-CAP-38

## Done when

- Story 53.1 is done and MASON-CAP-38 holds.

## Boundaries

- Non-goal: changing a rule or a gotcha of the skill, or what a script of it does.
- Non-goal: the upstream snapshot and its check; scribe's Epics 50 and 51 move them.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, MASON-CAP-38
- dream — docs/dreams/pyforge-mason.md, 2026-12-25
