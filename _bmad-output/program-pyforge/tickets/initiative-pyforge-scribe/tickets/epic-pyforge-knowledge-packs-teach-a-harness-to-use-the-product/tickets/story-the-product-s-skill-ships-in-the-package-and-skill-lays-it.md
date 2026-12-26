---
id: 1
type: story
title: "The product's skill ships in the package and `skill` lays it"
parent: epic-pyforge-knowledge-packs-teach-a-harness-to-use-the-product
covers: [KNWPCK-CAP-7, E07-L01, E07-L02]
invariants: [INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/research/t4-harness-loading.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md]
after: ["58.3", "61.2"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The product's skill ships in the package and `skill` lays it

## Description

One skill that says when to lay a pack, how to fill one, how to read a red check and how to refresh; it names commands and no harness and is no pack.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The laid skill passes the specification's validator and the card rules; a scan finds none of the seven harness names; it carries no contract key and does not count against the pack limit; every command it names is one the installed product has, and it names `new`, `check`, `refresh` and `page refresh`. `skill` lays the folder under the skills root with an entry in each link folder by the link rules of pyforge-knowledge-packs:AD-9, and a second run after the laid `SKILL.md` was changed restores the bytes of the first run; a folder of that name whose `metadata` holds no release, in the skills root or in a link folder, is left, and `skill` exits 2 with the design system's sentence and writes nothing; a link folder that resolves to the skills root gets no entry, and the laid folder is byte-equal to that of a run without it; a `skills-root`, `link-folders` value that leaves the root, by `..` or through a link, makes `skill` exit 2 with `path-leaves-root` and write nothing. An interrupt raised while `skill` writes leaves no folder of the skill's name, and the same command then succeeds.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-teach-a-harness-to-use-the-product/epic-pyforge-knowledge-packs-teach-a-harness-to-use-the-product.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E07`, lines 1, 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions of the first release, `pyforge-knowledge-packs:AD-13`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
