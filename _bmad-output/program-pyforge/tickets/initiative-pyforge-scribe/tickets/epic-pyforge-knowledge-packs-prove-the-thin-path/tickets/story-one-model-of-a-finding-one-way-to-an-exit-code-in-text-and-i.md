---
id: 2
type: story
title: "One model of a finding, one way to an exit code, in text and in JSON"
parent: epic-pyforge-knowledge-packs-prove-the-thin-path
covers: [KNWPCK-CAP-2]
invariants: [INV-7]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# One model of a finding, one way to an exit code, in text and in JSON

## Description

The finding model, the closed code list of release Keep with each code's one level, the line format, the last line, the limits note and the JSON document that every checking command uses, with its schema in `contracts/`. The one function in `cli` that computes the exit (pyforge-knowledge-packs:AD-8) is made here, with the one wrapper that turns an error or an interrupt into exit 2.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. For each of the three levels a fixture gives its exit code; an uncaught error exits 2; a run with both cannot-judge items and findings prints both item lines and the design system's last line and exits 2; the model raises its own error for a code that is not in the list; text and JSON hold the same items and the JSON validates against its schema; `NO_COLOR` and ASCII output hold as the design system says. Until Story 60.1 builds `check`, these tests call the library and assert the returned items and the exit that the one exit function in `cli` gives for them. An uncaught error, an interrupt raised inside a function, an output pipe closed by its reader, a write that fails and an unknown flag each exit 2, with the design system's sentence where one can be written and no traceback. A value that holds the escape character, NUL, a carriage return, a line feed, a byte that is not UTF-8 and a letter outside ASCII prints as the design system says, with the output stream set to `cp1252` too.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-prove-the-thin-path/epic-pyforge-knowledge-packs-prove-the-thin-path.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-8`
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-22`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- The test that every code has a fixture is Epic 70's: the codes are raised by later Stories.
