---
name: "scripts-ad-citation-baseline-json-and-scripts-cap-citation-b"
description: "Never add a row to the ad- or cap-citation baselines; fix the citation or the checker"
metadata:
  type: feedback
---

scripts/.ad-citation-baseline.json and scripts/.cap-citation-baseline.json only shrink: tests/scripts/test_ad_citation_check.py::test_the_committed_baselines_only_shrink (in scripts-lib-test, a full-preflight lane) fails when either grows, though the citation check itself exits 0 with the new row. Why: in the BMAD v7 completion a baseline row added for a moved citation passed detectors-ci and then failed the full preflight. How to apply: qualify the id (<spine>:AD-n, spec-x:CAP-n), reword an id-shaped token in prose, or teach the checker the file is definition text (as it now skips capabilities-companion sections), with a test shown red first.
