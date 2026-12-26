---
type: epic
title: "Install the product and prepare a repository (pyforge-knowledge-packs E01; KNWPCK-CAP-1)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-1]
invariants: [INV-2, INV-4, INV-6, INV-9, INV-10, INV-12, INV-18]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: high
---

# Install the product and prepare a repository (pyforge-knowledge-packs E01; KNWPCK-CAP-1)

## Description

Release Keep. A repository installs a released package and is ready for its first pack with one command. It is the PRD's `E01`.

## Outcome

A repository installs a released package and is ready for its first pack with one command.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Installed, never copied: This epic shall keep the rule as the PRD states it.
- INV-4 — No usage data: This epic shall keep the rule as the PRD states it.
- INV-6 — Released from its folder: This epic shall keep the rule as the PRD states it.
- INV-9 — Offline: This epic shall keep the rule as the PRD states it.
- INV-10 — Writes are named: This epic shall keep the rule as the PRD states it.
- INV-12 — Where, never what: This epic shall keep the rule as the PRD states it.
- INV-18 — The contract has a number: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-1: WHEN a repository runs the product's first command, the product shall write a config and, for a named tool, a draft pack. (E01)
- E01-L01 (PRD `E01` line 1): This epic shall meet line 1 of `E01` as the PRD states it. ← KNWPCK-CAP-1
- E01-L02 (PRD `E01` line 2): This epic shall meet line 2 of `E01` as the PRD states it. ← KNWPCK-CAP-1
- E01-L03 (PRD `E01` line 3): This epic shall meet line 3 of `E01` as the PRD states it. ← KNWPCK-CAP-1
- E01-L04 (PRD `E01` line 4): This epic shall meet line 4 of `E01` as the PRD states it. ← KNWPCK-CAP-1
- E01-L05 (PRD `E01` line 5): This epic shall meet line 5 of `E01` as the PRD states it. ← KNWPCK-CAP-1

## Done when

- on a clean fixture repository the installed product answers `--version`, `init` leaves a registry and settings, and a second `init` changes nothing. (PRD `E01`)

## Boundaries

- Non-goal: what makes a pack good (E02), laying a pack (E03), reading versions (E04).
- The product's code is new, in `src/domains/pyforge-knowledge-packs/`; it imports nothing of the estate.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-1
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E01`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E01
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
