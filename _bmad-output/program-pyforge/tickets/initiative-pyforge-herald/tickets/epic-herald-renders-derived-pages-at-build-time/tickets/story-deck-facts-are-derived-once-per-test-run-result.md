---
title: "deck facts are derived once per test run"
ticket: 3
status: built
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
| HERALD-CAP-69 live | `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py:234` | `src/shared/packages/pyforge-herald/tests/meta/test_derived_dossier_and_facts.py::test_a_pages_build_derives_facts_from_live_sources`; `src/shared/packages/pyforge-herald/tests/meta/test_agent_surface_and_changes.py::test_ac2_facts_json_is_one_object_per_facts_yaml`; `src/shared/packages/pyforge-herald/tests/meta/test_deck_facts_once_per_run.py::test_the_next_run_derives_from_the_live_sources_again`; `::test_a_failed_derivation_is_named_and_not_kept` | pass: the live ledger matches the capability id map and names the commit checked out; the next run reads changed sources; a failed derivation is reported and not kept |
| HERALD-CAP-69 flag | `src/shared/packages/pyforge-herald/tests/meta/pages_astro.py:275` | `src/shared/packages/pyforge-herald/tests/meta/test_deck_facts_once_per_run.py::test_with_the_gate_off_nothing_is_derived`; `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py::test_each_flag_state_behaves_as_declared` | pass: with the gate off, builds and tests read the hand-kept `facts.yaml` files and no derivation starts |
| Must not change: the Pages deploy | unchanged | `git diff --stat 41606228b` | no file under `docs-site/`, `scripts/` or `.github/` is in the diff |

## Red and green

- Red, harness at the baseline: 5 failed, 2 passed, exit 1. The two that pass there hold behaviour the change must keep.
- Green: 7 passed, exit 0.
- Each of the two fails under its own mutation, exit 1: the gate ignored by `seed_deck_facts`; a failed derivation kept.
- The file lock removed: `test_a_run_derives_each_deck_once` fails, exit 1.

## Rulings

- Ruling: "once" is once per live deck per pytest run. A fixture tree's decks are derived from that tree. A fixture is another source, so one shared ledger would be wrong. If this reading is wrong, the fixture trees need a cache of their own.
- Ruling: a live test no longer derives a second time to compare. It checks the one ledger against the capability id map and the checked-out commit. Loader against script is still compared on a fixture tree. If this is wrong, a second live derivation breaks the "once" requirement.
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

Independent review happens in another session. Status stays `built`.
