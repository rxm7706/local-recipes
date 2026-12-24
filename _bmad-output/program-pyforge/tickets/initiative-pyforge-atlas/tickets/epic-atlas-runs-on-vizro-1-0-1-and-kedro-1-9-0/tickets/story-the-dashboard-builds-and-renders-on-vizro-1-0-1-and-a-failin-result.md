---
title: "59.1: the dashboard builds and renders on Vizro 1.0.1, and a failing page load fails a test"
ticket: 1
status: in-progress
interactive: true
review: none
---

# 59.1 result

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| ATLAS-REQ-79 — the dashboard builds | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:723`, `:759`, `:801`, `:888`, `:913`, `:950` and `dashboard/static_export.py:366` name `vm.Table`; fifteen lines of six test modules follow | `tests/unit/test_dashboard_app.py` on the lock that holds `vizro 1.0.1`, before the rename; then after it | `11 failed, 11 passed`, each failure `AttributeError: module 'vizro.models' has no attribute 'AgGrid'`; then passed. On a trial lock before this branch moved anything, atlas's package tests gave 38 failed and 40 errors, all on that name or on the server exiting over it, and 3105 passed with the names changed |
| ATLAS-REQ-79 — a failing page load fails a test | `src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_page_load.py:74` `post_action`; `:112` `open_page`; `:126` `page_load_problems`; `:172` and `:181` the two gate tests | the two gate tests with `dashboard.data.load_identity_workbook` made to raise in the source | `2 failed`: `{'identity-workbook': "error notification: ['Updating figures failed.']"}`, over the fixture data root and over a missing one; with the source restored, passed |
| the trap is held | `tests/integration/dashboard/test_dashboard_page_load.py:230` and `:248` | the module | passes: with a loader that raises, the answer is HTTP 200, its one error notification reads "Updating figures failed.", the page's table is absent from it, and the gate names the page |
| the gate posts what a browser posts | `tests/integration/dashboard/test_dashboard_page_load.py:102` `control_values`, which reads each selector's value from the page's own layout; `:188` the test | the test with the state left out of the request, as the gate first sent it; then as committed | `1 failed`: `{'range-probe': "error notification: ['Updating figures failed.']"}` on a healthy page with a range filter; then passed, the selector's value read as `[1, 9]` |
| every data page is checked | `tests/integration/dashboard/test_dashboard_page_load.py:163` | both gate tests | pass: the pages with no table and no chart are exactly `behind-upstream` and `whodepends` while `pyforge.atlas.board_projections` is off, and none with it on |
| the scan page's submit callback | `src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/app.py:759`, the check of the table's model; `tests/integration/dashboard/test_dashboard_page_load.py:208` | the test with `app.py:759` put back to `vm.AgGrid`; then as committed | `1 failed`: the answer carries the notification "Action failed." (`AttributeError: module 'vizro.models' has no attribute 'AgGrid'`); then passed: the status text and the scanned row reach the page |
| the two tasks the Story names | `pixi.toml:3006` `dashboard-dryrun`; `pixi.toml:2978` `vizro-static-export` | each with `pixi run --frozen -e pyforge-atlas`; the export with `--out` and `--data-root` outside the repository, over the fixture data | `dashboard-dryrun` exit 0, 208 passed; `vizro-static-export` exit 0, "wrote 34 boards" |
| the navigation container | `dashboard/app.py:959` `NAV_CONTAINER_ID`, `:982` | `tests/integration/dashboard/test_dashboard_e2e.py::test_dashboard_pages_semantic_nav_and_aria`, in the live half | passes: the fallback to the id of Vizro before 0.1.62 is gone, since the floor is 1.0.1 |
| both halves of atlas's suite | `pixi.toml` tasks `pyforge-atlas-test` and `pyforge-atlas-live-test` | each with `pixi run --frozen -e pyforge-atlas`, on `f1ab82ed` | exit 0 each. Package half: 3060 passed, 19 skipped; then 57 passed, 5 skipped. Live half: 389 passed; 166 passed; 103 passed |
| the dashboard renders | a headless Chromium against the server over the fixture data root, `vizro 1.0.1` | Feedstock Health and Factory Status, each in both themes | each page's grid mounts with rows (3 and 20), no element of class `alert-error`, no console error. Four screenshots, kept outside the repository under `~/.cache/atlas-kedro-newest/screenshots/` |

## Notes

- A page with no table and no chart has no page-load callback in Vizro 1.0.1, so the gate skips it; a page that holds one and has no callback fails `open_page` on its own assertion.
- `DESIGN.md` keeps the word `AgGrid` for the AG Grid table and now says that its model is `vm.Table`.

## Review

2026-12-24, one independent reviewer on `origin/main...d3aad4a5`, a session that had not built the Story and wrote nothing in the tree.

- Should-fix: the gate sent no value for a page's controls, so a healthy page with a range filter would have failed it and a page that fails only under its default selection would have passed. It sends each selector's layout value now; the range-filter test fails with the state left out.
- Note: no test ran the scan page's submit callback, so the line that checks the table's model could be reverted unseen. A test runs it now.
- Note: the gate allowed five pages to hold no table where two do. It names the two.
- Note: the Story's two tasks had no row here. They have one.
- Note: one test's docstring still said "Vizro 0.1.60 ships neither". It says "Vizro" now.
- Sound, as the reviewer read it: no removed Vizro name is left in code, and the 22 renamed lines build.

2026-12-24, a second independent reviewer on `01c91e41`: PASS, nothing blocks.

- Should-fix: the module's docstring called the scan submit "the one other server callback the dashboard defines". The dashboard also defines the second scan page's submit, a filter's own callback and a page's reset callback; the docstring says which one is run and which are not.
- Note: on the fixture data one page builds a filter, a dropdown, so the two gate tests over real pages pass with the state left out too; the range-filter test carries the default-selection check.
- Sound, as the reviewer ran it on a copy: with `app.py:759` put back, the scan test fails; with the state left out, the range test fails; with one page's table removed, both gate tests fail and name it. `control_values` gives a value for a dropdown, a slider, a date picker and a switch, and leaves no state behind.
