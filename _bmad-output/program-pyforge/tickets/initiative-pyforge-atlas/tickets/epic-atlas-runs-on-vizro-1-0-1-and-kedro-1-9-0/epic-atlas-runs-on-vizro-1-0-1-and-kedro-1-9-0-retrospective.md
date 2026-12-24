---
epic: epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: atlas Epic 59, atlas runs on Vizro 1.0.1 and Kedro 1.9.0

## Epic summary

- Tickets: two Stories, 59.1 and 59.2, both `done` (`tickets.py status` on the epic folder: total 2, done 2). No `built` row and no pending ticket.
- Criteria: declared, the epic file's `## Requirements` (ATLAS-REQ-79, ATLAS-REQ-80, ATLAS-REQ-61) and `## Done when`.
- Landed in pull request 22, merge `ce7a8767` (commits `9e3221d1` to `530251c6`), on 2026-12-24.
- Sources checked: the epic file and its `.memlog.md`; the two Stories' result files, each with its `## Verification & AC Proof` table and `## Review` section; the atlas Dream entry of 2026-12-24; `src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_page_load.py`, `tests/unit/test_no_deprecated_kedro_call.py`, `tests/meta/test_kedro_skills_tasks.py` and `tests/unit/observability/test_observability_fixtures.py`; `src/pyforge/atlas/observability.py` and `mcp/tools.py`; atlas's deferred-work ledger, the row `DW-AD23-2`; `git log 1158e2b1..ce7a8767`; the team-memory records of commit `530251c6`; the building session's brief and transcript, its two review briefs and the reviewers' hand-backs (session files, not tracked).

## Environment improvements

Ranked. Each is proposed unless it says applied; none is applied in this run.

1. **Automated check: every hook is fired with each plane's real call.** The first fix of Story 59.2 read `pipeline_names` alone and would have named every run of the Dagster plane `__default__`, because `kedro-dagster` builds its own `run_params` with `pipeline_name`; the suite passed, and the independent review found it by running `kedro-dagster`'s translator (the 59.2 result file, `## Review`, the must-fix). The second review found the neighbouring defect the same way: on that plane `after_pipeline_run` raises, since `kedro-dagster` omits `run_result` (`DW-AD23-2`, residual 1; `tests/unit/test_admission.py` pins the raise). One test now builds `kedro-dagster`'s real `run_params` (`test_observability_fixtures.py:354`). Proposed: a contract test that fires each implementation in `settings.HOOKS` with the arguments a Kedro session passes and with the arguments `kedro-dagster` passes, for the before, after and error hooks, so a signature or a key that one plane does not supply fails by name.
2. **Automated check: the page-load gate runs a page's other callbacks.** The gate added by Story 59.1 posts each page's page-load callback and one scan page's submit; a filter's own callback and a page's reset callback are not run (the module's docstring; the 59.1 result file, `## Review`, second review). Proposed: the same `post_action` helper posts each `__filter_action_*` and `__reset_controls_action_*` callback the built dashboard lists.
3. **Automated check: fixture data that builds every kind of control.** On the fixture data root one page builds a filter, a dropdown, so the two gate tests over real pages pass even with the controls' values left out; a throwaway page carries the range-filter case (the 59.1 result file, `## Review`, second review's note). Proposed: the fixture tree gains rows that make one numeric and one date filter build on a real page.
4. **Automated check: both states of `pyforge.atlas.board_projections`.** The flag is on by default in the environment the suite runs in, so the branch of the gate that names the two pages with no table never runs there; the second reviewer ran it by hand under another environment and it passed (its hand-back, restated in the 59.1 result file). Proposed: the gate's two tests are parametrised over the flag.
5. **Automated check: a bare `pytest` at the repository root.** A command substitution that matched no file ran `pytest` with no path; it collected every tree, and importing `recipes/mypy/test_mypyc.py` wrote `fib.py` at the root. Applied in `530251c6` as the team record `pytest-find-dir-name-file-with-no-match-runs-pytest-with-no.md`. Proposed besides: a root `pytest.ini` whose `norecursedirs` names `recipes`, since no root pytest configuration exists.
6. **Reviewer guidance: a move of a library names each caller of every seam it changes.** The brief of this effort carried the lead "`kedro-dagster` passes hooks `pipeline_name` where Kedro gives `pipeline_names`", and the first fix still served one plane only (the session's brief; the 59.2 result file's must-fix). No `REVIEW.md` exists at the repository root. Proposed: one line in `docs/reference/agent-brief-template.md`: for a library move, the brief lists each plane or caller that reaches a changed seam, and the builder shows a test for each.
7. **Navigation: where a Vizro 1.0 page-load test is worked out.** Two review rounds went into what the request must carry (each control's layout value) and what the answer must hold. Applied in `530251c6` as the team record `vizro-1-0-answers-a-failing-chart-filter-or-page-load-with-h.md`, on the hub `test-design`.
8. **Navigation: Kedro reports a deprecated argument through its logger.** `filterwarnings = error::kedro.KedroDeprecationWarning` does not catch `session.run(pipeline_name=...)`, which Kedro 1.9.0 announces with `self._logger.warning` (`kedro/framework/session/session.py:330`); the source scan `test_no_deprecated_kedro_call.py` exists for that reason and says so in its docstring. No further pointer is proposed.

No line of `AGENTS.md` at the repository root was found stale by this epic's work. The atlas package's own `AGENTS.md` line on `session.run` was stale and is corrected in the epic (`01c91e41`).

## Optional code follow-ups

- `DW-AD23-2`, residual 1: drop `run_result` from `AtlasObservabilityHooks.after_pipeline_run`, which does not read it, so the Dagster-plane span closes; fourteen positional call sites (thirteen in `tests/unit/observability/test_observability_fixtures.py`, one in `tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py`) and the pinned test in `tests/unit/test_admission.py` follow.
- `kedro-skills` 0.3.0 ships a `kedro-catalog-config` text that atlas has not audited; the tracked copy is the 0.1.1 text, and `test_kedro_skills_tasks.py` holds its heading and recorded version, not its body.

## Verdict

`accepted-with-open-items`. Each `## Done when` clause holds on `ce7a8767`: both Stories are `done`; both halves of atlas's suite exited 0 in `-e pyforge-atlas` on the lock steward's Epic 180 wrote, alone and inside two full local gates (53 of 53 lanes each); the page-load test fails on a page whose loader raises and names it; the dashboard rendered headless under Vizro 1.0.1, two pages in both themes, with rows and no error alert, the screenshots kept outside the repository; atlas's tests pass with Kedro's deprecation warning raised as an error; `kedro-skills-audit` and `kedro-skills-install` name the ids `kedro-skills` 0.3.0 ships.

What stays open past the close:

- On the Dagster plane the pipeline span carries the run's name, and `after_pipeline_run` raises there, so the span is not closed; by a reading of `kedro-dagster`'s after-op, which has no handler, the op fails (`DW-AD23-2`, residual 1, open since before this epic; no Dagster job was run to see it).
- The gate does not run filter and reset callbacks (item 2).
- The four screenshots are session files under `~/.cache/atlas-kedro-newest/screenshots/`; no tracked file holds them.

## Assumptions

- The scope is the epic alone; steward Epic 180, which landed in the same pull request, has its own retrospective.
- The operator's word to close both epics ("Close both epics", 2026-12-24) came before this retrospective was written; the product owner's rule puts the retrospective first, and the closure check runs after it, by a session that did not build the Stories.
- "Kept as evidence" in the epic's `## Done when` is read as kept where the operator can open them, not as tracked files: the repository tracks no dashboard screenshot.
- The reviewers' hand-backs are session files; what they found is restated in the result files' `## Review` sections, which are tracked.
