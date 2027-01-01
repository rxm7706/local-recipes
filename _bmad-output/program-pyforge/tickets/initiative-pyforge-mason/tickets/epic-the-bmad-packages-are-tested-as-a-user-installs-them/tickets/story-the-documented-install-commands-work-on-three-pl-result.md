---
title: "the documented install commands work on three platforms"
ticket: 1
status: built
baseline_revision: "9d469d589e00bc9eed296dbe00c2eb03f58c2a50"
---

# 56.1 result

MASON-CAP-18. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry). The title says three platforms;
the operator made it five the same day.

## What changed

- One shared test file, `test_skills.mjs`, installs a recipe's skills for Claude Code and `.agents/skills` in an empty project,
  runs `bmad setup` and starts each skill by the script its `SKILL.md` names.
- `.github/workflows/bmad-recipes.yml` builds the recipes on the five platforms, then runs
  `recipes/bmad-suite/documented_install.py`: the description's commands in order, then upstream's route, then the comparison.
- `bmad-loop init` finds its command on Windows under conda. The published package has that fault.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 skills | `test_skills.mjs` compares every file of each skill in both folders, and counts the skills `EXPECTED_SKILLS` names. |
| MASON-CAP-18 use | `bmad-method` starts 37 of 43 skills, Skill Forge 27 of 29 and Test Architect 20 of 22. The others are metadata records, `bmad-loop-resolve` and `bmad-loop-sweep`, which name no start script. |
| MASON-CAP-18 one file | no recipe of the epic lists `.bat` calls. |
| MASON-CAP-18 commands | `documented_install.py --list` prints the commands it reads from the description. |
| MASON-CAP-18 platforms | the `BMAD recipes` run 53175317836 passed on the five platforms at `50c48d006`. |
| MASON-CAP-18 matrix | each package resolves on the five platforms. `bmad-autopilot` is a shell script, so it has no Windows build. |
| MASON-CAP-18 equal | 61 skills and the 152 files of the loop program equal upstream's route. One changed byte, and one extra file, each fail the run. |
| MASON-CAP-18 official | `run_test.mjs` compares `bmad-install-all --dry-run` with the installer's own module list. |

Not run: a bmad-loop run that starts a coding agent.

## Review

Review 1, 2027-01-01, an independent agent that did not build this. It covered 56.1 and 56.2 in one pass; 56.2's result file
answers the findings on its own recipes.

| Finding | Severity | Answer |
| --- | --- | --- |
| The source copy of `bmad-loop` starts with the user's folder first on the import path, so a project's own `yaml.py` runs instead of the library | high | it starts with `-P`; the recipe test runs it in a folder with an `argparse.py` of its own |
| The skill test passes when the module's skills are missing | high | `EXPECTED_SKILLS` names how many each recipe must bring |
| Manticore's and Skill Forge's skills are never started | high | the test knows their start scripts too, `resolve_config.py` and the customization script named by a variable |
| "Whole in both folders" compares `SKILL.md` alone | medium | it compares every file |
| `--pinned` after a newest install keeps `bmod-bmad-loop`, which the release lacks | medium | the text says so: the same files in every new repository |
| The tests read BMad's core tools from a branch, and say they read release tags | medium | the text is corrected; the modules' own skills stay at a tag |
| Replacing the source copy can destroy the old one half-way | medium | the old copy moves aside and comes back when the new one cannot take its place |
| Ctrl-C on Windows stops the loop before it has saved its run | medium | the launcher waits for the program to end by itself |
| After an update of Python, `bmad-loop` runs the release without a word | medium | it stops, and names the two commands that repair it |
| Two recipe tests keep a list for unix and one for Windows | low | the lists are gone; `run_test.mjs` runs those commands |
| `--pinned` takes the loop's skills at v0.13.2 whatever `bmad-loop` package is there | low | left: the recipe's `bmad_loop_version` follows the `bmad-loop` package, and its test compares the two |

Each new check was run against the old code and failed there.
