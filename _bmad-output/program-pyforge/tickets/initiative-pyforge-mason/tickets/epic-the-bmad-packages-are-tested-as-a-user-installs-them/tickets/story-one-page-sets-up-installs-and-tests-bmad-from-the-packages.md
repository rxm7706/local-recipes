---
id: 4
type: story
title: "one page sets up, installs and tests BMAD from the packages"
parent: epic-the-bmad-packages-are-tested-as-a-user-installs-them
covers: [MASON-CAP-18]
after: [3]
refined: true
hitl: false
risk: low
flag-exempt: recipe-build   # the recipes' tests and the page on them; no runtime capability
context: [docs/dreams/pyforge-mason.md, recipes/bmad-method/recipe.yaml, recipes/bmad-suite/documented_install.py]
surface: ["docs/how-to/install-bmad-from-conda-packages.md", "docs/how-to/README.md", "docs/map.yaml", "docs/MAP.md", "docs/reference/bmad-v7-agent-card.md", ".claude/docs/bmad-v7-knowledge-base.md", "recipes/bmad-*/**"]
---

# one page sets up, installs and tests BMAD from the packages

## Description

A reader with an empty folder gets from one page to a project with BMAD v7.3 that is tested. An agent that opens the knowledge
pack learns that the conda route exists and what was measured about it.

## Requirements

- **MASON-CAP-18 — page:** One how-to page shall hold the commands for the setup, the install, the update and the tests.
- **MASON-CAP-18 — versions:** The page shall give the install at the newest and at released versions.
- **MASON-CAP-18 — optional:** The page shall give the command of each optional package.
- **MASON-CAP-18 — true:** IF a command was not run on a platform, THEN the page shall say so.
- **MASON-CAP-18 — pack:** The BMAD v7 knowledge pack shall gain a dated section on the conda route, without a change to its earlier sections.
- **MASON-CAP-18 — card:** The agent card shall point to the page.
- **MASON-CAP-18 — together:** The documented-install test shall set up the ten packages in one project when it is given a channel that holds them.

## Invariants & Boundaries

- Must not change: how BMAD in this repository is upgraded (steward's `upgrade bmad-core`).
- Must not do: give a command of the page a second meaning that the package's own description does not have.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 page | `docs/how-to/install-bmad-from-conda-packages.md` | a section for each of the four | read |
| MASON-CAP-18 versions | the section on the official set | one command without and one with `--pinned` | read |
| MASON-CAP-18 optional | the section on the optional packages | a command for each of the five modules | read |
| MASON-CAP-18 true | the commands of the page | each stands in `documented_install.py --list` or in its log | compare |
| MASON-CAP-18 pack | `.claude/docs/bmad-v7-knowledge-base.md` | section 18; the diff adds lines and changes only the pointers at the top | `git diff` |
| MASON-CAP-18 card | `docs/reference/bmad-v7-agent-card.md` | a row that names the page | read |
| MASON-CAP-18 together | the five-platform workflow | "skills of the ten packages in one project" on each platform | CI |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-bmad-packages-are-tested-as-a-user-installs-them/epic-the-bmad-packages-are-tested-as-a-user-installs-them.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01
