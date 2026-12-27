---
type: epic
title: "Name each upstream release no pack has read (pyforge-knowledge-packs E11; KNWPCK-CAP-11)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-11]
invariants: [INV-3]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: medium
---

# Name each upstream release no pack has read (pyforge-knowledge-packs E11; KNWPCK-CAP-11)

## Description

Release Prove. A person learns of a release a pack has not read, without any build failing. It is the PRD's `E11`.

## Outcome

A person learns of a release a pack has not read, without any build failing.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-3 — A person's ask, each time: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-11: WHEN a person asks, the product shall name each upstream release that no pack has read. (E11)
- E11-L01 (PRD `E11` line 1): This epic shall meet line 1 of `E11` as the PRD states it. ← KNWPCK-CAP-11
- E11-L02 (PRD `E11` line 2): This epic shall meet line 2 of `E11` as the PRD states it. ← KNWPCK-CAP-11
- E11-L03 (PRD `E11` line 3): This epic shall meet line 3 of `E11` as the PRD states it. ← KNWPCK-CAP-11

## Done when

- on a recorded upstream answer the command names the pack, its recorded version and the newer release; with the network cut it exits 2 and names what it could not read. (PRD `E11`)

## Boundaries

- A report, not a check: it never fails a build.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-11
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E11`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E11
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
