---
type: epic
title: "Fail when the repository has moved past a pack (pyforge-knowledge-packs E05; KNWPCK-CAP-5)"
parent: initiative-pyforge-scribe
covers: [KNWPCK-CAP-5]
invariants: [INV-7, INV-8, INV-10, INV-14, INV-15]
sources: [docs/dreams/pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md]
after: []
refined: true
risk: high
---

# Fail when the repository has moved past a pack (pyforge-knowledge-packs E05; KNWPCK-CAP-5)

## Description

Release Keep. A pull request that moves a version past a pack goes red with one line that says what to do, and never goes green by not looking. It is the PRD's `E05`.

## Outcome

A pull request that moves a version past a pack goes red with one line that says what to do, and never goes green by not looking.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Three answers: This epic shall keep the rule as the PRD states it.
- INV-8 — The message is the next step: This epic shall keep the rule as the PRD states it.
- INV-10 — Writes are named: This epic shall keep the rule as the PRD states it.
- INV-14 — A gap is a person's, and a closed gap leaves: This epic shall keep the rule as the PRD states it.
- INV-15 — A draft is called a draft: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- KNWPCK-CAP-5: IF a repository has moved past a pack's recorded version, THEN the product shall fail its check and name the next step. (E05)
- E05-L01 (PRD `E05` line 1): This epic shall meet line 1 of `E05` as the PRD states it. ← KNWPCK-CAP-5
- E05-L03 (PRD `E05` line 3): This epic shall meet line 3 of `E05` as the PRD states it. ← KNWPCK-CAP-5
- E05-L04 (PRD `E05` line 4): This epic shall meet line 4 of `E05` as the PRD states it. ← KNWPCK-CAP-5
- E05-L05 (PRD `E05` line 5): This epic shall meet line 5 of `E05` as the PRD states it. ← KNWPCK-CAP-5

## Done when

- on a fixture for each reader the check exits 0, then 1 after one version moves, with the message of INV-8; and it exits 2 on an unreadable registry. (PRD `E05`)

## Boundaries

- Non-goal: changing a pack or a record (E06).
- Every way to reach exit 0 without judging a pin has a test that fails.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements, KNWPCK-CAP-5
- dream — docs/dreams/pyforge-knowledge-packs.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E05`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Capability map, the row E05
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md
