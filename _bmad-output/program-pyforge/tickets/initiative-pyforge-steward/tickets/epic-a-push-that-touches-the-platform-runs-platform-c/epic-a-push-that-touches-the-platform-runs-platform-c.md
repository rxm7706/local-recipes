---
type: epic
title: "A push that touches the platform runs Platform CI's checks first (spec-pyforge-steward CAP-153 and CAP-159, amended)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-153, STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# A push that touches the platform runs Platform CI's checks first (spec-pyforge-steward STEWRD-CAP-153 and STEWRD-CAP-159, amended)

## Description

Minted 2026-11-29 from the station Dream's entry of the same date, "a push that touches the platform runs Platform CI's checks first", on the operator's rulings of 2026-11-29 ("how to fix this so it doesnt happen again - it looks like a brokem window and gap"; "Own PR, after #2458"). Herald's follow-up pull request passed a full `pr-preflight`, all 50 lanes, then Platform CI's `checks` job went red on one comment line in `src/platform/tests/` longer than the platform's 88 columns: no preflight lane runs Platform CI, though `docs/governance/ci-surfaces.yaml` names `platform-ci-local --test` as that job's local twin, and `lint-types` leaves `src/platform` out.

**HARD boundaries:**
- Platform CI's workflow and its jobs are unchanged; the platform keeps its own twin, `scripts/platform-ci-local.sh`.
- `src/platform` still imports no `pyforge.*`: the ruff legs read its files and never import them.
- The not-covered list (container, atlas's Chromium/DuckDB/WASM, herald's browser check, scribe's Postgres) does not grow.
- No `pixi add` and no `pixi update`; a task added to `pixi.toml` moves no dependency and no lock.
- No flag: both stories are fixes (`spec-feature-flag-governance` Q1).

## Outcome

Minted 2026-11-29 from the station Dream's entry of the same date, "a push that touches the platform runs Platform CI's checks first", on the operator's rulings of 2026-11-29 ("how to fix this so it doesnt happen again - it looks like a brokem window and gap"; "Own PR, after #2458").

## Requirements

- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike
- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-153, STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 153` (ledger key `epic-153`: done).
