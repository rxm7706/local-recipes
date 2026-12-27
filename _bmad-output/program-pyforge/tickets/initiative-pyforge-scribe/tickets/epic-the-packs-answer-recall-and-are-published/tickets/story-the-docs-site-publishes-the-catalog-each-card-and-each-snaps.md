---
id: 2
type: story
title: "the docs site publishes the catalog, each card and each snapshot"
parent: epic-the-packs-answer-recall-and-are-published
covers: [SCRIBE-CAP-48, SCRIBE-REQ-32]
after: ["51.1", "51.2", "64.3"]
refined: true
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # pages that an installed command writes for the repository itself
surface: ["docs/governance/pyforge-knowledge-packs.toml", "scripts/docs_knowledge_pages.py", "docs/reference/knowledge/**", "docs/map.yaml", "docs/MAP.md", "docs/reference/bmad-v7-agent-card.md", "docs/reference/cfe-upstream-agent-card.md", "docs/reference/README.md", "docs/how-to/configure-your-coding-agent.md", "scripts/v6_planning_path_baseline.toml", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the docs site publishes the catalog, each card and each snapshot

## Description

The installed product's page generator writes the catalog and a page for each card and each snapshot into the estate's docs folder, the docs map lists the pages, and the docs site and its `/llms.txt` carry them. `scripts/docs_knowledge_pages.py` only runs the product's `pages`, because `docs-currency-check` runs only a `scripts/docs_*.py` generator, as `scripts/docs_bmad_estate.py` does for a scribe command; it holds no generator logic.

## Requirements

- **SCRIBE-CAP-48 — folder:** The config's `pages-folder` setting shall name `docs/reference/knowledge/`.
- **SCRIBE-CAP-48 — caller:** `scripts/docs_knowledge_pages.py` shall run the installed product's `pages` with the estate's config, and its `--check`.
- **SCRIBE-CAP-48 — generator:** The Story shall write the catalog, card and snapshot pages with `pyforge-knowledge-packs pages`.
- **SCRIBE-CAP-48 — map:** `docs/map.yaml` shall list each generated page.
- **SCRIBE-CAP-48 — old cards:** The two card pages under `docs/reference/` shall be pointer pages to their generated pages.
- **SCRIBE-CAP-48 — README:** `docs/reference/README.md` shall list the catalog and the `knowledge/` folder.
- **SCRIBE-CAP-48 — site:** The docs site shall carry the pages and name them in `/llms.txt` and `/llms-full.txt`.
- **SCRIBE-CAP-48 — how-to:** The harness how-to shall say where each harness finds the packs.
- **SCRIBE-CAP-48 — v6 paths:** The v6 path baseline shall hold an entry for each generated page that repeats a v6 path.

## Invariants & Boundaries

- Must not change: the site's theme or its other pages; a card or a snapshot, which the generator only reads.
- The operator ruled the publishing on 2026-12-25: 'Full snapshots too'.
- The pages' form, the catalog's columns, the drift check and the skip of a draft are the product's.
- Other Stories of this effort add their own sections to `docs/how-to/configure-your-coding-agent.md`; each merges main before its gate.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the pages as generated | `pages --check` exits 0 | the installed command, read from its exit code |
| drift | a scratch copy with a snapshot record edited after its page was generated | `pages --check` exits 1 and names the page | the installed command on the copy |
| docs checks | the tree as landed | `docs-map-hygiene-check`, `docs-currency-check` and `pages-check` report nothing | the three, each read from its exit code |
| v6 paths | the tree as landed | `v6-planning-path-check` reports nothing new | the detector, read from its exit code |
| pointers and README | the tree as landed | each old card page points at its generated page; the README lists the catalog | a search in the Story's proof |
| site | the built site | `/llms.txt` and `/llms-full.txt` name the pages | `pages-check`, read from its exit code |
| how-to | the harness how-to as landed | it says where each harness finds the packs | a search in the Story's proof |

Verify: `pyforge-knowledge-packs pages --check --config docs/governance/pyforge-knowledge-packs.toml` exits 0 on the tree and 1 after a pack changes; `docs/map.yaml` lists each page; `docs-map-hygiene-check`, `docs-currency-check`, `pages-check` and `v6-planning-path-check` report nothing

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-packs-answer-recall-and-are-published/epic-the-packs-answer-recall-and-are-published.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-48
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, section "Commands"

## Notes

- `docs-currency-check` runs a `kind: generated` row's generator only when it is a `scripts/docs_*.py` path, so the caller takes that form.
- Unknown: is release Show of pyforge-knowledge-packs published and locked in the estate's environment (scribe Story 64.3 publishes it)? The pages are written by the product. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
