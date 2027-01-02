---
title: "the BMAD workflow publishes to a channel"
ticket: 3
status: built
baseline_revision: "045b88f73"
---

# 56.3 result

MASON-CAP-18. Minted 2027-01-01 on the operator's ask of that date (the mason Dream's entry).

## What changed

- `.github/workflows/bmad-recipes.yml` takes the input `upload_channel`. With it, each platform keeps its packages, and the
  new `publish` job uploads them once the five platforms passed.
- The workflow builds five more recipes, 15 in all: `bmad-method-skills`, `bmad-labs-skills`, `bmad-autopilot`, `bmalph` and
  `bmad-suite`.
- A dispatch that uploads is not cancelled by a later one.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 opt-in | the keep step and the `publish` job both ask for `inputs.upload_channel`, which a pull request does not have. |
| MASON-CAP-18 all or none | `publish` has `needs: install`, and `install` is the five platforms. |
| MASON-CAP-18 every platform | run 53188255533 at `0defbacb1`: five platforms passed, and the job lists 27 files, each name once. |
| MASON-CAP-18 keep | `--skip-existing`. Against a local server that answers 409, "exists already", for the file, the same command exits 0 and sends nothing more. No second upload to the real channel has run. |
| MASON-CAP-18 recipes | `pixi lock` with each of the 15 packages pinned to SelfExplainML, `bmad-autopilot` on unix alone, exits 0 for linux-64, linux-aarch64, osx-64, osx-arm64 and win-64. The lock names all 27 files. |

The operator's channel holds the 27 files since that run.

## Known gap

A noarch package that is the same for every platform is built once per platform under one name, and the upload takes
linux-64's. So for eight packages Windows users get the file that Linux built, while the Windows job tested its own.

## Review

Review 1, 2027-01-01, an independent agent that did not build this, with the two commits after it: PASS.

| Finding | Severity | Answer |
| --- | --- | --- |
| A second dispatch on the same ref cancels a run that is uploading | medium | a run that uploads is not cancelled |
| The log does not show that an existing file is skipped | medium | the uploader prints nothing for it, with `RUST_LOG` or `-v` either; shown against a local server instead |
| Windows users get noarch files that Linux built | low | named above |
| Two `conda-forge.yml` comments described the feedstocks as they were | low | corrected |
| This file named one of the five added recipes, and gave no package list for the lock | low | corrected; the lock was run again |
| The program check could find a program elsewhere on the machine | low | it looks in the project's environment |
| It was not visible that `tickets.py` set the six `done` marks | low | it did: `tickets.py mark <epic> <n> done` |
| The pull request cited a run of the old install line as a test of the new one | low | reworded |
