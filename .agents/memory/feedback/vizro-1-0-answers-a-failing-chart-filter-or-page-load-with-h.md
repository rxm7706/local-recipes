---
name: "vizro-1-0-answers-a-failing-chart-filter-or-page-load-with-h"
description: "Test a Vizro 1.0 page by posting its page-load callback with layout values; fail on an error notification"
metadata:
  type: feedback
---

Vizro 1.0 answers a failing chart, filter or page load with HTTP 200 and a notification of class alert-error, where 0.1.x answered 500, so a test that reads only the status passes on a page whose data never arrived.
**Why:** 2026-12-24, atlas Story 59.1 (ATLAS-REQ-79), and its review: a first test that sent None for every control failed a healthy page with a range filter and could pass a page that fails only under its default selection.
**How to apply:** post the page's __on_page_load_action_<page id> callback through Flask's test client in a copied context, give each selector the value page.build() holds for it inside a test request context, and assert that no error notification comes back and that every table and chart id of the page is in the answer. A page with no table and no chart has no such callback; name those pages, do not allow a count. Hold the gate itself with a loader made to raise. The worked form is src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_page_load.py.

Enforcement: prose — this record
