---
id: 1
type: story
title: "The config is the registry, and it refuses what it cannot read"
parent: epic-pyforge-knowledge-packs-install-and-prepare-a-repository
covers: [KNWPCK-CAP-1]
invariants: [INV-12, INV-18]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: ["69.5"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The config is the registry, and it refuses what it cannot read

## Description

The config's schema 1 with its keys, the blocks of packs, snapshots, pins, known gaps and wanted tools, how a command finds the root and the file, and blocks appended as text and parsed before write. Its schema is in `contracts/`.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Every key of the table is read; an unknown key, a missing required key, a value outside its set and two packs of one name each exit 2 with `config-invalid`; an unknown schema exits 2 with `contract-unknown` and names `page move`; `--root`, `--config`, the environment variable, the root file and `.agents/` are each tried in that order, and a named file that does not exist exits 2 with `config-missing` and tries nothing else; a config with comments and another table order survives an added block; a pin block with no reader is read and marked; the schema has no field for a version outside a gap row. Until Story 60.1 builds `check`, these tests call the library and assert the returned items and the exit that the one exit function in `cli` gives for them.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-install-and-prepare-a-repository/epic-pyforge-knowledge-packs-install-and-prepare-a-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section Invariants
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-4`, `pyforge-knowledge-packs:AD-15`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
