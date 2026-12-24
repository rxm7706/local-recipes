---
title: "59.2: atlas makes no deprecated Kedro call, and the kedro-skills tasks name 0.3.0's ids"
ticket: 2
status: in-progress
interactive: true
review: none
---

# 59.2 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-80 — the runner | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/mcp/tools.py:147` `s.run(pipeline_names=[name])` | `tests/unit/mcp/test_trigger_surface.py` and `tests/unit/mcp/test_kedro_mcp_absent.py`, rewritten first | before the fix `3 failed`: the fake session recorded `{'pipeline_name': 'vulnerability'}` where the tests ask `{'pipeline_names': ['vulnerability']}`; after it, passed |
| ATLAS-REQ-80 — no deprecated call anywhere | `src/shared/packages/pyforge-atlas/tests/unit/test_no_deprecated_kedro_call.py` | the module before the fix | `2 failed`: `{'src/pyforge/atlas/mcp/tools.py': [147]}` passes the keyword, and `{'src/pyforge/atlas/observability.py': [307]}` reads the key; two more tests of the module show each scan finds what it looks for. After the review the second test allows one read, the span's fallback (`:25` `FALLBACK_READER`, `:88` the test) |
| ATLAS-REQ-80 — the span | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:309` | `tests/unit/observability/test_observability_fixtures.py::test_the_pipeline_span_names_the_pipelines_kedro_ran`, and the real-session test of `tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py` | before the fix: `'__default__' == 'core'`, `'__default__' == 'core,vcs_health'`, and in the real session `'__default__' == 'derived_artifacts'`, while that test's two assertions on Kedro's own `run_params` passed (`pipeline_names == ['derived_artifacts']`, no `pipeline_name` key). After it, passed |
| ATLAS-REQ-80 — the span on the Dagster plane | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py:309`, the fallback to `pipeline_name`; `tests/unit/observability/test_observability_fixtures.py:354`, which builds the `run_params` of `kedro-dagster`'s own `KedroRunTranslator` | the observability tests and the source scan, written first, on the first fix | `4 failed`: three `'__default__' == 'vulnerability'` (two hand-written shapes and the real `kedro-dagster` one, whose `run_params` hold `pipeline_name` and no `pipeline_names`), and the scan finding no read where it now asks for one. After the fallback, passed |
| Kedro's warning is an error | `src/shared/packages/pyforge-atlas/pyproject.toml:104` `filterwarnings` | both halves of atlas's suite on `f1ab82ed` | exit 0 each. Kedro 1.9.0 announces `pipeline_name` through its logger (`kedro/framework/session/session.py:330`), which is why the source scan above exists |
| `kedro_init_version` | `src/shared/packages/pyforge-atlas/pyproject.toml:112` reads `1.9.0` | the suite | exit 0; the comment at `:18` says the floor matches it |
| ATLAS-REQ-61 — the tasks | `pixi.toml:2962` `kedro-skills-audit`, `pixi.toml:2967` `kedro-skills-install`, `:2969` its command | `src/shared/packages/pyforge-atlas/tests/meta/test_kedro_skills_tasks.py`, with the command's id put back to `catalog-config`; then as committed | `1 failed, 2 passed`: "the install task passes 'catalog-config'; the registry ships ['kedro-build-demo', 'kedro-catalog-config', ...]"; then `3 passed` |
| the install task writes nothing | a copy of the atlas project outside the repository | `kedro skills install kedro-catalog-config --ide claude` with `kedro-skills 0.3.0` | "Install of 'kedro-catalog-config' refused", naming the two modified copies; exit 0; `git status` of the copy empty |
| the tracked copy is the audited text | `src/shared/packages/pyforge-atlas/.agents/skills/catalog-config/SKILL.md`, its `.claude` twin and `.agents/skills/.installed.json` | `tests/meta/test_kedro_skills_tasks.py` | passes: one text in both folders, with its Atlas overrides, recorded as `catalog-config` at 0.1.1; the three files are unchanged by this branch |
| the station skill | `.agents/skills/pyforge-atlas/0.1.2/pyforge-atlas/SKILL.md:263` quotes the runner's docstring | `tests/meta/test_skf_skill_and_persona.py` | `19 passed`; `mcp/tools.py` kept its line count, so no citation moved |

## Notes

- A Kedro 1.9.0 session's `run_params` holds `pipeline_names` and no singular key (`kedro/framework/session/session.py:406`), so the span attribute read `__default__` for every session run. `kedro-dagster` 0.8.1 writes `pipeline_name` alone (`kedro_dagster/kedro.py:204`), which the span reads as its fallback. Atlas's own comment in `admission.py` had recorded the missing key for Kedro 1.5.0; which release dropped it was not checked.

## Review

2026-12-24, one independent reviewer on `origin/main...d3aad4a5`, a session that had not built the Story and wrote nothing in the tree.

- Must-fix: the first fix read only `pipeline_names`, and `kedro-dagster` builds its `run_params` with `pipeline_name`, so every run of the Dagster plane would have been named `__default__` where the old code named it. The span falls back to that key now, a test builds `kedro-dagster`'s real `run_params`, and the scan allows the one read. The comment in `admission.py`, the test docstrings, the epic memlog, the Dream entry and the PRD's FR-80 said the same false thing and are corrected.
- Should-fix: `AGENTS.md` of the package still showed `session.run(pipeline_name=...)`. It shows `pipeline_names=[...]`.
- Note: the test of the tracked skill copy holds its Atlas heading and its recorded version, not the audited body. Left as it is: the three files are unchanged by this branch, and git holds their bytes.
- Sound, as the reviewer read it: the install task refuses on drift and writes nothing; every hook spec atlas registers is in `cap18.py`.

2026-12-24, a second independent reviewer on `01c91e41`: PASS, nothing blocks.

- Should-fix: "a run is named on both planes" was not true in effect. The span carries the name on the Dagster plane, and is never closed there: `kedro-dagster` calls `after_pipeline_run` with `run_results=None` and no `run_result`, which `AtlasObservabilityHooks.after_pipeline_run` declares, so pluggy raises `HookCallError` (the reviewer ran it with every hook of `settings.HOOKS` and `kedro-dagster`'s real call: no finished span). That is residual (1) of `DW-AD23-2`, open since Story 10.6, with a test that pins the raise. This Story leaves it open and the Dream entry now says so: it changes a hook signature and ten call sites of another Story's tests, and the row has three more residuals.
- Sound, as the reviewer ran it on a copy: with the fallback removed, three observability tests and the source scan fail; the precedence is `pipeline_names`, then `pipeline_name`, then `__default__`.
