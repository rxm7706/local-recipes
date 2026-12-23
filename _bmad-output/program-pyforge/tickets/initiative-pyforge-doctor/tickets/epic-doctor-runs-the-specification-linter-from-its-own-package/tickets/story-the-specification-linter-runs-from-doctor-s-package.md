---
id: 1
type: story
title: "the specification linter runs from Doctor's package"
parent: epic-doctor-runs-the-specification-linter-from-its-own-package
covers: [DOCTOR-CAP-114, DOCTOR-REQ-43]
after: []
refined: true
hitl: false
risk: medium
---

# the specification linter runs from Doctor's package

## Description

The v7.2.1 linter moves into `pyforge.doctor` under its upstream licence; the `spec-lint` source reads that copy, and the tickets that name the old path name the new one.

## Requirements

- **DOCTOR-CAP-114 — module:** The linter shall be a module of `pyforge.doctor`.
- **DOCTOR-CAP-114 — source:** The `spec-lint` source shall read the linter from Doctor's package.
- **DOCTOR-CAP-114 — absent:** IF `_bmad/` holds no linter, THEN the `spec-lint` source shall still measure every initiative.
- **DOCTOR-CAP-114 — context:** No ticket's context shall name `_bmad/method/scripts/spec_lint.py`.
- **DOCTOR-CAP-114 — rules:** The linter's findings on this checkout shall not change.

## Invariants & Boundaries

- Must not change: the linter's rules, the source's exit codes, or which ticket files it reads.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| absent | a fixture tree with no linter under `_bmad/` | one row for each initiative, not `spec-lint-unavailable` | unit test, red before the move |
| planted | a vague qualifier on an initiative ticket | one fail naming the initiative | unit test |
| context | `ticket-trace` on this checkout | exit 0, no missing context path | run |

Verify: on a tree with no spec_lint.py under _bmad/ the spec-lint source measures every initiative; a planted vague qualifier fails; ticket-trace exits 0; both doctor suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-runs-the-specification-linter-from-its-own-package/epic-doctor-runs-the-specification-linter-from-its-own-package.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-22
