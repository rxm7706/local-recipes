---
id: 2
type: story
title: "recipes for the studio modules and sample data"
parent: epic-the-bmad-packages-are-tested-as-a-user-installs-them
covers: [MASON-CAP-18]
after: [1]
refined: true
hitl: false
risk: low
flag-exempt: recipe-build   # conda-forge recipe files and the workflow that builds them; no runtime capability
context: [docs/dreams/pyforge-mason.md, recipes/bmad-method/recipe.yaml]
surface: ["recipes/bmad-*/**", ".github/workflows/bmad-recipes.yml", "docs/how-to/github-actions-recipe-ci.md", "scripts/v6_planning_path_baseline.toml"]
---

# recipes for the studio modules and sample data

## Description

Each of four optional BMad modules has a package with a command that installs its skills, and BMad's sample inputs have a
package that the workflow uses for its ticket tree.

The five recipes stay in this repository, by the operator's decision, so a fault reaches no conda-forge user. That makes it
low risk.

## Requirements

- **MASON-CAP-18 — modules:** `bmad-manticore`, `bmad-animotion`, `bmad-blender-cinematographer` and
  `bmad-holodeck-simulator` shall each have a recipe with a `<package>-install` command.
- **MASON-CAP-18 — one way in:** That command shall install the skills with `bmad-method install` and pass it every other flag.
- **MASON-CAP-18 — license:** IF upstream publishes no license, THEN the package shall hold no file of upstream's.
- **MASON-CAP-18 — fixed:** A package shall install the same files of its module on each run, from its own files or a full commit.
- **MASON-CAP-18 — use:** Each recipe's test shall install the skills for Claude Code and `.agents/skills`, and run one script
  of the module from both folders.
- **MASON-CAP-18 — samples:** `bmad-method-sample-data` shall hold upstream's samples, with a command that lists them and
  copies one into a project without writing over a file.
- **MASON-CAP-18 — tree:** The workflow shall plan the sample initiative with the `bmad-loop` program.

## Invariants & Boundaries

- Must not change: what `bmad-install-all` installs. The four modules are optional.
- Must not do: submit a recipe to conda-forge, or write to an upstream repository.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 modules | the four recipes | each builds, with the command for unix and Windows | recipe test |
| MASON-CAP-18 one way in | `<package>-install --dry-run -t universal` | the `bmad-method install` command, with `-t universal` | run |
| MASON-CAP-18 license | the two packages with no upstream license | our files only | package listing |
| MASON-CAP-18 fixed | `skills-lock.json` after an install | a local path, or a 40-character commit | run |
| MASON-CAP-18 use | the four recipes | the script prints its usage from both folders | recipe test |
| MASON-CAP-18 samples | a copy, and the same copy again | the files equal the package's; the second copy is refused | recipe test |
| MASON-CAP-18 tree | `bmad-loop run --dry-run` on the sample initiative | 3 ready of 5 tickets | CI |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-bmad-packages-are-tested-as-a-user-installs-them/epic-the-bmad-packages-are-tested-as-a-user-installs-them.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "we need recipes for all of them -- we currently only have recipes for manticore".
- Decision: 2027-01-01, operator: "Keep them local". No submission to conda-forge, and no request to upstream.
- Assumption: a module with no version takes `0.0.0.dev<date of its commit>`, which sorts below any version upstream may choose.
