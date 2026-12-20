---
type: epic
title: "The range test server records each response before the client can read it (fix under spec-pyforge-atlas CAP-16)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-16]
sources: []
companions: []
after: []
status: done
risk: low
---

# The range test server records each response before the client can read it (fix under spec-pyforge-atlas ATLAS-CAP-16)

## Description

Minted 2026-10-13 from the station Dream's entry of that date (range-test recorder race) and the operator's ask in
session, "Do this task here: Fix flaky atlas range-read test under xdist". `_RangeServer` in
`tests/integration/publish/test_emit_range.py` appends each response to its request log only after writing the body,
so a client can finish its query, and the test can assert, before the server thread records anything:
`test_count_star_reads_footer_only_over_range` (one Range request) failed that way in a pre-push `pr-preflight` lane on
2026-10-13 with `assert (200 not in [] and 206 in [])`. A defect against `spec-pyforge-atlas` ATLAS-CAP-16 (the read surface
runs with no backend at all; Story 8.2 shipped the Range proof), so no CAP is minted; a new epic because Epic 8 is
done. **HARD boundaries:** test-only, in `_RangeServer`'s handler and one new regression test; `pyforge.atlas.publish`
and every existing assertion stay unchanged; no skip, `xfail`, retry or sleep is added to an existing test (AD-11:
gates are never weakened); the new test's delay seam defaults to 0 for every other test.

## Outcome

Minted 2026-10-13 from the station Dream's entry of that date (range-test recorder race) and the operator's ask in session, "Do this task here: Fix flaky atlas range-read test under xdist".

## Requirements

- ATLAS-CAP-16: the read surface runs with no backend at all

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-16 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 29` (ledger key `epic-29`: done).
