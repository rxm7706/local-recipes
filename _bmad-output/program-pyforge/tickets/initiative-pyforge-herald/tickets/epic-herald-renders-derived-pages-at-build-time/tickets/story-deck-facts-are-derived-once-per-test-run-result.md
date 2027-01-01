---
title: "deck facts are derived once per test run"
ticket: 3
status: done
interactive: false
review: independent
baseline_revision: "41606228baa8dffefc8773033be488d781fd9ebc"
---

# deck facts are derived once per test run

The first test or site build that needs a live deck's ledger derives it with the docs site's own loader, under a file lock, into the run's cache. Every other xdist worker, build and test reads that file. The cache goes when the run ends.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| HERALD-CAP-69 once | `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py:250`, `:270`, `:600`; `src/shared/packages/pyforge-herald/tests/conftest.py:186`; `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py:335` | `src/shared/packages/pyforge-herald/tests/meta/test_deck_facts_once_per_run.py::test_a_run_derives_each_deck_once`; `::test_a_build_of_another_tree_takes_the_runs_facts_too`; `::test_every_site_build_takes_the_runs_facts`; `::test_no_test_derives_the_live_tree_itself` | pass: two concurrent workers, each with two builds and a read of every deck, start one `deck_facts.py` process per deck |
| HERALD-CAP-69 once, whole live half | the same | the unit and meta part of herald's live half, with a `sitecustomize` module that logs every `deck_facts.py` process | before: 181 derivations of the live tree (16 per deck, 21 for herald), 151 s. After: 11, one per deck, 88 s (one run each, on a shared machine) |
| HERALD-CAP-69 live | `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py:234` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_a_pages_build_derives_facts_from_live_sources`; `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py::test_ac2_facts_json_is_one_object_per_facts_yaml`; `src/shared/packages/pyforge-herald/tests/meta/test_deck_facts_once_per_run.py::test_the_next_run_derives_from_the_live_sources_again`; `::test_a_failed_derivation_is_named_and_not_kept` | pass: every row of herald's live ledger equals the value the test reads from that row's own source, and the ledger names the commit checked out; the site publishes the run's ledgers; the next run reads changed sources; a failed derivation is reported and not kept |
| HERALD-CAP-69 flag | `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py:275` | `src/shared/packages/pyforge-herald/tests/meta/test_deck_facts_once_per_run.py::test_with_the_gate_off_nothing_is_derived`; `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py::test_each_flag_state_behaves_as_declared` | pass: with the gate off, builds and tests read the hand-kept `facts.yaml` files and no derivation starts |
| Must not change: the Pages deploy | unchanged | `git diff --stat 41606228b` | no file under `docs-site/`, `scripts/` or `.github/` is in the diff |

## Red and green

- Red, harness at the baseline: 5 failed, 2 passed, exit 1. The two that pass there hold behaviour the change must keep.
- Green: 7 passed, exit 0.
- Each of the two fails under its own mutation, exit 1: the gate ignored by `seed_deck_facts`; a failed derivation kept.
- The file lock removed: `test_a_run_derives_each_deck_once` fails, exit 1.

Send-back 1 (finding F1), `test_a_pages_build_derives_facts_from_live_sources` with the run's live ledger replaced by a scratch pytest plugin:

| Live ledger | Before the fix | After the fix |
| --- | --- | --- |
| hand-kept rows, restamped with HEAD | exit 0 | exit 1, on the rows |
| hand-kept file, as it is | exit 0 (the review's run) | exit 1, on the rows |
| derived rows under the hand-kept stamp | not run | exit 1, on the stamp |
| the run's own derivation | exit 0 | exit 0 |

Each of the ledger's 36 rows, changed alone and dropped alone under a correct stamp, fails the test. So does one row added.

## Rulings

- Ruling: "once" is once per live deck per pytest run. A fixture tree's decks are derived from that tree. A fixture is another source, so one shared ledger would be wrong. If this reading is wrong, the fixture trees need a cache of their own.
- Ruling: a live test no longer derives a second time to compare. `test_a_pages_build_derives_facts_from_live_sources` reads each row's source itself and compares every row of herald's one ledger, then checks the commit the ledger names. The other two live tests check that commit and that the site and the loader use the run's ledger. Loader against script is still compared on a fixture tree. If this is wrong, a second live derivation breaks the "once" requirement.
- Ruling: the live test compares the whole set of rows, so a row `scripts/deck_facts.py` gains fails it until the test reads that row's source. If that upkeep is unwanted, compare a named subset; a stale row outside the subset would then pass.
- Ruling: each CI shard and each half of the suite is its own run and derives for itself.

## Checks

- `pyforge-herald-test`: exit 0 (1276 passed, 3 skipped)
- `pyforge-herald-live-test` with the docs-site install required: exit 0 (956 passed; integration 5 passed)
- steward's trigger-map test: exit 0 (72 passed)
- `tests/scripts/test_deck_facts.py`: exit 0 (106 passed)
- `lint-types`: exit 0
- `spec-surface-check`: exit 0, no drift, so no stamp
- `detectors-ci`: exit 0

## Review

The one full independent review judged `608953fe86d296b79b49bda544bedbe59bdffb18` and did not clear it: one blocking finding, F1, and three lows.

- F1, a live-source check passes with the hand-kept ledger: fixed in send-back 1.
- F2, this file claimed more than the live test checked: fixed with F1.

The one re-review judged `ca079ebbd207109dc81103c8ef57958c374b26ad` and cleared it. F1 is closed and nothing blocks. Its isolation was incomplete: the brief allowed no subagent, so the lenses and the gap sweep ran in one context.

Five lows, N1 to N5, are deferred under review budget (bx). No deferred-work id is minted here: `deferred-work-ledger.md` is off this Story's surface, so the lead files them on the done-mark PR. Paths are under `src/shared/packages/pyforge-herald/tests/meta/`.

- N1 (F3): the two source-text guards for "once" can miss a break: `test_deck_facts_once_per_run.py:248`, `:260`.
- N2 (F4): a write with no assertion after it: `test_derived_dossier_and_facts.py:375`.
- N3: the live test reads `herald_verbs` from `TOP_LEVEL_COMMANDS`, while the row names `herald --help`: `test_derived_dossier_and_facts.py:241`.
- N4: the test's copy of the derivation rules has no fallbacks, so some states would fail it while `scripts/deck_facts.py` is right: `test_derived_dossier_and_facts.py:224`, `:231`, `:245`.
- N5: where `pyforge.doctor` imports, the live test does not judge `groundtruth_*` rows: `test_derived_dossier_and_facts.py:363`.

Done mark, 2027-01-01: `tickets.py mark` set this Story `done`, and N1 to N5 are now `DW-herald-77-3-1` through `DW-herald-77-3-5` in the herald `deferred-work-ledger.md`.

- Verdict: PASS
