---
id: 3
type: story
title: "the BMAD recipes match conda-forge"
parent: epic-the-conda-forge-yml-guidance-and-the-bmad-recipe
covers: [MASON-CAP-18]
after: [2]
refined: true
hitl: false
risk: medium
flag-exempt: recipe-build   # conda-forge recipe files and their conda-forge.yml; no runtime capability
context: [docs/dreams/pyforge-mason.md, recipes/bmad-suite/suite-members.yaml]
surface: ["recipes/bmad-*/**", "recipes/bmalph/**", "recipes/mybmad-dashboard/**"]
---

# the BMAD recipes match conda-forge

## Description

Each BMAD recipe is at its feedstock's version, or at upstream's latest where it has no feedstock, and each has a
`conda-forge.yml` a feedstock could start from.

The suite's floors come from these recipes, so a wrong version would ask for a package nobody published. That makes it
medium risk.

## Requirements

- **MASON-CAP-18 — version:** Each BMAD recipe with a feedstock shall name a version that is not below the feedstock's.
- **MASON-CAP-18 — latest:** Each BMAD recipe with no feedstock and a live source shall name upstream's latest release, or its
  latest commit where upstream makes no release.
- **MASON-CAP-18 — text:** A recipe moved to its feedstock's version shall take the feedstock's recipe files.
- **MASON-CAP-18 — build:** Each recipe whose version moved shall build on linux-64 with its tests passing.
- **MASON-CAP-18 — config:** Each BMAD recipe shall have a `conda-forge.yml` that names `rattler-build` as its build tool.
- **MASON-CAP-18 — ARM:** No BMAD recipe's `conda-forge.yml` shall cross-build `linux_aarch64` or `osx_arm64`.
- **MASON-CAP-18 — suite:** The suite's recipe shall name only floors and commands its members have.
- **MASON-CAP-18 — gone:** IF a recipe's source is gone, THEN the recipe shall name that as its blocker and keep its version.

## Invariants & Boundaries

- Must not change: a feedstock, or the BMAD skills the estate installs.
- Must not change: `bmad-method`, whose build 3 here is ahead of the feedstock's build 2.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 version | each recipe and its feedstock | no recipe below its feedstock | read-through |
| MASON-CAP-18 latest | each recipe with no feedstock | upstream's latest | read-through |
| MASON-CAP-18 text | the two moved recipes | the feedstock's files | diff |
| MASON-CAP-18 build | the moved recipes, linux-64 | exit 0 and tests passed | local build |
| MASON-CAP-18 config | each `conda-forge.yml` | the pinned conda-smithy lints it | lint |
| MASON-CAP-18 ARM | each `conda-forge.yml` | no such entry | search |
| MASON-CAP-18 suite | `recipes/bmad-suite` | its floors and test commands exist | read-through |
| MASON-CAP-18 gone | the five recipes with no source | the blocker is named | search |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-conda-forge-yml-guidance-and-the-bmad-recipe/epic-the-conda-forge-yml-guidance-and-the-bmad-recipe.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01
- suite — recipes/bmad-suite/suite-members.yaml

## Notes

- Decision: 2027-01-01, operator: "use this PR to also update all bmad related local-recipes to either match conda-forge or be the latest version available -- where needed you should also fix the local-recipes conda-forge.yml for bmad recipes".
- Assumption: a recipe with a feedstock takes the feedstock's version and not a newer upstream tag.
