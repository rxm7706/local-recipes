---
id: 3
type: story
title: "the BMAD workflow publishes to a channel"
parent: epic-the-bmad-packages-are-tested-as-a-user-installs-them
covers: [MASON-CAP-18]
after: [2]
refined: true
hitl: false
risk: medium
flag-exempt: recipe-build   # the workflow that builds the conda-forge recipe files; no runtime capability
context: [docs/dreams/pyforge-mason.md, .github/workflows/bmad-recipes.yml]
surface: [".github/workflows/bmad-recipes.yml", "docs/governance/ci-surfaces/bmad-recipes.yaml", "docs/governance/ci-surfaces.yaml", "docs/how-to/github-actions-recipe-ci.md"]
---

# the BMAD workflow publishes to a channel

## Description

A dispatch of the BMAD workflow can name an anaconda.org channel, and the packages of the five platforms go there once all
five passed.

An upload reaches everyone who uses the channel and is not undone by a revert. That makes it medium risk.

## Requirements

- **MASON-CAP-18 — opt-in:** The workflow shall upload only when a dispatch names a channel.
- **MASON-CAP-18 — all or none:** IF a platform fails, THEN the workflow shall upload nothing.
- **MASON-CAP-18 — every platform:** The upload shall hold each package file that the five platforms built, once.
- **MASON-CAP-18 — keep:** The upload shall leave a file that the channel holds already as it is.
- **MASON-CAP-18 — recipes:** The workflow shall build each BMAD recipe rebuilt in Epics 55 and 56, and `bmad-method-skills`.

## Invariants & Boundaries

- Must not change: what a pull request runs, other than the added recipes.
- Must not do: print the token, or delete a package from a channel.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 opt-in | a pull request, and a dispatch with no channel | the publish job is skipped | CI |
| MASON-CAP-18 all or none | the publish job | it needs the install job | read-through |
| MASON-CAP-18 every platform | the list the publish job prints | each name of the five platforms, once | CI |
| MASON-CAP-18 keep | a second upload of one file | it is skipped | CI |
| MASON-CAP-18 recipes | the channel after the upload | each package resolves on the platforms it is for | a five-platform lock |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-bmad-packages-are-tested-as-a-user-installs-them/epic-the-bmad-packages-are-tested-as-a-user-installs-them.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "push all the rebuild bmad related local recipes to selfexmplainml first - if we have the ability to push more than just linux builds we want to do that".
- Assumption: `test-linux.yml`, `test-macos.yml` and `test-windows.yml` upload as well, one platform at a time. The Windows one cannot check out the repository today, and the three would each send the same noarch file.
