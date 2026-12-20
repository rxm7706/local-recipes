---
type: epic
title: "The library catalog can't see a station's own build manifest"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The library catalog can't see a station's own build manifest

## Description

**Goal:** close `docs/dreams/library-catalog-manifest-sync.md` — every `pyforge-*` station has a
second dependency manifest (its own `src/shared/packages/pyforge-<station>/pixi.toml`
`[package.run-dependencies]` table, the one `pixi-build-python` actually builds the station's
conda package from) that root `pixi.toml`, `docs/reference/library-llms-full.md`, and
`scripts/llms_full_check.py` were all blind to, since all three only ever read root `pixi.toml`.
Found 2026-09-12 auditing the catalog's own scope; seeded from `spec-pyforge-unifying-strategy`'s
Realization log ("Manifest-sync gap found").

**Process note (2026-09-12):** both stories below were implemented directly from
`spec-library-catalog-manifest-sync` before this Epic/these Stories existed — no Story was
minted in this file and no `sprint-status-ledger.yaml` row existed until the operator caught
the gap mid-turn. Recorded here, and in `AGENTS.md` § Dream-first workflow item 5 /
`CLAUDE.md`'s Dream-first paragraph, so a `ready` Spec is never again treated as license to skip
decomposition. The work itself was independently verified (live `llms-full-check` runs, a new
`pixi lock --check`, a new unit-test file) before this reconciliation, so it stands as `done`
rather than being reverted and redone.

## Outcome

Goal: close `docs/dreams/library-catalog-manifest-sync.md` — every `pyforge-*` station has a second dependency manifest (its own `src/shared/packages/pyforge-<station>/pixi.toml` `[package.run-dependencies]` table, the one `pixi-build-python` actually builds the station's conda package from) that root `pixi.toml`, `docs/reference/library-llms-full.md`, and `scripts/llms_full_check.py` were all blind to, since all three only ever read root `pixi.toml`.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 36` (ledger key `epic-36`: done).
