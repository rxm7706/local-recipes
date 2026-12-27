---
id: 1
type: story
title: "The watch reads public release lists on a person's ask"
parent: epic-pyforge-knowledge-packs-name-each-upstream-release-no-pack-has-read
covers: [KNWPCK-CAP-11, E11-L01, E11-L02, E11-L03]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: ["65.1"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The watch reads public release lists on a person's ask

## Description

The places a pack's `pack.toml` names, asked with the standard library alone; nothing of the repository is sent; a commit pin compares with the newest matching tag's commit; what cannot be read is said.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Recorded answers for each kind of list; a commit pin compares with the tag's commit; a refused, limited, unparseable or cut answer is `upstream-unreadable` and exit 2, never "nothing newer"; a test asserts that the requests hold nothing of the repository; without `--ask` it exits 2 with the sentence that asks for it and opens no connection; the output names the pack, the pin, the recorded version and the newer release; the exit is 0 or 2 only. An answer that redirects to another host is `upstream-unreadable` and no request reaches that host; a tag the pattern does not match is passed over, and a list where none matches, or a source of an unknown kind, is `upstream-unreadable`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-name-each-upstream-release-no-pack-has-read/epic-pyforge-knowledge-packs-name-each-upstream-release-no-pack-has-read.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E11`, lines 1, 2, 3
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-20`, `pyforge-knowledge-packs:AD-22`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
