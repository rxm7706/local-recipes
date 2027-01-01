---
title: "the cross-station fixture spells the conda-smithy pin once"
ticket: 4
status: built
baseline_revision: "b1120abb14dbbd451e3f28a8b2701a0bdaaa10b1"
---

# 246.4 result

STEWRD-CAP-223. The cross-station fixture `src/shared/packages/pyforge-steward/tests/fixtures/cross_station/pixi.toml` no longer spells the conda-smithy CalVer pin. The one spelling stays at `pixi.toml:1137` as `CFE_CONDA_SMITHY_SPEC`. The fixture's atlas-lock meta-test still reads this file (`src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py:54`); that check reads atlas floors and environments, not the lint pin.

## Verification & AC Proof

The reproducing test is the existing pin test. On this worktree at `b1120abb1`, before the fixture edit:

```
pixi run --frozen -e pyforge-guild pytest .agents/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py::test_the_lint_pin_is_spelled_once_in_pixi_toml
```

exited 1 and named `pixi.toml:1137` and `src/shared/packages/pyforge-steward/tests/fixtures/cross_station/pixi.toml:1137`.

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| BUG-01 | `src/shared/packages/pyforge-steward/tests/fixtures/cross_station/pixi.toml:1132`–`:1136` drop `CFE_CONDA_SMITHY_SPEC`; root pin stays `pixi.toml:1137` | parse of the fixture: `[feature.cfe-tasks.activation.env]` holds no keys; grep of the fixture tree for a CalVer conda-smithy spec | fixture does not spell the pin |
| BUG-02 | `.agents/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py:51` | `pixi run --frozen -e pyforge-guild pytest .agents/skills/conda-forge-expert/tests/meta/test_conda_smithy_pin_spelled_once.py::test_the_lint_pin_is_spelled_once_in_pixi_toml` | exit 0, 1 passed |
| BUG-03 | pin test was red on this baseline | same command as BUG-02 before the fixture edit | exit 1; no-change path does not apply |
| steward package half | — | `pixi run --frozen -e pyforge-steward pyforge-steward-test` | exit 0: 3318 passed, 4 skipped, then 33 passed |
| steward live half | — | `pixi run --frozen -e pyforge-steward pyforge-steward-live-test` | exit 0: 2718 passed, 4 skipped, then 75 passed |
| trigger map | — | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0: 72 passed |
