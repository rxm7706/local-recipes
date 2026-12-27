---
type: epic
title: "Save the private files in one locked archive (pyforge-machine-setup E05; MCHSTP-CAP-5, MCHSTP-CAP-6)"
parent: initiative-pyforge-steward
covers: [MCHSTP-CAP-5, MCHSTP-CAP-6]
invariants: [INV-4, INV-5, INV-7, INV-8, INV-9, INV-10]
sources: [docs/dreams/pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md]
after: []
refined: true
risk: high
---

# Save the private files in one locked archive (pyforge-machine-setup E05; MCHSTP-CAP-5, MCHSTP-CAP-6)

## Description

Release Match, `E05` of the PRD.

## Outcome

A save on one system makes a file that opens with either secret and holds what the lists name.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — A person writes: This epic shall keep the rule as the PRD states it.
- INV-5 — No value shown: This epic shall keep the rule as the PRD states it.
- INV-7 — Trust never travels: This epic shall keep the rule as the PRD states it.
- INV-8 — Never in clear: This epic shall keep the rule as the PRD states it.
- INV-9 — Refuse before the first write: This epic shall keep the rule as the PRD states it.
- INV-10 — Twice is once: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- MCHSTP-CAP-5: WHEN a person saves, the product shall write the listed private files into one new archive that only their passphrase or recovery code opens. (E05)
- MCHSTP-CAP-6: WHEN a person restores an archive, the product shall write its files closed to others, and none over a file that changed here. (E06)
- E05-L01 (PRD `E05` line 1): This epic shall meet line 1 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L02 (PRD `E05` line 2): This epic shall meet line 2 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L03 (PRD `E05` line 3): This epic shall meet line 3 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L04 (PRD `E05` line 4): This epic shall meet line 4 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L05 (PRD `E05` line 5): This epic shall meet line 5 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L06 (PRD `E05` line 6): This epic shall meet line 6 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L07 (PRD `E05` line 7): This epic shall meet line 7 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L08 (PRD `E05` line 8): This epic shall meet line 8 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L09 (PRD `E05` line 9): This epic shall meet line 9 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E05-L10 (PRD `E05` line 10): This epic shall meet line 10 of `E05` as the PRD states it. ← MCHSTP-CAP-5
- E06-L10 (PRD `E06` line 10): This epic shall meet line 10 of `E06` as the PRD states it. ← MCHSTP-CAP-6

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 217.1 | The lock makes, opens and closes an archive in one process | MCHSTP-CAP-5, E05-L02 |
| 217.2 | One module says what may travel, and trust never does | MCHSTP-CAP-5, MCHSTP-CAP-6, E05-L04, E05-L05, E06-L10 |
| 217.3 | Save writes one new archive after both secrets are typed back | MCHSTP-CAP-5, E05-L01, E05-L07, E05-L08, E05-L10 |
| 217.4 | A save goes on only from the archive that this computer last used | MCHSTP-CAP-5, E05-L02, E05-L03, E05-L06, E05-L09 |

## Done when

- A save on one system makes a file that opens with either secret and holds what the lists name.

## Boundaries

- The person moves the archive; the product sends it nowhere (`E12`).
- Non-goal: a passphrase of the person's own choice.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-5
- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, MCHSTP-CAP-6
- dream — docs/dreams/pyforge-machine-setup.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
