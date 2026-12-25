---
title: "the GitHub store keeps its stale marker on a run that is not due"
ticket: 6
status: in-progress
interactive: true
review: none
deferred:
  - summary: "The GitHub store is not asked again after a partly failed refresh until its cadence passes, while the stores of the hosts and of the registries are asked on the next run."
    evidence: >-
      2026-12-24. The half of `DW-atlas-2-5-2` that atlas Story 35.6 left on purpose. The Story keeps the store's
      stale marker on a run that is not due
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120`); the run still fetches
      nothing, so the rows a refresh could not read wait up to 604800 seconds, now marked. Story 50.1 made a stale
      store due whatever its age for the hosts and the registries
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/vcs_sources.py:810`, `:928`). The same condition
      here would send every request of the universe again, on the operator's token, after any partly failed run, since
      a refresh asks for all its repositories and not only for the failed ones. Asking only the marked rows would need
      the store to say which they are; their `last_error` does. Not done in the Story: the operator asked for the
      marker and no other gate. Severity low: the fetch runs only with the credentialed switch set, and the rows now
      say they were not read.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120
    severity: low
  - summary: "The Basilisk package store loses its stale marker on a run that is not due, so a partial catalog written when no last-good copy existed reads as complete from the next run on."
    evidence: >-
      2026-12-24. Found while building atlas Story 35.6, by the same probe, with no network. A walk that stops part
      way with no last-good store on disk writes the partial catalog and marks it stale
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:931`). The next run inside the
      cadence clears the marker in the inherited save
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:349`) and fetches nothing:
      after the partial write `is_stale()` is `True`, after one more `save` it is `False`. That line serves every
      `ExternalRefreshDataset`; for a store whose failed refresh writes nothing it does no harm, since such a store
      stays due. Not fixed in the Story: the operator said no other gate. Severity low: it needs a walk cut short on a
      run with no last-good copy, which is every run of the weekly workflow today (`DW-atlas-2-5`), but there no later
      run sees that store.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:349
    severity: low
---

# 35.6 result
