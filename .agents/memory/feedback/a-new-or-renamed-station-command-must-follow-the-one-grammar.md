---
name: "a-new-or-renamed-station-command-must-follow-the-one-grammar"
description: "A new station command follows the grammar and takes --format/--json, or is exempt with a reason; never a known-gaps row"
metadata:
  type: feedback
---

A new or renamed station command must follow the one grammar (at most three levels below the station, kebab-case names, a help line on every command) and, if it is a leaf, take --format text|json and --json or carry an exemption with a reason in OUTPUT_EXEMPT. Never add a row to tests/scripts/fixtures/command_output/known-gaps.txt for a new command: that list only loses rows, each station's conversion Story removing its own. Both checks live in tests/scripts/test_station_command_trees.py, run in pyforge-guild (scripts-lib-test), and skip in pyforge-ci.

Enforcement: detector — tests/scripts/test_station_command_trees.py (steward Stories 22.4 and 22.5)
