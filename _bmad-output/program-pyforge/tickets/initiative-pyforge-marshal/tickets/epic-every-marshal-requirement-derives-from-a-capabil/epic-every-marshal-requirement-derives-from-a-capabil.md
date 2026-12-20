---
type: epic
title: "Every marshal requirement derives from a capability, and the harness carries the rule (spec-one-chain-per-station CAP-5 amended; spec-pyforge-marshal CAP-297)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-17, MARSHL-CAP-297, MARSHL-REQ-123, MARSHL-REQ-142, MARSHL-REQ-143, MARSHL-REQ-147, MARSHL-REQ-148, MARSHL-REQ-118, MARSHL-REQ-119, MARSHL-REQ-125, MARSHL-REQ-127, MARSHL-REQ-128, MARSHL-REQ-129]
sources: []
companions: []
after: []
status: in-progress
risk: low
---

# Every marshal requirement derives from a capability, and the harness carries the rule (spec-one-chain-per-station CHNSTN-CAP-5 amended; spec-pyforge-marshal MARSHL-CAP-297)

## Description

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit ("yes forbid it"; ruling (a): FR-120 ← MARSHL-CAP-14, MARSHL-CAP-15). Story 108.1 re-points the five requirements that cite a Spec Constraint at the capabilities the Constraint bounds, lets A-04, A-05, P-10 and L-01 name the Constraints they implement, restores the Spec text the pilot fold cut (124 placeholder titles, 11 one-letter titles, 138 placeholder bullets, 280 cut bullets), and carries the rule into every harness run through `_bmad/custom/` — `bmad-prd.toml`, `bmad-architecture.toml`, `bmad-spec.toml` (`persistent_facts`) and the `fr-arrow` review lens in `bmad-build.toml`, the placement Story 74.3 set for the feature-flag mandate. Story 108.2 (the 33 lettered NFRs name the capabilities they bound; ruling (c)) is minted `backlog` as the owner of the marshal rows the upgraded `fr-without-cap` baseline carries. A chore epic under `spec-one-chain-per-station` CHNSTN-CAP-5 as amended and MARSHL-CAP-8; no CAP, no flag.
**HARD boundaries:**
- No CAP is renumbered, added or removed; `SPEC.md` is never hand-edited (memlog decision, script render, both self-validate passes logged); 292 capability lines before and after.
- No FR number, title or body changes beyond the five arrows; no marshal code changes.
- A mandate lives in `_bmad/custom/*.toml`, never in an installer-owned `SKILL.md`.

## Outcome

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit ("yes forbid it"; ruling (a): FR-120 ← MARSHL-CAP-14, MARSHL-CAP-15).

## Requirements

- MARSHL-CAP-12: Marshal shall let a team layer the model onto a repository that already ships, reviewing what will change before anything is written
- MARSHL-CAP-13: Marshal shall let an installed repo prove in CI that it still conforms to the model
- MARSHL-CAP-14: Marshal shall let a maintainer create a new repository already born Dream-first
- MARSHL-CAP-15: Marshal shall let an installed repository take a later model version without hand edits and without reaching the team's own work
- MARSHL-CAP-17: Marshal shall give a repo a legible record of what Genesis owns in it and what it has already done
- MARSHL-CAP-297: One verb shall tell an operator which two versions a repo is on: the CLI release and the operating model
- MARSHL-REQ-123 (FR-101): `marshal seed update --force` shall map to Copier `run_recopy` semantics and require explicit confirmation ← MARSHL-CAP-15
- MARSHL-REQ-142 (FR-120): Genesis shall wrap Copier through its public API only, with no reliance on `Worker` internals or private modules ← MARSHL-CAP-14, MARSHL-CAP-15
- MARSHL-REQ-143 (FR-121): Genesis shall gate Copier's code-executing template features behind an explicit `--unsafe` flag ← MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-12
- MARSHL-REQ-147 (FR-125): `marshal seed version` shall report both the CLI version and the bundled model version ← MARSHL-CAP-297, MARSHL-CAP-17
- MARSHL-REQ-148 (FR-126): Marshal shall give seed failures distinct, documented non-zero exit codes per failure mode: conformance, precondition and internal error ← MARSHL-CAP-13
- MARSHL-REQ-118 (FR-96): Update shall order migrations by model semver, apply each exactly once and record it in state's `migrations_applied[]` ← MARSHL-CAP-15, MARSHL-CAP-17
- MARSHL-REQ-119 (FR-97): Migrations shall touch only `copied-managed`, `generated-derived` and `hybrid-managed-region` artifacts, and offer a `copied-seeded` change without imposing it ← MARSHL-CAP-15
- MARSHL-REQ-125 (FR-103): The state file shall carry a prominent do-not-hand-edit header ← MARSHL-CAP-17
- MARSHL-REQ-127 (FR-105): Genesis shall treat Copier's answers file, when used, as a second tool-owned file and never hand-edit it ← MARSHL-CAP-17
- MARSHL-REQ-128 (FR-106): Genesis shall compute content hashes over managed files and managed regions, enabling FR-86 and FR-90 ← MARSHL-CAP-17, MARSHL-CAP-11
- MARSHL-REQ-129 (FR-107): Genesis shall track the state file in git, as repo metadata and not scratch ← MARSHL-CAP-17

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-12, MARSHL-CAP-13, MARSHL-CAP-14, MARSHL-CAP-15, MARSHL-CAP-17, MARSHL-CAP-297 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 108` (ledger key `epic-108`: in-progress).
