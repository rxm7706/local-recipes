---
title: "the GitHub store keeps its stale marker on a run that is not due"
ticket: 6
status: done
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
      a refresh asks for all its repositories and not only for the failed ones. Asking only the rows that were not
      read would need the store to say which they are, and it does not: a repository a stop left unsent is skipped and
      keeps its old row with no error
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:919`, `:959`), so a rule on
      `last_error` would miss all of them. Not done in the Story: the operator asked for the marker and no other gate.
      Severity low: the fetch runs only with the credentialed switch set, and the store now says that some rows were
      not read.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120
    severity: low
  - summary: "The Basilisk package store loses its stale marker on a run that is not due, so a partial catalog written when no last-good copy existed reads as complete from the next run on."
    evidence: >-
      2026-12-24. Found while building atlas Story 35.6, by the same probe, with no network. A walk that stops part
      way with no last-good store on disk writes the partial catalog and marks it stale
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/basilisk.py:933`). The next run inside the
      cadence clears the marker in the inherited save
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:347`, `:349`) and fetches nothing:
      after the partial write `is_stale()` is `True`, after one more `save` it is `False`. That line serves every
      `ExternalRefreshDataset`; for a store whose failed refresh writes nothing it does no harm, since such a store
      stays due. Not fixed in the Story: the operator said no other gate. Severity low: it needs a walk cut short on a
      run with no last-good copy, which is every run of the weekly workflow today (`DW-atlas-2-5`), but there no later
      run sees that store.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:349
    severity: low
  - summary: 'A single failed read of a GitHub, host or registry store marks it "store unreadable", a later good read does not clear that, and since atlas Story 35.6 the GitHub store keeps the marker until its next refresh.'
    evidence: >-
      2026-12-24. Found by the independent review of atlas Story 35.6 and run again by the author, with no network: a
      clean store, one failed read (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:950`),
      then good reads. The marker stays. Before the Story the next run that was not due cleared it; now it stays until
      a refresh writes the store (`:987`), up to 604800 seconds. The hosts' and the registries' stores are asked again
      on the next run, so theirs goes with that. Not fixed in the Story: the operator asked for the marker to be kept
      and for no other gate. Clearing a "store unreadable" marker on a good read would settle it. Severity low: it
      needs a read that fails once, and it errs towards calling good data stale.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/refresh.py:950
    severity: low
  - summary: 'Two kinds of partly failed GitHub refresh leave no stale marker, so there is none to keep: an error GitHub gives one upstream repository, and a flag-off refresh in which only some repositories fail.'
    evidence: >-
      2026-12-24. Found by the independent review of atlas Story 35.6 and run again by the author, with no network.
      One: a `FORBIDDEN` for one repository in a batch that was answered writes that row with no version and leaves no
      marker. Only a whole failed batch counts as failed for the upstream versions
      (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:938`), so the last-good
      version is not carried over either, though the method's docstring says it is; the feedstock rows do count such
      an error (`:991`). Two: with the flag off a partly failed refresh is marked only when it was stopped (`:736`,
      `:737`), and its write clears a marker an earlier refresh left. Older than the Story. Severity low: the fetch
      needs a credential, and a lost version comes back with the next good refresh.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:938
    severity: low
  - summary: 'The MCP read face reports the GitHub store as a live fetch of this moment and never shows its stale marker.'
    evidence: >-
      2026-12-24. Found by the independent review of atlas Story 35.6 and run again by the author, with no network: on
      a store marked stale `resolve_for_catalog_dataset` returns `live-fetch` and no reason. The store is not among
      the classes whose marker is read (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:272`), and
      it holds an inner API dataset, so it falls to the branch that stamps a live fetch (`:310`, `:315`), though its
      `load()` only reads the file. The catalog index does show the marker. Older than the Story. The host and
      registry stores were not tried. Severity medium: a reader of the MCP face is told week-old or partly read rows
      are current.
    location: src/shared/packages/pyforge-atlas/src/pyforge/atlas/provenance.py:310
    severity: medium
---

# 35.6 result
## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-73, ATLAS-CAP-65 — a run that is not due keeps the marker and asks nothing | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/request_datasets.py:1120` | `src/shared/packages/pyforge-atlas/tests/unit/datasets/test_github_versions_health.py::test_a_run_inside_the_cadence_keeps_the_marker_of_a_partly_failed_refresh`, written first and run on the code as it stood; it drives a partly failed `fetch_github`, then a `save` inside the cadence | red: `1 failed, 60 passed`, `assert None == StalenessMarker(stale=True, reason='repositories that failed: 1 (HTTP 500) -- they keep last-good', ...)`. With the fix it passes |
| a clean store gains no marker and asks nothing | the same line | `test_github_versions_health.py::test_a_clean_store_inside_its_cadence_stays_unmarked_and_asks_nothing` | passes before and after: it holds what must not change |
| the row is proved at its fix commit | the ledger's `fixed` line of `DW-atlas-2-5-2` | `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-row DW-atlas-2-5-2 --station atlas --per-hunk` | exit 0: `without-fix: fails`, `with-fix: passes`, `origin-main: absent` |
| no other store's gate is changed | the diff: one hunk in the package's source | a probe with stand-ins for the HTTP calls and no network, before and after | the GitHub store: stale after a run inside the cadence, where it was not. The Basilisk package store: not stale, as before (`DW-atlas-35-6-2`) |
| both halves of atlas's suite | the whole change | `pyforge-atlas-test` and `pyforge-atlas-live-test` in `-e pyforge-atlas` | exit 0 each: `3076 passed, 19 skipped`, `59 passed, 5 skipped`; `389 passed`, `166 passed`, `103 passed` |

## Notes

- Two fixes were possible. The one taken keeps the marker and still fetches nothing, which is what the operator's line says. The other makes a stale store due, as Story 50.1 did for the hosts and the registries; it sends every request of the universe again, on the operator's token, after any partly failed run. `DW-atlas-35-6` leaves it to the operator.
- A marker on a young store names something real: a repository that is gone does not count as failed, so it leaves no marker.
- Two cases keep a marker that the old clearing would rightly have removed. One failed read marks a good store "store unreadable", and the marker now stays until the next refresh (`DW-atlas-35-6-3`). A store read while it was absent is marked "store absent"; if a young file is then put there by hand, that marker stays too. Both err towards calling good data stale.
- With the flag off, the older fetch (`fetch_repo_health`) marks a partly failed refresh only when it was stopped, and its write clears a marker an earlier refresh left. So the marker goes with the next refresh that writes the store, which need not have read everything (`DW-atlas-35-6-4`). Not changed.
- The comment is one line, so no line below it moves and the citations other records of 2026-12-24 make into this file still hold.
- No request left the machine: every test and probe uses a stand-in, and the probes ran under `unshare -rn`.

## Review

An independent review by a context that built nothing read the change at `c2eb8592`, ran the tests against a copy of the old source, and tried three changes of its own to the gate; each failed a test. Verdict: pass with corrections, all of records. It found the fix does what the operator's line says and nothing else, and keeping the marker without asking again the right reading of it.

- Should fix, answered: `DW-atlas-35-6` said the unread rows can be told by their `last_error`. A repository left unsent by a stop has no error. The row says so now; a rule built on the old sentence would have missed them all.
- Should fix, answered: one more state in which the old clearing was right is named in the notes and has a row, `DW-atlas-35-6-3`.
- Should fix, answered: "until a refresh reads everything" was not true. The Dream entry and the notes say what clears the marker, and `DW-atlas-2-5-2` has a dated line.
- Notes, recorded: two older faults the review found beside the change, `DW-atlas-35-6-4` and `DW-atlas-35-6-5`.
- Notes, answered: a wrong line number and a wrong count of hunks.
