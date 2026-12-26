---
type: epic
title: "Provisioned, verified loop homes"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-8, MARSHL-REQ-84, MARSHL-REQ-86, MARSHL-REQ-56, MARSHL-REQ-78, MARSHL-REQ-79, MARSHL-REQ-82, MARSHL-REQ-83, MARSHL-REQ-80, MARSHL-REQ-1, MARSHL-REQ-2, MARSHL-REQ-3, MARSHL-REQ-4, MARSHL-REQ-8, MARSHL-REQ-5, MARSHL-REQ-7, MARSHL-REQ-76, MARSHL-REQ-6, MARSHL-REQ-85, MARSHL-REQ-30, MARSHL-REQ-28, MARSHL-REQ-81]
sources: []
companions: []
after: []
status: done
risk: low
---

# Provisioned, verified loop homes

## Description

**Goal:** the operator can stand up an isolated loop home for any project in one idempotent command — with policy composed and inspectable, adapter configs seeded, preflight run, and isolation from every other home provable. Establishes the package spine, the verdict lattice, the findings registry, and the meta-tests that police every later story.

**Critical path: nothing else can be built until S-1.1 lands.**

## Outcome

Goal: the operator can stand up an isolated loop home for any project in one idempotent command — with policy composed and inspectable, adapter configs seeded, preflight run, and isolation from every other home provable.

## Requirements

- MARSHL-CAP-8: one install yields the whole stack
- MARSHL-REQ-84 (FR-55): Marshal shall ship as a Python distribution that follows the crew convention ← MARSHL-CAP-8
- MARSHL-REQ-86 (FR-57): `marshal --version` shall report Marshal's version and the resolved harness version ← MARSHL-CAP-8
- MARSHL-REQ-56 (FR-32): Marshal shall give merge commits the subject form that downstream consumers key on ← MARSHL-CAP-4
- MARSHL-REQ-78 (FR-49): Marshal shall compose the effective run policy from ordered layers with defined precedence ← MARSHL-CAP-7
- MARSHL-REQ-79 (FR-50): Marshal shall take project-specific values from the project layer, never from an edit to a shared file ← MARSHL-CAP-7
- MARSHL-REQ-82 (FR-53): Marshal shall reject an invalid composed policy before launch ← MARSHL-CAP-7
- MARSHL-REQ-83 (FR-54): Marshal shall show the operator the effective policy and where each value came from ← MARSHL-CAP-7
- MARSHL-REQ-80 (FR-51): Marshal shall select a story's model tier from its declared difficulty, without a between-batch config edit ← MARSHL-CAP-7
- MARSHL-REQ-1 (FR-1): Marshal shall create an isolated loop home for a project slug with one command ← MARSHL-CAP-1
- MARSHL-REQ-2 (FR-2): Marshal shall give each loop home its own Tier-3 backlink and name its project per run with `BMAD_ACTIVE_PROJECT`, independent of every other home ← MARSHL-CAP-1
- MARSHL-REQ-3 (FR-3): Marshal shall resolve a loop home's `implementation-artifacts` to the main checkout's canonical directory, so every consumer sees one Tier-3 store ← MARSHL-CAP-1
- MARSHL-REQ-4 (FR-4): Marshal shall let the operator assert that two or more loop homes are isolated ← MARSHL-CAP-1
- MARSHL-REQ-8 (FR-8): Marshal shall list all loop homes with each home's resolved active project ← MARSHL-CAP-1
- MARSHL-REQ-5 (FR-5): Marshal shall verify at initialization that the run can start ← MARSHL-CAP-1
- MARSHL-REQ-7 (FR-7): Marshal shall seed a loop home with the gitignored adapter configuration that a fresh worktree lacks ← MARSHL-CAP-1
- MARSHL-REQ-76 (FR-47): Marshal shall surface each adapter's first-run requirement and unattended-use caveat once and record it ← MARSHL-CAP-6
- MARSHL-REQ-6 (FR-6): Marshal shall let the operator remove a loop home cleanly ← MARSHL-CAP-1
- MARSHL-REQ-85 (FR-56): Marshal shall be installable as a conda package and as a wheel ← MARSHL-CAP-8
- MARSHL-REQ-30 (FR-180): Preflight shall refuse a loop home that is behind `main` and report one that has diverged from origin ← MARSHL-CAP-1
- MARSHL-REQ-28 (FR-178): Marshal shall isolate a loop agent from the shared git directory, so it cannot mutate repo-wide git state ← MARSHL-CAP-1
- MARSHL-REQ-81 (FR-52): Marshal shall pass all interaction with the underlying orchestrator through one internal module ← MARSHL-CAP-7

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-8 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
