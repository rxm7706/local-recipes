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
- The workflow builds `bmad-method-skills` as well, 15 recipes in all.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 opt-in | the keep step and the `publish` job both ask for `inputs.upload_channel`, which a pull request does not have. |
| MASON-CAP-18 all or none | `publish` has `needs: install`, and `install` is the five platforms. |
| MASON-CAP-18 every platform | run 53188255533 at `0defbacb1`: five platforms passed, and the job lists 27 files, each name once. |
| MASON-CAP-18 keep | `--skip-existing`. No second upload has run, so CI has not shown the skip. |
| MASON-CAP-18 recipes | a lock of the packages from the SelfExplainML channel resolved for linux-64, linux-aarch64, osx-64, osx-arm64 and win-64. |

The operator's channel holds the 27 files since that run.
