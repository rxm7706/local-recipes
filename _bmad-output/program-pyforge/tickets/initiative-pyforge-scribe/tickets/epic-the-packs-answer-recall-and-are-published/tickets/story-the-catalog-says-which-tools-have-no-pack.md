---
id: 3
type: story
title: "the catalog says which tools have no pack"
parent: epic-the-packs-answer-recall-and-are-published
covers: [SCRIBE-CAP-48, SCRIBE-REQ-36]
after: [2]
refined: true
hitl: false
risk: low
flag-exempt: no-new-user-surface   # rows in two tracked files and more lines of a generated page
surface: ["scripts/knowledge_tools*.py", "tests/scripts/test_knowledge_tools*.py", "tests/scripts/scripts-lib-test.txt", "docs/governance/knowledge-tools*", "docs/governance/pyforge-knowledge-packs.toml", ".agents/skills/*-knowledge/pack.toml", "docs/reference/knowledge/**", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the catalog says which tools have no pack

## Description

Estate code writes the product's list file of tools from the library catalog, with its sections as groups, and the estate keeps its wanted rows in the config. Each pack's `pack.toml` names the packages and tools it covers. The generated catalog then lists each library and tool of the estate with its pack, or none.

## Requirements

- **SCRIBE-REQ-36 — list file:** Estate code shall write the tools list file from the names `catalog_entries` returns, one name to a line.
- **SCRIBE-REQ-36 — groups:** The list file shall group the names by the library catalog's sections.
- **SCRIBE-REQ-36 — setting:** The config's `tools-list` setting shall name the list file.
- **SCRIBE-REQ-36 — covers:** Each pack's `pack.toml` shall name the packages it covers and its other tools under `tools`.
- **SCRIBE-REQ-36 — five packs:** The Story shall set the covered packages and tools for each of the five packs.
- **SCRIBE-REQ-36 — libraries:** The generated catalog shall list each name of the list file with the pack that covers it, or none.
- **SCRIBE-REQ-36 — wanted tools:** The config's `[[wanted]]` rows shall hold each tool the operator wants covered, with the reason.
- **SCRIBE-REQ-36 — the operator's rows:** Estate code shall write no wanted row.

## Invariants & Boundaries

- The library catalog is `docs/reference/library-llms-full.md` and its parser is `catalog_entries` of `scripts/llms_full_check.py`; this Story reads both and changes neither.
- A tool no environment holds, as the EGM plugin or a skill, goes under `tools`.
- The order of the wanted rows is the operator's.
- The product matches names and writes the catalog. A package that a pack names and the list lacks is listed, and is no finding.
- Each covered package is named with its ecosystem (pyforge-knowledge-packs:AD-5).

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| every name listed | the list file as written | each name the parser returns appears once, under its section | a test of the list writer |
| catalog | the catalog as generated | each name appears under its group, with a pack or none | a search in the Story's proof |
| not used | a scratch copy whose pack names a package the list lacks | the catalog says not used here; `pages --check` exits 0 once written | the installed command on the copy |
| wanted rows | the config before and after a `pages` run | the wanted rows are unchanged | a diff in the Story's proof |

Verify: the list file holds every name the library catalog's parser returns, under its section; the generated catalog lists each with a pack or none, and each wanted row with its reason; a package that a pack names and the list lacks is listed as not used here and fails nothing; no command writes a wanted row

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-packs-answer-recall-and-are-published/epic-the-packs-answer-recall-and-are-published.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-REQ-36
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5

## Notes

- The PRD does not say how the list file is kept in step with the library catalog after this Story.
- Unknown: is release Show of pyforge-knowledge-packs published and locked in the estate's environment (scribe Story 64.3 publishes it)? The catalog is written by the product. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
