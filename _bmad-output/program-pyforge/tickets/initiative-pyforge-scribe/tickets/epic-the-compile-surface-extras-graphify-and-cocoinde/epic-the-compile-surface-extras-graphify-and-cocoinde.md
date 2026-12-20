---
type: epic
title: "The compile_surface extras — graphify and cocoindex behind the ports"
parent: initiative-pyforge-scribe
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The compile_surface extras — graphify and cocoindex behind the ports

## Description

Binds the two "bind now" estate pins (`spec-pyforge-unifying-strategy/stack.md` § *Estate
leverage*; Dream Grounding 2026-08-30: Scribe's three SCRIBE-CAP-18 ports are `graph_store` /
`compile_surface` / `recall_ranker`, and "behind GraphStore" means ingest writes GraphNodes
*through* the persist port) as optional `compile_surface` ingest extras on Story 4.1's
shipped plugin contract. Extras are **off by default** (air-gap). Two consumers are already
waiting: the foundry-cutover move-list (`docs/dreams/pyforge-unifying-strategy.md` § One working tree / phases 0–6) and
marshal Epic 28's token-economy Layers 3–4 (marshal Stories 28.8/28.9 consume by scribe
grammar only). **Never, epic-wide:** a second graph/vector store or store-of-record; a
`cocoindex.serve` MCP product; `@coco.fn` as the lineage religion (OpenLineage rides canopy:CAP-8);
a foundry-root `graphify-out/` product dir; `mem0.add` / `mem0 init --agent` in place of
`scribe capture` — the `recall_ranker` mem0 extra is deliberately **not** in this epic.

## Outcome

Binds the two "bind now" estate pins (`spec-pyforge-unifying-strategy/stack.md` § *Estate leverage*; Dream Grounding 2026-08-30: Scribe's three SCRIBE-CAP-18 ports are `graph_store` / `compile_surface` / `recall_ranker`, and "behind GraphStore" means ingest writes GraphNodes *through* the persist port) as optional `compile_surface` ingest extras on Story 4.1's shipped plugin contract.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 6` (ledger key `epic-6`: done).
