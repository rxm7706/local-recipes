---
title: "the TTL contract says where the gate before a fetch stands"
ticket: 6
status: in-progress
interactive: true
review: none
deferred:
  - summary: "An incremental dataset stamps each row with the time it was saved and not the time its source was fetched, so its staleness verdict tells a reader nothing about the age of the data, and thirteen TTL values in `params:ttls` inform nobody."
    evidence: >-
      2026-12-25. What is left of `DW-atlas-2-4` after the contract was reworded (atlas Story 2.6).
      `IncrementalParquetDataset.save` stamps every row that comes with no fetch time
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:249`, `:250`), and none of
      the thirteen nodes that write one hands it a time (measured by Story 2.5), so rows read fresh after any run,
      whatever their source fetched. The contract now says so
      (`_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:327`). Sixteen of the 36 TTL
      values are read as the cadence of a source store; seven more name sources and stores whose value no code reads
      (`DW-atlas-2-5-4`), and thirteen name incremental datasets and are read by the hook alone. Two ways to make them
      mean something, neither chosen: pass each source's fetch time through, so that the verdict is a reader's measure
      of age; or hand the thirteen values to the source stores as cadences. Not done in the Story: the operator chose
      the wording and no code. Severity low: nothing reads the verdict, and the contract no longer says that something
      does.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:250
    severity: low
---

# 2.6 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-CAP-3 — the line names the dataset classes | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md:114`, its copy in this epic's file, and the capabilities companion | the decision on the initiative's memlog, written before the line; `spec-lint-check`, `chain-completeness-check`, `ticket-trace-check` | exit 0 each |
| ATLAS-REQ-3 — the catalog contract says what decides a fetch | `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md:257`, `:264`, `:327` | `src/shared/packages/pyforge-atlas/tests/meta/test_catalog_contract.py`, which holds the contract to the code | `5 passed`; no line says that nodes never read a TTL or that a node calls the mask |
| no code changes for this Story | its commit | `git show --stat` of the commit | no file under `src/` |
| the row | `DW-atlas-2-4`, resolved; what is left has a row of its own | `deferred-work-check` | exit 0 |

## Notes

- The line read "in one reusable dataset class, never in a node" and reads "in its dataset classes, never in a node". The second half held and stays: a refresh node hands a store its cadence, and the store decides.
- ATLAS-REQ-3, the PRD's FR-3 and the spine's AD-5 are not changed. They say that the incremental TTL semantics live in the one class, which holds; none says that the class gates a fetch. FR-3's consequence, that a unit test proves stale rows re-fetch, proves the mask and not a fetch. It is left, since the operator named ATLAS-CAP-3 and three lines.
