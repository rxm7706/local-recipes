---
type: epic
title: "The DAG export builds in CI, and a failed build fails its task (fix under spec-pyforge-atlas CAP-62)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-62]
sources: []
companions: []
after: []
status: done
risk: low
---

# The DAG export builds in CI, and a failed build fails its task (fix under spec-pyforge-atlas ATLAS-CAP-62)

## Description

Minted 2026-10-17 from the station Dream's entry of that date (kedro-viz-publish's stub credentials drifted). The
operator lifted every CI pause on 2026-10-16 (PR #2247), which re-enabled `kedro-viz-publish.yml`, and the dispatch
Story 30.1 names as the operator's step (run `39002722593`, `990d796c7f`) failed in its `publish` job with
`Unable to find credentials 'gitlab_token'`: the workflow's own stub carries two of the eight credential keys
`conf/base/catalog.yml` names, while `tools/bootstrap.py`'s stub, a second copy, carries all eight. kedro-viz 12.5.0
exits 0 when its build fails, so `viz-build` read green and the failure surfaced one step later as `build does not
exist`. Past the build, the job's flag step ran `print_viz_export_flag.py` in `-e pyforge-guild`, which cannot import
`pyforge.atlas` (found by the story's independent review; folded into 32.1 by orchestrator ruling, 2026-10-17). A
defect against `spec-pyforge-atlas` ATLAS-CAP-62 (the DAG export reaches Pages as a workflow artifact), so no CAP is minted;
a new epic because Epic 30, which shipped the producer, is done. **HARD boundaries:**
- One source for the stub: the workflow writes it through `tools/bootstrap.py`, never from a key list of its own, and
  the writer never overwrites a file that holds anything. No credential, token or secret enters the workflow (AD-11).
- The `vizro` job, the upload step, the artifact's name and retention, the flag gate (beyond its step's environment,
  `-e pyforge-guild` → `-e pyforge-atlas`), `on.push.paths` and the CI-pause `if:` fragments do not change;
  `ci_surface_gates.py --check` stays at exit 0.
- No test is weakened (AD-11). Story 30.1's byte pin on the old stub step hands over to a pin on its source; every other
  assertion in `test_viz_export_artifact.py` stays.

## Outcome

Minted 2026-10-17 from the station Dream's entry of that date (kedro-viz-publish's stub credentials drifted).

## Requirements

- ATLAS-CAP-62: the DAG export reaches Pages as a workflow artifact

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-62 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 32` (ledger key `epic-32`: done).
