---
id: 2
type: story
title: "`init` writes the config and nothing else, and refuses a second time"
parent: epic-knowledge-packs-install-and-prepare-a-repository
covers: [KNWPCK-CAP-1, E01-L01, E01-L02, E01-L03]
invariants: [INV-4, INV-9, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# `init` writes the config and nothing else, and refuses a second time

## Description

`init` writes `knowledge-packs.toml`, prints each path it wrote and exits 2 where a config exists. It works in a repository with no Python project, finds the root and the config in the order the spine gives, and sends no usage data.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. A file-system watch shows only the named writes; a second run writes nothing and exits 2; a JavaScript-only fixture works; `--root`, `--config`, the environment variable and `.agents/` are each tried; a config the release cannot read is `config-invalid`; the installed commands run in the sandbox without network or process start.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-knowledge-packs-install-and-prepare-a-repository/epic-knowledge-packs-install-and-prepare-a-repository.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/prd-knowledge-packs-2026-12-25/prd-knowledge-packs-2026-12-25.md, section `E01`, lines 1, 2, 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/arch-spine-knowledge-packs-2026-12-25/arch-spine-knowledge-packs-2026-12-25.md, section Decisions, `knowledge-packs:AD-3`, `knowledge-packs:AD-4`, `knowledge-packs:AD-9`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/test-design-knowledge-packs-2026-12-25/test-design-knowledge-packs.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/knowledge-packs/ux-system-knowledge-packs-2026-12-25/ux-system-knowledge-packs.md
