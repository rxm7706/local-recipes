---
type: epic
title: "The conda-forge.yml guidance and the BMAD recipes match conda-forge (MASON-CAP-18, MASON-CAP-26)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-18, MASON-CAP-26]
sources: [docs/dreams/pyforge-mason.md]
companions: []
after: []
risk: medium
refined: true
surface: [".agents/skills/conda-forge-expert/**", ".agents/skills/mason-feedstock-platform-expansion/**", "recipes/bmad-*/**", "recipes/bmalph/**", "recipes/mybmad-dashboard/**", "docs/dreams/pyforge-mason.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/**"]
updated: 2027-01-01
---

# The conda-forge.yml guidance and the BMAD recipes match conda-forge (MASON-CAP-18, MASON-CAP-26)

## Description

Minted 2027-01-01 from the station Dream's entry of that date, "The conda-forge.yml guidance says what conda-forge's reviewers ask for, and the BMAD recipes match conda-forge". It is the retro of the Test Architect feedstock's move to 5.0.0, with the refresh of the BMAD recipes the operator asked for in the same pull request.

## Outcome

A session that writes a `conda-forge.yml` finds every key in the skill and gets the ARM setup conda-forge's reviewers ask for, and each BMAD recipe here builds what conda-forge or upstream has today.

## Requirements

- MASON-CAP-18: Every `recipes/<name>/` shall be a faithful, buildable mirror, edited first, built locally, then pushed.
- MASON-CAP-26: Every conda-forge effort shall end with a Rule-2 retro that lands skill edits plus a CHANGELOG semver entry.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 55.1 | the generated reference names the bot keys and the lint messages | MASON-CAP-26 |
| 55.2 | a generated conda-forge.yml asks for native ARM runners | MASON-CAP-26 |
| 55.3 | the BMAD recipes match conda-forge | MASON-CAP-18 |

## Done when

- The generated `conda-forge.yml` page lists every key of the `bot` block and every lint message, and a test fails when one is missing.
- A generated `conda-forge.yml` of a compiled recipe names `provider: default` for both ARM platforms and no `build_platform` for them.
- Each BMAD recipe with a live source is at conda-forge's version or upstream's latest, and the changed ones build and pass their tests on linux-64.

## Boundaries

- Non-goal: moving the BMAD skills the estate installs (`docs/governance/bmad-module-set.toml`); that is steward's.
- Non-goal: a change to any feedstock, or a submission to conda-forge.
- Non-goal: deleting a recipe whose source is gone.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, MASON-CAP-18, MASON-CAP-26
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "keep both, extend the generator for bot and linter". The curated page and the generated page both stay.
- Decision: 2027-01-01, operator: "use this PR to also update all bmad related local-recipes to either match conda-forge or be the latest version available -- where needed you should also fix the local-recipes conda-forge.yml for bmad recipes". One pull request holds the epic.
- Decision: 2027-01-01, operator, on the Test Architect feedstock: "cross for ppc64le, keep native for arm64".
- Assumption: a recipe with a feedstock takes the feedstock's version, not a newer upstream tag, so that a floor written from it solves on conda-forge.
- Assumption: Entry 55.2 was not asked for by name. It is the lesson of the same reviews, and the operator asked that the skill know it.
