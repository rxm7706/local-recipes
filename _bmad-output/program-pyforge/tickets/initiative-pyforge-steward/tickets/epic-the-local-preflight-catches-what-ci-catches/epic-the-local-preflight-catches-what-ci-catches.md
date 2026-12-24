---
type: epic
title: "The local preflight catches what CI catches, and fixes what a machine can fix (STEWRD-CAP-208)"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-75, STEWRD-CAP-208]
sources: []
companions: []
after: []
status: done
risk: low
---

# The local preflight catches what CI catches, and fixes what a machine can fix (STEWRD-CAP-208)

## Description

Minted 2026-12-20 from the steward Dream's entry of that day ("The local preflight catches what CI catches, and fixes what a machine can fix"). PR #2 on the new repository went red in CI on ten jobs after the local checks had passed every file they ran. Four gaps: nothing fixes ruff lint at commit time; `pr-preflight` skips the `lint-types` lanes when the diff touches no path the lint workflow's `changes` job lists; the full preflight judges the branch tip, where CI tests the pull request's merge into `main`; and a lane runs without what its CI job installs and sets before it (herald's live-tree half without `HERALD_DOCS_SITE_REQUIRED`), while local branches and tags `origin` lacks go unremarked. This is a new capability, not a fix of one a done Epic carries, so it has an Epic of its own (a fix-forward Story joins its done Epic, as `.agents/memory/feedback/a-fix-forward-story-joins-its-done-epic.md` has it).

**HARD boundaries:**
- The hook never starts pixi (pre-commit stashes unstaged changes while a hook runs; `.pre-commit-config.yaml`'s header says why) and lints only the files `lint-types` lints, each with its owner's configuration.
- The preflight keeps its exit codes and output contract (`contract.md`); the receipt is never the run's verdict.
- No CI workflow changes: the local side follows CI, never the reverse.
- No `blocked` key of the capability ledger flips.

## Outcome

A commit carries no lint ruff can fix, a lint finding CI's `lint-types` would make is made by `pr-preflight` first, and a green full preflight means a head CI tests the way the preflight did.

## Requirements

- STEWRD-REQ-75 (FR-76): Steward's local gates shall fix ruff's fixable lint in the working tree, stage nothing and stop the commit, and run what CI runs. ← STEWRD-CAP-208
- STEWRD-CAP-208: Steward's local gates shall catch what CI catches, a commit hook fixing ruff's fixable lint and the full preflight testing what CI tests.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-75 and STEWRD-CAP-208 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements
- Dream — docs/dreams/pyforge-steward.md, entry "2026-12-20 — The local preflight catches what CI catches, and fixes what a machine can fix"

## Notes

- Minted 2026-12-20 with Story 169.1, which builds all four bullets: they share `preflight.py` and the lint runner's configuration resolution, so one Story verifies them together (slice.md: stories touching the same code form one lane).
