---
name: "a-station-test-that-names-a-tracked-path-in-a-string-constan"
description: "A path a station test names is a read: list it in both workflow triggers and its job's _paths array"
metadata:
  type: feedback
---

A station test that names a tracked path in a string constant (three or more path segments) reads that path, as src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py counts reads, and no read is exempt (operator ruling 2026-10-12, 'Trigger on planning too'). So the job that runs the test must fire on that path: list it in .github/workflows/pyforge-station-tests.yml's on.pull_request.paths, in the identical on.push.paths, and in the changes step's array for that job (for a test marked live_tree, the station's <station>_live_paths). Met on 2026-12-04 (steward Story 158.7): an _EXEMPT key added to test_no_station_assumes_local_recipes.py, a steward_live test, named a fixture path, and test_every_read_and_declared_glob_fires_its_job stayed red until all three lists named it. Editing that workflow then stales docs/reference/github-workflows.md (regenerate it with docs-github-workflows, then restamp once on the clean tree) and every authored docs page whose sources: list the workflow (re-verify each of its claims about the workflow, then move its verified: date).
