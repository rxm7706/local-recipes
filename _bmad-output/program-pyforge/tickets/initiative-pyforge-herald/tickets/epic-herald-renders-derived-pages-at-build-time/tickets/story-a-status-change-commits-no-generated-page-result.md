---
title: "a status change commits no generated page"
ticket: 1
status: built
interactive: false
review: independent
baseline_revision: "aefb32e756acb4d51bf758e451b6fe3a418d37d8"
---

# a status change commits no generated page

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| HERALD-CAP-69 status | `scripts/docs_roadmap.py:425` | `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py::test_a_status_change_touches_no_tracked_roadmap_file` | pass: status change leaves `docs/reference/roadmap.md` untouched; `--check` exits 0 |
| HERALD-CAP-69 build | `docs-site/src/loaders/shelf-docs-loader.ts:155` | `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py::test_the_shelf_loader_renders_the_current_roadmap_at_build`; `pixi run -e site pages-build` | pass: built `/reference/roadmap/` lists herald Story 77.1 under Built; tracked page was not regenerated |
| HERALD-CAP-69 demand | `scripts/docs_roadmap.py:419` | `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py::test_an_on_demand_render_shows_the_current_status`; `python scripts/docs_roadmap.py --render -` | pass: `--render -` prints the current page and writes no tracked file |
| HERALD-CAP-69 pages | `.github/workflows/pages.yml:59` | `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py::test_the_pages_workflow_runs_on_push_to_main` | pass: `push` to `main` has no path filter |
| HERALD-CAP-69 docs-site | `.github/workflows/pages.yml:56` | `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py::test_a_docs_site_pull_request_runs_the_pages_build` | pass: pull_request paths include `docs-site/**` |
| HERALD-CAP-69 flag states | `src/shared/packages/pyforge-herald/src/pyforge/herald/roadmap_gate.py:18` | `src/shared/packages/pyforge-herald/tests/unit/test_roadmap_flag.py` | pass: on leaves the tracked page; off still reds `--check` until regenerate |
| Must not change tickets.py | unchanged | git status | `_bmad/method/scripts/tickets.py` not in the diff |

Ruling: `--check` with the gate on exits 0 without comparing the tracked page — docs-currency would otherwise red every status change — cost if wrong: a hand-edited tracked roadmap would not red `--check` until the gate is off.

## Checks

- targeted tests red then green: exit 1 then 0
- `pyforge-herald-test`: exit 0 (1276 passed, 3 skipped)
- `pyforge-herald-live-test`: exit 0 (883 passed, 60 skipped; built-site tests skipped until docs-site-install)
- `pages-build`: exit 0
- `pages-check`: exit 0
- `detectors-ci`: exit 0
- `spec-surface-check`: exit 0

## Review

Independent review of `00aa36be3b89d73e6be4555b907b0298249eaa31` failed landing. The roadmap gate matched the story. Two live pins still read `on.push.paths` after this story removed that filter:

- `src/shared/packages/pyforge-steward/tests/meta/test_pages_workflow.py` now asserts push to `main` has no `paths`, and pull_request paths still include `docs-site/**`.
- `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_pages_liveness.py` now reads published inputs from `on.pull_request.paths` and asserts push has no path filter.

Those two pins were updated because they pin the workflow this story changed. Flag-off `gateRoadmap()` coverage and the generator `--check` usage line were healed in the same pass.
