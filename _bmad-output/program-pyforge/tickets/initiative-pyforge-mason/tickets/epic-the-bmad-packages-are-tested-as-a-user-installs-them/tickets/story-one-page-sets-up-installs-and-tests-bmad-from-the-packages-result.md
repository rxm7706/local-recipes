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
| MASON-CAP-18 true | the page's last section says which commands ran where. On linux-64 its steps 1 to 6 and the `evals/` link ran from conda-forge and SelfExplainML: 79 skills, and `3 ready of 5 tickets`. |
| MASON-CAP-18 pack | section 18 is added; above it, one pointer line at the top is new and no line changed. |
| MASON-CAP-18 card | the row *Put BMAD into another project with pixi, or test such an install*. |
| MASON-CAP-18 together | run 53229778462 at `f3719beaf`, and run 53233996629 at `bbe040d31` with the stricter skill test, each of the five platforms: 79 skills of the ten packages in one project, and the loop plans 3 of the 5 sample tickets. |

## Measured

- **The skill test notices a broken install.** An install of the official set with `--pinned`, Skill Forge, Manticore and Animotion passed. Then one
  thing at a time was taken out: the skill `bmad-brainstorming`, a reference file of `bmad-facilitate`, the start script's name in
  `bmad-party-mode`, the record `bmod-tea`, and `scripts/resolve_party.py` of `bmad-party-mode`. The test fails each time and names
  the skill. The test on main before this Story passed the first three, which were tried on it.
- **The conda packages hold the npm packages.** Every file of the registry's archives of `bmad-method-test-architecture-enterprise`
  5.0.0 (480 files) and `eval-quality` 10.3.0 has the same bytes in the conda package.
- **The `evals/` link needs no download.** `npm install --prefix evals` ran with the registry set to an address that answers nothing.
- **Test Architect's commands are counted.** With `tea-trace` taken out of a built package the earlier test passed, and the new one
  fails.

## Review

Review 1, 2027-01-01, an independent agent that did not build this: SEND BACK, three high findings.

| Finding | Severity | Answer |
| --- | --- | --- |
| The page's skill test fails on a healthy project that has Holodeck or Blender | high | the page gives the whole command for the ten packages, and says what to leave out |
| The page did not say which commands had not run as written | high | a last section says it, and the page was run from the public channels |
| The file check passed over `{skill-root}/references/` and `{skill-root}/scripts/` | high | it reads them |
| A missing module record was not named | medium | each skill names its record, and the test requires it; `bmad-method status` had failed on it already, without saying why |
| Official skills from a default branch cannot fail the three release checks | medium | the pinned project runs the skill test as well; the header, the page and the knowledge pack say what is a note |
| A later dispatch without an upload still cancelled a run that uploads | medium | such a run is a concurrency group of its own |
| Two sentences of the page said more than the package's description | medium | reworded |
| The update left out the optional packages | medium | added |
| Linux paths, `python3`, `~` and "pixi alone" mislead on Windows and macOS | low | `pixi info` names the cache; git and Git Bash are prerequisites |
| The program check took `tea-trace-runner` for `tea-trace` | low | it looks for the exact name |
| Claims without a record | low | *Measured* above; the two rulings are in the epic's notes and memlog |
| The page lacked the how-to shape of the style guide | low | it has it |
| The recipe's test takes the newest of the three other packages | low | kept, and said in the recipe: a release that breaks the documented install has to show |
| Skill Forge's notes named 14.6.6 as upstream's newest | low | corrected |

Review 2, 2027-01-01, the same agent, at `bbe040d31`: PASS. All 14 are closed. Its seven new findings are low: six points of the
page and the record are reworded. The seventh is the header of `test_skills.mjs`, which does not say that `bmad-method status` fails
on a missing record for any skill. The page says it; the header waits for the next build, so that the file equals the feedstock's.
