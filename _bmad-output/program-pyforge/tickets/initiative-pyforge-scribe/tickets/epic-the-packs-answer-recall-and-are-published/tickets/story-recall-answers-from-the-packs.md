---
id: 1
type: story
title: "recall answers from the packs"
parent: epic-the-packs-answer-recall-and-are-published
covers: [SCRIBE-CAP-48, SCRIBE-REQ-32]
after: ['50.2']
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.scribe.recall_knowledge_packs
  provider: openfeature-file
  default: {production: off, staging: on, dev: on}
  scope: global
  fallback: "the compile reads no knowledge pack, and scribe recall returns no node of one"
  cleanup: "90 days after the flag is ON in every environment (Q4); scribe files the removal story"
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/models.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py", "src/shared/packages/pyforge-scribe/tests/unit/**", "src/shared/packages/pyforge-scribe/tests/meta/test_public_contract.py", "src/shared/packages/pyforge-scribe/tests/fixtures/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/tests/unit/test_flags.py", "src/platform/tests/test_openfeature_file_flags.py", "docs/governance/flag-inventory/pyforge-scribe.md", ".agents/skills/pyforge-scribe/0.1.4/**", ".agents/skills/pyforge-scribe/skill-brief.yaml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# recall answers from the packs

## Description

Scribe's compile reads each pack's card and each part of its snapshots, as the product's pack contract lays them out, and `scribe recall` returns the part that answers a question, with its place and the versions it was verified against.

## Requirements

- **SCRIBE-CAP-48 — layout:** The compile shall take a skill folder as a pack when its card carries `knowledge-pack: "1"` under `metadata`.
- **SCRIBE-CAP-48 — snapshot files:** The compile shall read as snapshots the Markdown files under `references/` other than `questions.md`.
- **SCRIBE-CAP-48 — surface:** WHILE the flag is on, Scribe's compile shall read each pack's `SKILL.md` and each part of its snapshots as nodes of the graph.
- **SCRIBE-CAP-48 — parts:** The compile shall split a snapshot at its headings so that no node of a pack passes 20,000 characters.
- **SCRIBE-CAP-48 — what a node carries:** Each node of a pack shall cite its file's path, name its heading in its title, and hold its snapshot's versions in its text.
- **SCRIBE-CAP-48 — recall:** WHEN a question matches a node of a pack, `scribe recall --mode planning` shall return the node with its path and its versions.
- **SCRIBE-CAP-48 — kind:** The nodes shall be of the kind the how-to pages have.
- **SCRIBE-CAP-48 — no new mode:** `scribe recall` shall gain no mode.
- **SCRIBE-CAP-48 — named list:** The compile shall read no page of `docs/` beyond the list scribe Story 14.1 names.
- **SCRIBE-CAP-48 — flag off:** WHILE the flag is off, the compile shall read no pack.
- **SCRIBE-CAP-48 — draft:** The compile shall read no pack whose card's `metadata` reads `draft: "true"`.
- **SCRIBE-CAP-48 — contract:** Scribe's contract page shall list the flag's key.
- **SCRIBE-CAP-48 — staleness:** WHEN a commit changes a pack file after a compile, `scribe recall` shall mark that file's nodes stale.

## Invariants & Boundaries

- Must not change: `scribe recall`'s modes, exit codes or output shape; the 20,000-character cut.
- No new retrieval library. A node's citation is its file's path alone, so scribe's check that a citation resolves, and the staleness it has for a how-to, hold for a pack.
- The compile reads the pack's files and imports nothing of the product.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| a pack is recalled | a fixture pack, the flag on, a question its snapshot answers | a node of the pack, with its path and versions | `src/shared/packages/pyforge-scribe/tests/unit/test_compile_knowledge_packs.py` (new) |
| not a pack | a fixture skill folder whose card has no `knowledge-pack` key | no node of it | the same file |
| flag off | the same fixture, the flag off | no node of the pack | the same file |
| long snapshot | a fixture snapshot of 60,000 characters | several nodes, none over the cut | the same file |
| red first | the test with the surface removed | fail | shown in the Story's proof before the build |
| draft | a fixture pack whose card reads `draft: "true"`, the flag on | no node of it | the same file |
| contract | scribe's contract tests, with the key's row and without it | pass; fail | `test_public_contract.py` |
| stale | a fixture pack file changed by a commit after the compile | its nodes are marked stale | the same file |

Verify: a scribe test compiles a fixture pack and recalls a node of it with its path and versions, and fails with the surface removed; a fixture pack whose card reads `draft: "true"` yields no node; no node of a pack passes the 20,000-character cut

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-packs-answer-recall-and-are-published/epic-the-packs-answer-recall-and-are-published.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-48
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5

## Notes

- Assumption: the flag's key is the lead's proposal. It is registered in the four places `docs/reference/story-spec-flag-block.md` names.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
