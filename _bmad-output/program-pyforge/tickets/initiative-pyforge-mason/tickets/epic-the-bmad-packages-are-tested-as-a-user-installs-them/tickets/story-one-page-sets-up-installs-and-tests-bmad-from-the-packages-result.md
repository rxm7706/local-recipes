---
title: "one page sets up, installs and tests BMAD from the packages"
ticket: 4
status: built
baseline_revision: "7cbdd367a"
---

# 56.4 result

MASON-CAP-18. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry).

## What changed

- `docs/how-to/install-bmad-from-conda-packages.md` holds the setup, the install, the update and the tests.
- The BMAD v7 knowledge pack has section 18 on the conda route, and the agent card has a row that leads to the page.
- `recipes/bmad-suite/documented_install.py` sets up the ten packages in one project when it is given a channel.
- `recipes/bmad-method/test_skills.mjs` takes the list of skills from each module's record, and the recipe of `bmad-method`
  installs the four official packages together.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 page | a section each for the setup, the official set, the optional packages, the update and the tests. |
| MASON-CAP-18 versions | `bmad-install-all` without and with `--pinned`. |
| MASON-CAP-18 optional | five commands, and the sample data's own. |
| MASON-CAP-18 true | the commands ran in `documented_install.py` on linux-64, or the page says where one did not run. The two exceptions are `bmad-method --list-tools`, which the recipe's own test runs, and the SelfExplainML channel, from which the ten packages were solved for the five platforms and not installed together. |
| MASON-CAP-18 pack | section 18 is added; above it, one pointer line at the top is new and no line changed. |
| MASON-CAP-18 card | the row *Put BMAD into another project with pixi, or test such an install*. |
| MASON-CAP-18 together | run 53229778462 at `f3719beaf`, each of the five platforms: 79 skills of the ten packages in one project, and the loop plans 3 of the 5 sample tickets. |

The new skill test was run against an installed project that was broken three ways: a skill removed, a file that a skill names
removed, and a start script removed. The earlier test passed all three. The new one fails each and names the skill.

The recipe of Test Architect also fails when upstream drops one of its 20 `tea-*` commands. With `tea-trace` taken out of a built
package the earlier test passed, and the new one fails.
