---
id: 2
type: story
title: "`prove` asks each question in both copies and writes a row"
parent: epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not
covers: [KNWPCK-CAP-10, E10-L01, E10-L02, E10-L03, E10-L08]
invariants: [INV-3, INV-10, INV-15]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: [1]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# `prove` asks each question in both copies and writes a row

## Description

The run: two scratch copies of the tracked files outside the repository, each question asked in both through an adapter, the transcripts graded, the results file written, the row appended, and each pack's last proof shown in the catalog.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. With a fixture adapter that replays transcripts, a listing shows that neither copy holds the questions file and the second holds no file of the pack; a question whose transcript shows a read outside its copy counts for neither side and the row says how many; an adapter that cannot limit tools or list opened files is not started, and the run takes the hand route and exits 2; the catalog shows the row and `--check` exits 1 after a row changes; without `--ask` nothing starts and the exit is 2 with the sentence that asks for it; a draft has no proof. `run.toml` is written before any session; a scratch folder inside the repository, a harness the table does not list and a config with no `proofs-file` each exit 2 with the design system's sentence, with no copy and no session; for a harness with no adapter both copies and the run file are laid, the hand route is printed and the exit is 2. With a fixture adapter the model is in `run.toml` and in the row, and `prove --grade` on the same folder leaves one row.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not/epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E10`, lines 1, 2, 3, 8
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-16`, `pyforge-knowledge-packs:AD-19`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md
