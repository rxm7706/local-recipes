---
id: 1
type: story
title: "Recorded transcripts are graded into one row"
parent: epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not
covers: [KNWPCK-CAP-10, E10-L04, E10-L05, E10-L06, E10-L07]
invariants: [INV-3]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md]
after: ["63.2", "64.2", "64.3"]
surface: ["src/domains/pyforge-knowledge-packs/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Recorded transcripts are graded into one row

## Description

Grading by the expected strings, the row's fields and no averaging, with no session and no ask. The schemas of the row and the grading transcript are in `contracts/`.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. Recorded transcripts score as expected; an answer agrees only when it holds every `Expect:` string, letter case set aside; a pack with no gain is noted `proof-no-gain`; two harnesses are never averaged; transcripts written by hand are graded and the row says so; `prove --grade` needs no `--ask` and starts no process; it reads `run.toml` and appends one row holding pack, date, harness, version, model, questions, with, without, set aside, how and limited, and does not append an equal row again; with no `proofs-file`, a run file that is missing or lacks pack, date, harness or version, or a question with no `transcripts/<question>-<arm>.json` for either arm, it exits 2 with the design system's sentence for that case and writes nothing.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not/epic-pyforge-knowledge-packs-show-that-a-pack-helps-or-not.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section `E10`, lines 4, 5, 6, 7
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, section Decisions for later releases, `pyforge-knowledge-packs:AD-19`, `pyforge-knowledge-packs:AD-22`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/test-design-pyforge-knowledge-packs-2026-12-25/test-design-pyforge-knowledge-packs.md, section Coverage plan
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md

## Notes

- Unknown: The operator, who approves the revisited Stories: has this release's plan been revisited against what the earlier releases taught, as the PRD's Scope asks before the first Story of a release?
