---
type: epic
title: "The BMAD packages are tested as a user installs them (MASON-CAP-18)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-18]
sources: [docs/dreams/pyforge-mason.md]
companions: []
after: []
risk: medium
refined: true
surface: ["recipes/bmad-*/**", ".github/workflows/bmad-recipes.yml", ".github/workflows/test-windows.yml", "docs/governance/ci-surfaces/bmad-recipes.yaml", "docs/governance/ci-surfaces.yaml", "docs/how-to/github-actions-recipe-ci.md", "docs/how-to/install-bmad-from-conda-packages.md", "docs/how-to/set-up-bmad-in-a-new-repository.md", "docs/how-to/add-bmad-to-an-existing-repository.md", "docs/reference/bmad-repository-configuration.md", "docs/how-to/README.md", "docs/map.yaml", "docs/MAP.md", "docs/reference/bmad-v7-agent-card.md", ".claude/docs/bmad-v7-knowledge-base.md", "docs/dreams/pyforge-mason.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/**"]
updated: 2027-01-02
---

# The BMAD packages are tested as a user installs them (MASON-CAP-18)

## Description

Minted 2027-01-01 from the station Dream's entry of that date, "The BMAD packages are tested the way a user installs them, on Linux, Windows and macOS".

## Outcome

A user on Linux, Windows or macOS who types the commands of the `bmad-method` package's description gets the skills and the program that upstream's own route gives.

## Requirements

- MASON-CAP-18: Every `recipes/<name>/` shall be a faithful, buildable mirror, edited first, built locally, then pushed.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 56.1 | the recipes' own tests, and the workflow that runs the documented commands | MASON-CAP-18 |
| 56.2 | a package for each of four optional modules and for the sample inputs | MASON-CAP-18 |
| 56.3 | the workflow uploads the packages of the five platforms to a channel its dispatch names | MASON-CAP-18 |
| 56.4 | a how-to page, and the conda route in the BMAD v7 knowledge pack | MASON-CAP-18 |
| 56.5 | what a new and an existing repository configure, as two how-to pages and a reference that agents read | MASON-CAP-18 |
| 56.6 | the Windows workflow builds and publishes a recipe that the studio needs | MASON-CAP-18 |

## Done when

- The ten recipes build and pass their tests on linux-64, linux-aarch64, osx-64, osx-arm64 and win-64.
- The documented commands run in order on the five platforms and give what upstream's route gives.

## Boundaries

- Non-goal: a push to a feedstock, or a submission of a new recipe. The operator makes it.
- Non-goal: a bmad-loop run that starts a coding agent.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, MASON-CAP-18
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "we want to make sure we test win64, osxarm, and linux64 installs and verify the skills install and work correctly - at the very least for claude and universal".
- Decision: 2027-01-01, operator: "i dont want to install non official bmad modules as a part of the bmad-method feedstock". Skill Forge has its own command in its own package.
