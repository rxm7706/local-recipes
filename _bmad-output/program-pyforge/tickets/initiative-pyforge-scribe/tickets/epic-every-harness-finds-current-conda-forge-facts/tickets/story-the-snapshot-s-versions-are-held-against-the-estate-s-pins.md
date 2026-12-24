---
id: 2
type: story
title: "the snapshot's versions are held against the estate's pins"
parent: epic-every-harness-finds-current-conda-forge-facts
covers: [SCRIBE-CAP-45, SCRIBE-REQ-28]
after: [1]
refined: true
hitl: false
risk: low
---

# the snapshot's versions are held against the estate's pins

## Description

An offline test reads the versions the snapshot records and fails, naming the pin and both versions, when an estate pin has moved past them. Builds after Story 48.1, whose snapshot holds the record.

## Requirements

- **SCRIBE-CAP-45 — rattler-build:** IF the highest `rattler-build` version in `pixi.lock` differs from the recorded one, THEN the test shall fail.
- **SCRIBE-CAP-45 — conda-smithy:** IF the version in `CFE_CONDA_SMITHY_SPEC` differs from the recorded one, THEN the test shall fail.
- **SCRIBE-CAP-45 — pixi:** IF the `requires-pixi` floor is above the recorded version, THEN the test shall fail.
- **SCRIBE-CAP-45 — Python floor:** IF the first `python_min` of the repository's `conda_build_config.yaml` differs from the recorded one, THEN the test shall fail.
- **SCRIBE-CAP-45 — message:** WHEN the test fails, its message shall name the pin and both versions.
- **SCRIBE-CAP-45 — next step:** WHEN the test fails, its message shall tell the reader to correct the snapshot and the card before moving the record.
- **SCRIBE-CAP-45 — offline:** The test shall read tracked files only.

## Invariants & Boundaries

- Must not change: a pin, the lock, a script of the conda-forge-expert skill.
- The test runs in an environment that has no rattler-build.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| present tree | the snapshot as landed | pass | pytest in `cfe` and in `pyforge-guild` |
| record behind | a copy of the snapshot whose record is one version behind, for each pin | fail; the message names the pin and both versions | the test's own cases, on a copy under the test's temporary folder |
| no record | a copy with no `verified-against:` | fail; the message names the missing record | negative case |

Verify: the test passes on the present tree, in the cfe and the pyforge-guild environments, and fails on a copy whose record is one version behind, naming the pin and both versions

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-conda-forge-facts/epic-every-harness-finds-current-conda-forge-facts.md
- dream — docs/dreams/pyforge-scribe.md, 2026-12-23
