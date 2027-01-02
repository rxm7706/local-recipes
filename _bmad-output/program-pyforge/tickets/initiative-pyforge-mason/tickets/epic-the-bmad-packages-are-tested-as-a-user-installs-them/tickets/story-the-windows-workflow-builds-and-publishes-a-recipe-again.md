---
id: 6
type: story
title: "the Windows workflow builds and publishes a recipe again"
parent: epic-the-bmad-packages-are-tested-as-a-user-installs-them
covers: [MASON-CAP-18]
after: [3]
refined: true
hitl: false
risk: medium
flag-exempt: recipe-build   # the workflow that builds the conda-forge recipe files; no runtime capability
context: [docs/dreams/pyforge-mason.md, .github/workflows/test-windows.yml, .github/workflows/bmad-recipes.yml]
surface: [".github/workflows/test-windows.yml", "docs/how-to/github-actions-recipe-ci.md"]
---

# the Windows workflow builds and publishes a recipe again

## Description

`test-windows.yml` builds one recipe on Windows and can publish it. It stops at its checkout, because Git on Windows refuses file
names with a colon. It also cannot build a package whose dependency is only on the channel it publishes to.

An upload reaches everyone who uses the channel and is not undone by a revert. That makes it medium risk.

## Requirements

- **MASON-CAP-18 — checkout:** The Windows job shall check the repository out while the repository holds names with a colon.
- **MASON-CAP-18 — channel:** WHERE a dispatch names a channel, the Windows job shall also take the dependencies of a `recipe.yaml` from it, after conda-forge.
- **MASON-CAP-18 — no channel:** IF a dispatch names no channel, THEN the Windows job shall build against conda-forge alone.

## Invariants & Boundaries

- Must not change: what the workflow uploads, and that it uploads only when a dispatch names a channel.
- Must not do: rename a file of the planning store.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 checkout | a dispatch on main, then one on the branch | the first stops at the checkout, the second builds | CI |
| MASON-CAP-18 channel | `phonemizer`, whose `espeak-ng` is only on the channel | it builds, passes its tests and is uploaded | CI |
| MASON-CAP-18 no channel | the variant table of a run with no channel | `channel_sources` is `conda-forge` | CI |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-bmad-packages-are-tested-as-a-user-installs-them/epic-the-bmad-packages-are-tested-as-a-user-installs-them.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-02

## Notes

- Decision: 2027-01-02, operator: "Both recipes and the workflow repair on PR 120, then publish to SelfExplainML".
- Assumption: `test-linux.yml` and `test-macos.yml` keep to conda-forge; the two packages that need this are built for Windows.
