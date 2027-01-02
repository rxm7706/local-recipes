---
title: "the Windows workflow builds and publishes a recipe again"
ticket: 6
status: in-progress
baseline_revision: "07f065241"
---

# 56.6 result

MASON-CAP-18. Minted 2027-01-02 on the operator's ask of that date (the mason Dream's entry).

## What changed

- `.github/workflows/test-windows.yml` tells git to accept names with a colon, and checks out `recipes/` and `.ci_support/` only.
- A dispatch that names a channel writes that channel after conda-forge in the build's `channel_sources`.
- `docs/how-to/github-actions-recipe-ci.md` says so.

## Acceptance

| Case | Evidence |
|---|---|
| MASON-CAP-18 checkout | red: run 53260317032 on main stops at the checkout with "invalid path". Green: run 53261229192 builds `espeak-ng` from a branch that holds the same names. |
| MASON-CAP-18 no channel | run 53261229192 named no channel; its variant table says `channel_sources` is `conda-forge`. |
