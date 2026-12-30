---
name: "after-story-241-1-a-path-filtered-workflow-that-a-ruleset-wi"
description: "After Story 241.1, live-tree wiring tests read unfiltered pull_request and the changes-job path list"
metadata:
  type: feedback
---

After Story 241.1 a path-filtered workflow that a ruleset will require starts on every pull request, so live-tree wiring tests that used to read on.pull_request.paths must treat pull_request as unfiltered and read the old path list from on.push.paths and from the changes job. A summary job that needs every suite job is the reporter of that check, not a peer gate on the suite jobs.

Enforcement: detector — src/shared/packages/pyforge-core/tests/meta/test_conformance_lane_wired.py
