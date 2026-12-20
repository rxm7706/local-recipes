---
name: "a-station-test-that-names-a-tracked-path-in-a-string-constan"
description: "A path a station test names is a read: list it in both workflow triggers and its job's _paths array"
metadata:
  type: feedback
---

A station test that names a tracked path in a string constant reads that path, as src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py counts reads: a path of three or more segments, or an exact tracked path of two (it skips a string holding a space or a glob character). No read is exempt (operator ruling 2026-10-12, 'Trigger on planning too'), so the job that runs the test must fire on that path. test_every_read_and_declared_glob_fires_its_job needs the path in the changes job's array for that job (for a test marked live_tree, the station's <station>_live_paths) and in .github/workflows/pyforge-station-tests.yml's on.pull_request.paths; test_the_pull_request_and_push_path_lists_are_identical then needs it in on.push.paths as well. Met on 2026-12-04 (steward Story 158.7): an _EXEMPT key added to test_no_station_assumes_local_recipes.py, a steward_live test, named a fixture path, and the trigger map stayed red until all three lists named it. That trigger change then takes the docs-pages hub's steps for docs/reference/github-workflows.md and for every page whose sources: list the workflow.
