---
name: "retiring-a-doctor-source-removes-it-from-every-place-that-na"
description: "Retire a Doctor source everywhere at once: Source and schema value, registry, dispatch, detectors, task, contract, decks"
metadata:
  type: feedback
---

Retiring a Doctor source removes it from every place that names it, in one change; a partial removal reds a test somewhere. The set, from doctor Story 21.17 (PR #2522, 2026-12-06, the `pixi-currency-ledger` source):

- the module and its unit test file;
- the `Source` member in `models.py` and its value in `data/report-schema.json`, together (`test_schema_source_enum_matches_the_source_taxonomy_exactly` holds them equal);
- its `REGISTRY` row in `sources/__init__.py`, its import and `DISPATCH` entry in `sources/__main__.py`, its count in `test_sources_registry.py`'s degrade call sites, and its name in the tests that list every source (taxonomy, dispatch, unmeasured, source independence);
- its `scripts/detectors.py` row and any ordering test that names its neighbour (`tests/scripts/test_detectors_doctor_sources.py`), and its pixi task;
- its rows in the contract companion (`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md`: Sources, Check codes, Inputs), which `test_public_contract.py` reads;
- any other station that runs its task (steward's `estate_reconcile.py` `WARN_CHECKS`), the cutover launch slice, the capability ledger's mode, durations keys of deleted tests;
- the generated pages (`docs-pixi-tasks`, `docs-detectors`, `docs-roadmap`), the compiled doctor skill's line citations, and any deck that shows the retired capability.

**Why:** each of these was found only by a later review round or the full preflight.

**How to apply:** `git grep` the source name, module name, Source member and task name over the whole tree before the first commit, and judge each hit: anything a tool, test or generated page reads goes, and a record that names the source says what is true now.

Enforcement: prose — this record
