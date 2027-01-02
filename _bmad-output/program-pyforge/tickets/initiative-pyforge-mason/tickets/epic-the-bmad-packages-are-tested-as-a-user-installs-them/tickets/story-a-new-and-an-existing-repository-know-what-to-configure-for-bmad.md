---
id: 5
type: story
title: "a new and an existing repository know what to configure for BMAD"
parent: epic-the-bmad-packages-are-tested-as-a-user-installs-them
covers: [MASON-CAP-18]
after: [4]
refined: true
hitl: false
risk: low
flag-exempt: recipe-build   # pages and the recipes' test that reads them; no runtime capability
context: [docs/dreams/pyforge-mason.md, docs/how-to/install-bmad-from-conda-packages.md, recipes/bmad-suite/documented_install.py]
surface: ["docs/how-to/set-up-bmad-in-a-new-repository.md", "docs/how-to/add-bmad-to-an-existing-repository.md", "docs/how-to/install-bmad-from-conda-packages.md", "docs/how-to/README.md", "docs/reference/bmad-repository-configuration.md", "docs/reference/bmad-v7-agent-card.md", "docs/map.yaml", "docs/MAP.md", ".claude/docs/bmad-v7-knowledge-base.md", ".github/workflows/bmad-recipes.yml", "recipes/bmad-*/**"]
---

# a new and an existing repository know what to configure for BMAD

## Description

A person or an agent with BMAD installed gets from one page to a repository whose rules, tickets, builds, tests and loop work
together. A second page does it for a repository with code. A third names each file and setting, for both readers.

## Requirements

- **MASON-CAP-18 — new:** A how-to page shall take a new repository from the install to a checked configuration.
- **MASON-CAP-18 — existing:** A how-to page shall take a repository with code, tests and rules to the same point.
- **MASON-CAP-18 — v6:** The page on existing repositories shall give the steps from BMad v6.
- **MASON-CAP-18 — reference:** One page shall name each file, its writer, and whether git holds it.
- **MASON-CAP-18 — agents:** The `bmad` skill shall find that page when a repository keeps a copy among its guides.
- **MASON-CAP-18 — tested:** The documented-install test shall take its settings from the page on new repositories.
- **MASON-CAP-18 — true:** IF a statement was not run, THEN the page shall say so.
- **MASON-CAP-18 — pack:** The BMAD v7 knowledge pack shall gain a dated section, without a change to its earlier sections.

## Invariants & Boundaries

- Must not change: how BMAD in this repository is configured or upgraded.
- Must not do: start a coding agent in a test.
- Must not do: repeat the install commands of the install page.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 new | the settings of the page in a new project | each check passes, and the loop plans the sample tickets | `documented_install.py` |
| MASON-CAP-18 existing | the page's `pixi.toml` and ruff setting in a trial repository | Test Architect 5.0.0 resolves, and ruff finds nothing in the new folders | by hand |
| MASON-CAP-18 v6 | a project of BMad 6.12.4 | the install, the list of leftovers and the clean-up work as written | by hand |
| MASON-CAP-18 reference | the table of files | each file that the trial projects made has a row | compare |
| MASON-CAP-18 agents | `knowledge.py --search` in the configured project | the page is among the answers | `documented_install.py` |
| MASON-CAP-18 tested | one setting of the page changed | the test fails | by hand |
| MASON-CAP-18 true | the last section of each page | it says what ran and what did not | read |
| MASON-CAP-18 pack | `.claude/docs/bmad-v7-knowledge-base.md` | section 19; the diff adds lines only | `git diff` |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-bmad-packages-are-tested-as-a-user-installs-them/epic-the-bmad-packages-are-tested-as-a-user-installs-them.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01
