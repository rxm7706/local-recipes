---
id: 1
type: story
title: "One model of a finding, one way to an exit value, in text and in JSON"
parent: epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi
covers: [MCHSTP-CAP-1, MCHSTP-CAP-7, E01-L04, E01-L05, E01-L06, E01-L08, E07-L04]
invariants: [INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md]
after: ["212.2", "212.3", "212.4", "212.5"]
surface: ["src/domains/pyforge-machine-setup/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# One model of a finding, one way to an exit value, in text and in JSON

## Description

The closed list of codes with kind, word, text, next step and who may take it, as the design system writes them; the exit value that follows from the kinds; the endings; text and JSON from one model; and the escape of text from outside.

## Requirements

- E01-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1
- E01-L05: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1
- E01-L06: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1
- E01-L08: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-1
- E07-L04: This Story shall meet the line as the PRD states it. ← MCHSTP-CAP-7

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-machine-setup/pixi.toml test` exits 0; every code of the design's table has a fixture and a code outside it fails; each ending of the design's table that needs no write gives its words and value; a fault thrown at the edge of each module, with a marker value in its message, gives `unexpected`, exits 2 and shows no marker; Ctrl-C and a closed pipe exit 130, the second with no message; an escape sequence, NUL and invalid UTF-8 come out escaped; a fixture of each code is equal in text and JSON.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi/epic-pyforge-machine-setup-start-on-a-computer-that-has-only-pixi.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/prd-pyforge-machine-setup-2026-12-27/prd-pyforge-machine-setup-2026-12-27.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/arch-spine-pyforge-machine-setup-2026-12-27/arch-spine-pyforge-machine-setup-2026-12-27.md, `pyforge-machine-setup:AD-13`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/test-design-pyforge-machine-setup-2026-12-27/test-design-pyforge-machine-setup.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-machine-setup/ux-system-pyforge-machine-setup-2026-12-27/ux-system-pyforge-machine-setup.md

## Notes

- Unknown: The operator, before this Story starts: how many minutes did one computer take by the guide alone? The rehearsal of 220.4 is compared with that figure, and the figure cannot be taken afterwards.
