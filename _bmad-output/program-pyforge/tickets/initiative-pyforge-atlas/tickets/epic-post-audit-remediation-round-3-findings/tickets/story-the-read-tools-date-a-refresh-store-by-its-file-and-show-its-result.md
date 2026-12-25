---
title: "the read tools date a refresh store by its file and show its stale marker"
ticket: 7
status: in-progress
interactive: true
review: none
deferred:
  - summary: "The MCP read tools still give no age and no stale marker for fifteen refresh stores of the other family, and still call the read of an Anaconda downloads entry that fetches nothing a live fetch."
    evidence: >-
      2026-12-24. Measured while building atlas Story 10.7, by reading each entry through the read face with no
      network. Fifteen catalog entries whose class derives from `ExternalRefreshDataset`
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:213`) answer `unavailable`, "no
      provenance available for dataset type ..."
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:326`), though each has a store file and a
      marker: the vulnerability and OSV stores, the five OS indexes, the Basilisk package list, trending, and the six
      other discovery and identity stores. That is an honest gap and not a false claim. `pypi_conda_map_store`, of the
      same family, was not tried. And `core_anaconda_downloads_raw`, whose `load()` returns an empty frame and opens
      no connection (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:398`), answers
      `live-fetch` with zero rows, since it holds an HTTP dataset inside
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:315`). Not fixed in the Story: the operator
      asked for the GitHub store, and these do not share its class. Severity low: the gap says it is one, and the
      empty entry holds no row to misread.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:326
    severity: low
---

# 10.7 result
