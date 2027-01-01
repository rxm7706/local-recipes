---
title: "recipes for the studio modules and sample data"
ticket: 2
status: built
baseline_revision: "50c48d006c909ba03f8289251e1d0e6be40fcd71"
---

# 56.2 result

MASON-CAP-18. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry). Upstream was read that day.

## What changed

| Package | Upstream | What it holds |
|---|---|---|
| `bmad-manticore` 4.0.0, build 1 | MIT, release v4.0.0 | 15 skills; its command was a script that copied them for Claude Code alone |
| `bmad-animotion` 1.0.0.dev20261215 | Apache-2.0, no release | 1 skill |
| `bmad-blender-cinematographer` 0.0.0.dev20261228 | no license, no release | our command |
| `bmad-holodeck-simulator` 0.0.0.dev20261227 | no license, no release | our command |
| `bmad-method-sample-data` 0.0.0.dev20261230 | MIT, no release | 259 files and our command |

The operator keeps the five in this repository: nothing goes to conda-forge or upstream.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 modules | the four build, with a command for unix and one for Windows. |
| MASON-CAP-18 one way in | `test_install.mjs` reads the `bmad-method install` command that `--dry-run` prints, and sees `-m` refused. |
| MASON-CAP-18 license | the two packages hold `install.mjs`, `module.json`, the two launchers and this repository's license. |
| MASON-CAP-18 fixed | `skills-lock.json` names `./.pixi/envs/default/share/<package>/skills`, or a 40-character commit. |
| MASON-CAP-18 use | one script of each module prints its usage from both folders; Manticore's 15 skills and Animotion's also start. |
| MASON-CAP-18 samples | a copy equals the package's files; a second copy, the whole set, a path outside it and a target under a file are refused. |
| MASON-CAP-18 tree | `bmad-loop run --dry-run` says 3 ready of 5 tickets. |

The `BMAD recipes` run 53178666754 built and tested the ten recipes at `c75665ffd`. Blender itself is not on conda-forge, so no
test opens it.

## Review

Review 1, 2027-01-01, an independent agent that did not build this, in one pass with 56.1.

| Finding | Severity | Answer |
| --- | --- | --- |
| The sample data's text says its tree is ready for `bmad-loop`, which needs a setting and the newest program | medium | the description and the command name both settings and the program |
| A module's install also lays BMad's newest core tools, so not every file is the same on each run | medium | the requirement names the module's own files; the core tools are `bmad-method`'s |
| The two packages with our command alone carry conda-forge's license text | low | they carry this repository's Apache-2.0 |
| No test covers `--dry-run` or the refusal of `-m` | low | `test_install.mjs` |
| `bmad-sample-data copy` follows a dangling link, takes an empty name for the whole set, and ends in a traceback under a file | low | each is refused with a message |

Each new check was run against the old code and failed there.
