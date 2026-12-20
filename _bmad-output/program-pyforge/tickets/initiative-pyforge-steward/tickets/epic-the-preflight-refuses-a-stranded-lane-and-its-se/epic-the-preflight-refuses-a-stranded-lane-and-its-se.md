---
type: epic
title: "The preflight refuses a stranded lane, and its serial reference resolves under pixi (fix under spec-pyforge-steward CAP-159; no CAP)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-159]
sources: []
companions: []
after: []
status: done
risk: low
---

# The preflight refuses a stranded lane, and its serial reference resolves under pixi (fix under spec-pyforge-steward STEWRD-CAP-159; no CAP)

## Description

Minted 2026-10-16 from the station Dream's Realization log entry of the same date (a selected lane strands its
dependency). `run_preflight` never ends when a lane it runs depends on a lane outside the run: the lane is then never
ready and never blocked, and the scheduler loops with nothing in flight. CI's selection leaves a dependency out only
when nothing in CI runs it with the lane (a lane CI's reader matches by its command line, a fast-core detector, a lane
no CI step runs, and, found at re-review, a paused lane `--ignore-ci-pauses` re-adds without the dependency the same
pause holds back), so the run is refused, never widened. `pixi run -e pyforge-guild pr-preflight-lanes`, the serial
reference, fails before any lane starts, because pixi looks the `site` tasks' bare dependencies up in the environment
the run was invoked in. It closes `DW-steward-103-6-1`, `DW-steward-103-6-2` and `DW-steward-45-1-1`. It is a new epic
because Epic 106, the last STEWRD-CAP-159 fix, is `done`. *(Revised at review, 2026-10-16: the first cut pulled a missing
dependency in; the orchestrator's ruling dropped that for the refusal alone. The re-review added the
`--ignore-ci-pauses` case. The story spec's change log records why.)*
**HARD boundaries:**
- A fix: no CAP, no FR, no flag (`spec-feature-flag-governance` Q1), no `SPEC.md` change.
- The lanes CI's rules select, the journal and the exit codes do not change: a stranded run is refused with
  `EXIT_CONFIG` (2), the code every config refusal already uses, before any install or lane, and journals nothing. The
  run set is never widened beyond the selection, and the scheduler loop is not restructured.
- `pixi.toml` changes only the `depends-on` entries of the `[feature.site.tasks.*]` tasks, each now naming
  `environment = "site"`, and the rationale comment on herald's coverage gate: no dependency, version, lock or
  `environment.yaml` change, and `list_preflight_lanes` returns the same 36 lanes, in the same order with the same
  edges, before and after.
- The cross-station edits are herald's three meta tests that pin the `site` tasks' `depends-on` shape
  (`test_docs_site.py`, `test_docs_site_validators.py`, `test_one_generator.py`), restated to the new shape with no
  assertion weakened, and the docstring of herald's `test_the_coverage_gate_takes_no_install_dependency`
  (`test_built_site_tests_install_first.py`), whose stated reason this story changes.

## Outcome

Minted 2026-10-16 from the station Dream's Realization log entry of the same date (a selected lane strands its dependency).

## Requirements

- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-159 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 107` (ledger key `epic-107`: done).
