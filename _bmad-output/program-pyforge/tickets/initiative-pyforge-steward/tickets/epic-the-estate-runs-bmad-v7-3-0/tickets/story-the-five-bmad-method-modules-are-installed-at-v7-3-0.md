---
id: 2
type: story
title: "the five BMAD-METHOD modules are installed at v7.3.0"
parent: epic-the-estate-runs-bmad-v7-3-0
covers: [STEWRD-CAP-210, STEWRD-REQ-77]
after: [1]
refined: true
hitl: false
risk: medium
---

# the five BMAD-METHOD modules are installed at v7.3.0

## Description

The apply moves the five BMAD-METHOD rows to v7.3.0, `bmad-distill` joins the core-tools row, the two retired skills go, and the pages generated from the lock are regenerated. Builds after doctor Story 87.1.

## Requirements

- **STEWRD-CAP-210 — rows:** The five BMAD-METHOD rows of the module set shall name `v7.3.0` and its commit.
- **STEWRD-CAP-210 — distill:** The core-tools row shall list `bmad-distill` as an installed skill.
- **STEWRD-CAP-210 — retired:** The tree shall hold neither `bmad-ingest` nor `bmad-qa-generate-e2e-tests`.
- **STEWRD-CAP-210 — generated:** The estate catalog, the skills catalog and the Cursor rules shall match the installed skills.
- **STEWRD-CAP-210 — ruling:** The module set's comment shall cite the operator's ruling of 2026-12-22.

## Invariants & Boundaries

- Must not change: the `bmad-method` pin, the TEA, bmad-loop and Skill Forge rows, or a tracked override's meaning.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| apply | `steward upgrade bmad-core --target v7.3.0 --apply` | every step `ok`, verdict ok | run, read the exit code |
| lock | `skill-lock-check` | exit 0 | run |
| generated | `bmad-estate-check`, `bmad-cursor-mdc-check`, `docs-currency-check` | exit 0 | run |
| gate | full `pr-preflight` | exit 0 | run |

Verify: steward upgrade bmad-core --target v7.3.0 --apply ends ok; skill-lock-check, bmad-estate-check, bmad-cursor-mdc-check, v6-planning-path-check and docs-currency-check exit 0; a full pr-preflight exits 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/epic-the-estate-runs-bmad-v7-3-0.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-22
