---
title: "the GitHub store keeps its stale marker on a run that is not due"
ticket: 6
status: in-review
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
## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-73, ATLAS-CAP-65 — a run that is not due keeps the marker and asks nothing | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_github_versions_health.py::test_a_run_inside_the_cadence_keeps_the_marker_of_a_partly_failed_refresh`, written first and run on the code as it stood; it drives a partly failed `fetch_github`, then a `save` inside the cadence | red: `1 failed, 60 passed`, `assert None == StalenessMarker(stale=True, reason='repositories that failed: 1 (HTTP 500) -- they keep last-good', ...)`. With the fix it passes |
| a clean store gains no marker and asks nothing | the same line | `test_github_versions_health.py::test_a_clean_store_inside_its_cadence_stays_unmarked_and_asks_nothing` | passes before and after: it holds what must not change |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-2-5-2` | `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-atlas-2-5-2 --station atlas --per-hunk` | exit 0: `without-fix: fails`, `with-fix: passes`, `origin-main: absent` |
| no other store's gate is changed | the diff: one hunk under `src/` | a probe with stand-ins for the HTTP calls and no network, before and after | the GitHub store: stale after a run inside the cadence, where it was not. The Basilisk package store: not stale, as before (`DW-atlas-35-6-2`) |
| both halves of atlas's suite | the whole change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | @@SUITES@@ |

## Notes

- Two fixes were possible. The one taken keeps the marker and still fetches nothing, which is what the operator's line says. The other makes a stale store due, as Story 50.1 did for the hosts and the registries; it sends every request of the universe again, on the operator's token, after any partly failed run. `DW-atlas-35-6` leaves it to the operator.
- A marker on a young store names something real: a repository that is gone does not count as failed, so it leaves no marker.
- One case keeps a marker longer than before. A store read while it was absent is marked "store absent"; if its file is then put there by hand and is young, the marker stays until the next refresh. No code path of atlas does that. Read, not run.
- With the flag off, the older fetch (`fetch_repo_health`) writes no marker for a partly failed batch, so there is none to keep. Not changed.
- The comment is one line, so no line below it moves and the citations other records of 2026-12-24 make into this file still hold.
- No request left the machine: every test and probe uses a stand-in, and the probes ran under `unshare -rn`.
