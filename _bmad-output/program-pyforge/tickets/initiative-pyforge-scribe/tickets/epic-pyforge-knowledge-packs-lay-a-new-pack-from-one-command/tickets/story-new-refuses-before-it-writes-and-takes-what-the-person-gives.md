---
id: 2
type: story
title: "`new` refuses before it writes, and takes what the person gives"
parent: epic-pyforge-knowledge-packs-lay-a-new-pack-from-one-command
covers: [KNWPCK-CAP-3, E03-L01, E03-L02]
invariants: [INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# `new` refuses before it writes, and takes what the person gives

## Description

A pack of the name, a name that cannot be formed or is over 64 characters, or a config that would not parse after the new block each end the run with exit 2 and nothing written; a failure after the pack folder is made removes it. The name, owner, refresh mode and snapshot file name are taken where given.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A second run of the same name exits 2 with the design system's sentence for a pack that exists and writes nothing; names of punctuation alone and of 80 characters exit 2 with its sentence for a name that cannot be used, and write nothing; a config that would not parse after the new block is exit 2 with `config-invalid`, and nothing is written; `C++` gives `c-knowledge`; a fault put in after the pack's folder is made, which the test first sees made, exits 2 and leaves no folder; a given name, `--owner`, `--refresh` and `--snapshot` each appear in the laid files. A `--name` that the specification's name rule does not accept, and a `--snapshot` that holds a path separator or `..` or is a name that `new` itself lays in `references/`, exit 2 with the design system's sentence and write nothing; a `skills-root`, `link-folders` or `template` value that leaves the root, by `..` or through a link, makes `new` exit 2 with `path-leaves-root` and write nothing. An interrupt raised there leaves no folder either, and the same command then succeeds. So does an interrupt raised after the config block is written or while the link entries are made: the repository is left as it was, and the same command then succeeds.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-lay-a-new-pack-from-one-command/epic-pyforge-knowledge-packs-lay-a-new-pack-from-one-command.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E03`, lines 1, 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-9`, `pyforge-knowledge-packs:AD-10`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
