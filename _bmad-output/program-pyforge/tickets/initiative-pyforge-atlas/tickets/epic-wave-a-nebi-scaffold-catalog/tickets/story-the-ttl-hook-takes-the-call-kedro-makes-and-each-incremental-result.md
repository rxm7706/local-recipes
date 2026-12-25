---
title: "the TTL hook takes the call Kedro makes, and each incremental dataset gets its TTL"
ticket: 4
status: in-progress
interactive: true
review: none
deferred:
  - summary: "No node asks an `IncrementalParquetDataset` whether its rows are stale, so the TTL each incremental dataset holds changes no fetch."
    evidence: >-
      2026-12-24. Measured while building atlas Story 2.4, which made the TTL reach each of the 16 incremental entries
      on every plane. `git grep -n -w -I "stale_mask\|fresh_mask" -- src/shared/packages/pyforge-atlas/src` finds the
      two names in `datasets/incremental_parquet.py` and in no other file, and the two calls of `is_stale(` under
      `src/` are on another class and pass no frame (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`,
      `:928`). So nothing reads the verdict the TTL feeds
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313`). ATLAS-REQ-3 says
      the class shall preserve TTL gating, and ATLAS-CAP-3 that freshness, resumption and re-fetch decisions are made
      in the dataset class and never in a node: the class can give the verdict and no fetch asks for it. Not
      measured: what each pipeline that writes one of the 16 entries fetches on a second run, every row again or a
      part by some other gate. One node keeps a 30-day recheck of its own on the fetch stamp
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/nodes.py:321`). Not fixed in
      the Story: which fetch gates on the dataset's verdict is a decision for each pipeline's port, and the fetches
      sit in source datasets, so it is more than a call added to a node. Severity medium: a requirement and a
      capability rest on a verdict nothing reads, and no live schedule fetches on a cadence yet (`DW-C1-1`).
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/incremental_parquet.py:313
    severity: medium
---

# 2.4 result
