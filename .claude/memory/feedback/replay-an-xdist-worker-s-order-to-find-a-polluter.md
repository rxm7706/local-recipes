---
name: "replay-an-xdist-worker-s-order-to-find-a-polluter"
description: "Find the test that pollutes an xdist worker by replaying that worker's test order serially from its -v log"
metadata:
  type: feedback
---

A test that fails only under pytest-xdist usually inherits state from an earlier test in the same worker: a logging handler, an environment variable, a cached module. Replay that worker's order serially and bisect it until the polluter and the victim remain.

**Why:** on 2026-10-08 steward 71.6 moved a suite under xdist. Atlas's trending tests then saw kedro's rich-handler INFO lines in stdout whenever an earlier test in the same worker had attached the handler; neither test failed alone.

**How to apply:** run the suite with `-v -n <N>`, keep the failing worker's `[gwN]` lines in order, write their node ids one per line to a file and run `pytest @ids.txt` (pytest 8.2 and later read arguments from an `@file`; the estate pins 9.x). Halve the list, keeping the victim last, until two tests remain. To leave one file out of a run, use `--ignore=<path>`: a `--deselect` node id is rootdir-relative and silently matches nothing when written from another directory.
