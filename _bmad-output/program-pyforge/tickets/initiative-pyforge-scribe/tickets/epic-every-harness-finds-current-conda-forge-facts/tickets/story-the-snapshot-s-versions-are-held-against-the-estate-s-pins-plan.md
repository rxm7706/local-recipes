---
title: "48.2: the snapshot's versions are held against the estate's pins"
type: chore
ticket: 2
created: '2026-12-23'
status: built
story: 48-2-the-snapshot-s-versions-are-held-against-the-estate-s-pins
spec: spec-pyforge-scribe
difficulty: easy
covers: [SCRIBE-CAP-45, SCRIBE-REQ-28]
surface: [".agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py"]
---

# 48.2 plan

## Intent

Turn a test red when a pin of the estate moves past the versions the snapshot was read against, so the next drift is found by a check and not by hand.

## Tasks

1. Write the test first and show it red against a snapshot whose record is one version behind.
2. Read the lock and the manifest with `tomllib` and PyYAML, never with a regular expression.
3. Show it green on the tree as landed, in the `cfe` and the `pyforge-guild` environments.

## Verification

- `pytest .agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py` in `cfe` and in `pyforge-guild`
- the conda-forge-expert skill's `tests/meta` folder in both

## Result

Built 2026-12-23. The test is `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| red, no snapshot | `:112` | the test in a scratch copy of the tree with no snapshot | exit 1: 6 failed, 5 passed |
| red, record behind | `:92`, `:112` | the same copy with a record one version behind on all four pins | exit 1: 1 failed, 10 passed; the message names each pin and both versions and the next step |
| green | `:112` | the test on the tree, in `cfe` and in `pyforge-guild` | exit 0 in both: 11 passed |
| each pin, on a copy | `:118`, `:125` | in the same runs | pass |
| no readable record | `:142` | in the same runs | pass |
| the folder | `tests/meta` of the skill | `pytest -n 8 --dist loadgroup` in `cfe` and in `pyforge-guild` | one failure in each, `test_spec_surface_check_green`, which waits for the lead's stamp |

The skill's `CHANGELOG.md` entry is the lead's to fold in. This build did not mark `done`.
