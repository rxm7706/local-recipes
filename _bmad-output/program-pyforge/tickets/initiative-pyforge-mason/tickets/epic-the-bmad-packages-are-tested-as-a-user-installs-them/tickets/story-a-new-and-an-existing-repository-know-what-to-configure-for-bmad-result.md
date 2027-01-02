---
title: "a new and an existing repository know what to configure for BMAD"
ticket: 5
status: built
baseline_revision: "e59f4dc51"
---

# 56.5 result

MASON-CAP-18. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry).

## What changed

- `docs/how-to/set-up-bmad-in-a-new-repository.md` goes from the install to rules, tickets, builds, Test Architect and the loop.
- `docs/how-to/add-bmad-to-an-existing-repository.md` does it beside code, tests, a pipeline and rules, and from BMad v6. It also
  takes BMAD out again.
- `docs/reference/bmad-repository-configuration.md` names each file and setting, and what goes wrong. It is a knowledge guide as well.
- `recipes/bmad-suite/documented_install.py` takes the settings from the first page and checks them in the project with all ten
  packages. The workflow runs when that page or the reference changes.
- The BMAD v7 knowledge pack has section 19, and the agent card two rows. The Manticore package names `mc-setup`.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 new | run 53249097917 at `39eb2840f`, each of the five platforms: the page's settings pass their checks, and the loop plans 3 of the 5 sample tickets. |
| MASON-CAP-18 existing | the page's `pixi.toml` gives Test Architect 5.0.0 for three platforms; with its ruff setting, ruff finds nothing in a trial repository, where it found 588 before. The loop's hooks left the shared settings as they were. |
| MASON-CAP-18 v6 | a project of 6.12.4 took the install; the script listed what v6 left, and the clean-up kept a copy. |
| MASON-CAP-18 reference | each file that the trial projects made has a row. |
| MASON-CAP-18 agents | `knowledge.py --search` names the page among its answers. |
| MASON-CAP-18 tested | with one of eight things changed on the page, the test fails each time. |
| MASON-CAP-18 true | each page ends with what ran and what did not. |
| MASON-CAP-18 pack | section 19 is added; above it, one pointer line at the top is new and no line changed. |

## Measured

- **The eight changes:** a misspelled key of the builder; the other builder's word for `review`; another source for the loop; a wrong
  `isolation`; a misspelled table of the loop; a misspelled key of its plugin; a settings file of another name; the personal hook file
  not ignored. The loop's own check passes the fifth and the sixth.
- **A hole in the test, found that way:** git on the first machine ignored the personal hook file for every project, so the last change
  passed at first. The test now asks git what it holds, and leaves out the machine's own ignore file.

## Review

Two independent agents that did not build this, 2027-01-01, at `2b45c4002`: SEND BACK from both.

One read the pages as six readers, among them a Java service with Jenkins, a colleague on Windows and an agent with the reference
alone. It had 19 findings, nine of them high:

| Finding | Answer |
| --- | --- |
| A reader of the install page runs its tests in the project that they keep | the page says which steps are tests |
| A new project has neither pytest nor a test, so each check fails | said, with what to add |
| The project names one platform, so a colleague's install fails | `platforms` in step 1 |
| In an existing repository, a check runs in the environment of BMAD | a check brings its own; tried with two Pythons |
| The start by hand does not show the warning that stops the loop | the command that shows it |
| The reference alone has no install, no warning on the loop, no hook profile and no exclusions | it has them |
| The way back from v6 is saved after the install | it is the first step |
| "Deleting the branch takes all of it back" is false | a section on taking BMAD out, tried in a clone |
| The other ten, medium and low | changed on the pages |

The other checked the facts against each project's source. It had 20 findings, four of them high:

| Finding | Answer |
| --- | --- |
| A trace `PASS` was said to mean a test for each requirement | it gives the limits |
| A wrong key was said to stop each skill | only those that plan, build and review; the others need the check |
| One missing folder stops the whole removal | `--ignore-unmatch` |
| The policy to copy turns on what the text advises against | Test Architect is a step of its own, for later |
| The test did not prove what the loop reads | it compares the loaded policy with the page |
| The other 15, medium and low | changed on the pages and in the tables of what was run |

The second agent read the fixes at `39eb2840f`: no high finding, two of its own only partly closed, and nine new small ones. All are
answered: among them, the loop's policy has to be copied again after a change, and the page says which skills a wrong key stops.
