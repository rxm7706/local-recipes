---
id: 1
type: story
title: "the documented install commands work on three platforms"
parent: epic-the-bmad-packages-are-tested-as-a-user-installs-them
covers: [MASON-CAP-18]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: recipe-build   # conda-forge recipe files and the workflow that builds them; no runtime capability
context: [docs/dreams/pyforge-mason.md, recipes/bmad-method/recipe.yaml]
surface: ["recipes/bmad-*/**", ".github/workflows/bmad-recipes.yml", "docs/governance/ci-surfaces/bmad-recipes.yaml", "docs/governance/ci-surfaces.yaml", "docs/how-to/github-actions-recipe-ci.md"]
---

# the documented install commands work on three platforms

## Description

Each BMAD recipe tests that what it installs works, and a workflow runs the documented commands on Linux, Windows and macOS
ARM and compares the result with upstream's npx and uv route.

The same files go to the feedstocks, so a wrong test would stop a release there. That makes it medium risk.

## Requirements

- **MASON-CAP-18 — skills:** A recipe that installs skills shall test that each is whole for Claude Code and in `.agents/skills`.
- **MASON-CAP-18 — use:** That test shall run `bmad setup` and start each skill by the script its `SKILL.md` names.
- **MASON-CAP-18 — one file:** Each recipe's test shall be one file that runs unchanged on unix and Windows.
- **MASON-CAP-18 — commands:** The workflow shall run the commands of the `bmad-method` description, read from it, in order.
- **MASON-CAP-18 — platforms:** The workflow shall run on linux-64, linux-aarch64, osx-64, osx-arm64 and win-64.
- **MASON-CAP-18 — matrix:** Each BMAD recipe with a live source shall have a `conda-forge.yml` whose package installs on those five.
- **MASON-CAP-18 — equal:** IF a skill or the bmad-loop program differs from upstream's route, THEN the workflow shall fail.
- **MASON-CAP-18 — official:** `bmad-install-all` shall install the modules of upstream's installer and no other.

## Invariants & Boundaries

- Must not change: the BMAD skills the estate installs, or a feedstock.
- Must not do: start a coding agent, or publish a package.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| MASON-CAP-18 skills | the three recipes that install skills | each skill in both folders | recipe test |
| MASON-CAP-18 use | the same projects | setup and each start exit 0 | recipe test |
| MASON-CAP-18 one file | the six recipes | no list of `.bat` calls in a test | search |
| MASON-CAP-18 commands | `documented_install.py --list` | the description's commands | unit run |
| MASON-CAP-18 platforms | the workflow | five green jobs | CI |
| MASON-CAP-18 matrix | each `conda-forge.yml` and package type | no platform of the five left out | read-through and a five-platform lock |
| MASON-CAP-18 equal | one changed skill file | the comparison fails | planted break |
| MASON-CAP-18 official | `bmad-install-all --dry-run` | the installer's own module list | recipe test |

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-bmad-packages-are-tested-as-a-user-installs-them/epic-the-bmad-packages-are-tested-as-a-user-installs-them.md
- dream — docs/dreams/pyforge-mason.md, 2027-01-01

## Notes

- Decision: 2027-01-01, operator: "even if locally we can test only linux - thats fine on CI".
- Decision: 2027-01-01, operator: "full supported matrix for install is now linux_64, linux_aarch64, osx_64, osx_arm64, win_64", since some users run linux_aarch64 Docker images, and "we have to review and fix the conda-forge.yaml for all the recipes in scope for this PR".
- Assumption: a recipe's own test installs its module's skills at a release tag, so that a change on that module's branch cannot stop a feedstock's build. `bmad-method` adds BMad's newest core tools to each install that does not pin them, so a break there can still stop Skill Forge's or Test Architect's. The workflow tests the newest code, as the documented commands take it.
- Assumption: `bmad-autopilot` installs on four of the five platforms. Its program is a shell script, and it is on no conda-forge feedstock.
