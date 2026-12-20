---
type: epic
title: "The live-attach fixture Postgres starts under any basetemp (fix under spec-pyforge-atlas CAP-6)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-6]
sources: []
companions: []
after: []
status: done
risk: low
---

# The live-attach fixture Postgres starts under any basetemp (fix under spec-pyforge-atlas ATLAS-CAP-6)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (live-attach fixture socket path) and the operator's ask
in session, "Do this task here: Fix atlas live-attach test socket path overflow". `fixture_postgres` in
`tests/unit/test_read_only_live_attach.py` starts a throwaway PostgreSQL with its Unix socket under `tmp_path`. Under
pr-preflight's per-lane `--basetemp` that socket path passes the 107-byte AF_UNIX limit, the server exits, and the two
fixture-backed tests error at setup: warden 16.1's fix pass red the `pyforge-atlas-test` lane on it on 2026-10-11. The
test reaches Postgres only over TCP, so the fixture needs no socket. A defect against `spec-pyforge-atlas` ATLAS-CAP-6 (the
read-only ATTACH joins the one DuckDB plane, AD-4), so no CAP is minted; a new epic because no atlas epic owns the test
(steward Story 34.1 shipped it under `spec-pyforge-unifying-strategy` UNIFY-CAP-19, and atlas mints none of that CAP's
stories). **HARD boundaries:** test-only, in `fixture_postgres`; `live_attach.py`, `duckdb_writer.py`, the two tests'
bodies and their assertions do not change; no skip, `xfail` or rerun is added (AD-11: gates are never weakened).

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (live-attach fixture socket path) and the operator's ask in session, "Do this task here: Fix atlas live-attach test socket path overflow".

## Requirements

- ATLAS-CAP-6: one engine for compute, graph, and vector

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-6 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 28` (ledger key `epic-28`: done).
