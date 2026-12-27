---
id: 2
type: story
title: "atlas counts each of its runs in a file of its own"
parent: epic-atlas-reports-its-runs-to-the-pipeline-workbench
covers: [ATLAS-REQ-82]
after: [1]
refined: false
hitl: false
risk: low
surface: ["src/shared/packages/pyforge-atlas/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/**/*-result.md", "_bmad-output/projects/pyforge-atlas/implementation-artifacts/**", "pixi.toml", "pixi.lock", "environment.yaml", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md"]
flag-exempt: no-new-user-surface   # one line a run in a file of atlas's own data; no command, page or option is added
---

# atlas counts each of its runs in a file of its own

## Description

A small hook of atlas's own adds one line to a file at the start of each Kedro run: the time, the pipeline, and how the run was started. The week's figure of the workbench, the share of atlas's runs that it has on record, is read against this file, so the file must not depend on the workbench.

## Requirements

Verify: a test runs a small atlas pipeline from the command line, through `KedroSession.run` and through the MCP runner, and finds one more line for each with the time, the pipeline and how the run was started, and the test fails with the hook taken out; a run that fails in its first node has its line too; two runs that start together leave two whole lines; a run whose count file cannot be written goes on, ends with the same exit code and says in the log that it was not counted; a search of the hook's module and its imports finds nothing of `pyforge-pipeline-workbench-client`, and the hook passes its tests in an environment without that package; the file stands under atlas's data root, which git ignores, and holds no parameter value, user name or path; both halves of atlas's suite pass in `-e pyforge-atlas`

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-reports-its-runs-to-the-pipeline-workbench/epic-atlas-reports-its-runs-to-the-pipeline-workbench.md
- dream — docs/dreams/pyforge-atlas.md, the entry of 2026-12-26, "Atlas reports its runs to PyForge Pipeline Workbench, and counts them itself"
- dream — docs/dreams/pyforge-pipeline-workbench.md, rulings 105 and 106
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16, and OKR-11

## Notes

- What a line holds is ruling 105 of `docs/dreams/pyforge-pipeline-workbench.md`: the time, the pipeline and how the run was started.
- A count by the product's own hook would read 100% whatever that hook missed, which is why this one shares nothing with it.
- Under a Dagster translation Kedro's pipeline hooks do not fire for the jobs atlas defines (`DW-atlas-6-3`), so such a run gets no line. The Story says so in the hook's own docstring, and the week's record of the product names it beside the count.
- It waits for 60.1 only so that the two do not change `settings.py` at the same time.
