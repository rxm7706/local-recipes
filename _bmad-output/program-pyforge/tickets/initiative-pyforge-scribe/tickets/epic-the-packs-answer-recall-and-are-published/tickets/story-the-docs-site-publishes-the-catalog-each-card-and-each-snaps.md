---
id: 2
type: story
title: "the docs site publishes the catalog, each card and each snapshot"
parent: epic-the-packs-answer-recall-and-are-published
covers: [SCRIBE-CAP-48, SCRIBE-REQ-32]
after: ['51.1', '51.2']
refined: false
hitl: false
risk: medium
flag-exempt: docs-only   # generated documentation pages and the generator's own check
---

# the docs site publishes the catalog, each card and each snapshot

## Description

A generator writes a catalog from the registry and a page for each card and each snapshot under `docs/reference/`, and the docs site and its `/llms.txt` carry them.

## Requirements

- **SCRIBE-CAP-48 — generator:** `scripts/docs_knowledge_pages.py` shall write a catalog page, a page for each card and a page for each snapshot under `docs/reference/knowledge/`.
- **SCRIBE-CAP-48 — catalog:** The catalog shall give for each pack its snapshots, their capture dates, their refresh modes and their recorded versions.
- **SCRIBE-CAP-48 — generated:** Each page shall say that it is generated and name the file it is made from.
- **SCRIBE-CAP-48 — check:** IF the registry, a card or a snapshot differs from its page, THEN the generator's `--check` shall exit 1 and name the page.
- **SCRIBE-CAP-48 — map:** `docs/map.yaml` shall register each page as generated, with its generator.
- **SCRIBE-CAP-48 — old cards:** The two card pages under `docs/reference/` shall be pointer pages to their generated pages.
- **SCRIBE-CAP-48 — README:** `docs/reference/README.md` shall list the catalog and each page of the folder it omits today.
- **SCRIBE-CAP-48 — site:** The docs site shall carry the pages and name them in `/llms.txt` and `/llms-full.txt`.
- **SCRIBE-CAP-48 — how-to:** The harness how-to shall say where each harness finds the packs.
- **SCRIBE-CAP-48 — from the registry:** The generator shall read the packs and their snapshots from the registry.
- **SCRIBE-CAP-48 — v6 paths:** The v6 path baseline shall hold an entry for each generated page that repeats a v6 path.

## Invariants & Boundaries

- Must not change: the site's theme or its other pages; a card or a snapshot, which the generator only reads.
- The operator ruled the publishing on 2026-12-25: 'Full snapshots too'.
- Other Stories of this effort add their own sections to `docs/how-to/configure-your-coding-agent.md`; each merges main before its gate.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the pages as generated | `--check` exits 0 | the generator, read from its exit code |
| drift | a snapshot edited after its page was generated | `--check` exits 1 and names the page | the generator's test, on a copy |
| docs checks | the tree as landed | `docs-map-hygiene-check`, `docs-currency-check` and `pages-check` report nothing | the three, each read from its exit code |
| v6 paths | the tree as landed | `v6-planning-path-check` reports nothing new | the detector, read from its exit code |

Verify: the generator's `--check` exits 0 on the tree and 1 when the registry and a page differ; `docs/map.yaml` lists each page as generated; `docs-map-hygiene-check`, `docs-currency-check`, `pages-check` and `v6-planning-path-check` report nothing

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-packs-answer-recall-and-are-published/epic-the-packs-answer-recall-and-are-published.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-48
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
