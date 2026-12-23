---
title: "87.1: the specification linter runs from Doctor's package"
type: feature
ticket: 1
created: '2026-12-22'
status: ready-for-dev
story: 87-1-the-specification-linter-runs-from-doctor-s-package
spec: spec-pyforge-doctor
difficulty: medium
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green
covers: [DOCTOR-CAP-114, DOCTOR-REQ-43]
surface: ["src/shared/packages/pyforge-doctor/**", "tests/scripts/**", "scripts/**", "_bmad-output/program-pyforge/tickets/**", "docs/dreams/pyforge-doctor.md", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 87.1 plan

## Intent

Keep the `spec-lint` gate judging after BMAD v7.3.0, which ships no linter and deletes the installed one.

## Tasks

1. Write a test that runs the source on a fixture tree with no linter under `_bmad/`; run it red.
2. Move the v7.2.1 `spec_lint.py` into Doctor's package with its upstream licence notice, and read it there.
3. Point the tickets whose context names the old path at the new one.
4. Run both halves of the doctor suite in `-e pyforge-doctor`, and `ticket-trace`.

## Verification

- `pixi run -e pyforge-doctor pyforge-doctor-test`
- `pixi run -e pyforge-doctor pyforge-doctor-live-test`
- `pixi run -e pyforge-guild detectors-ci`
