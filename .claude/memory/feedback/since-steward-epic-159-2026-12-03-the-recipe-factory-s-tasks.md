---
name: "since-steward-epic-159-2026-12-03-the-recipe-factory-s-tasks"
description: "Run recipe work in -e cfe and Guild tasks in -e pyforge-guild; local-recipes is the operator's lab and runs no task"
metadata:
  type: feedback
---

Since steward Epic 159 (2026-12-03) the recipe factory's tasks are a cfe-tasks feature run as pixi run -e cfe <task>, Guild-type tasks run in -e pyforge-guild, and the Kedro prototype's tasks in -e pyforge-atlas. local-recipes stays defined as the operator's personal lab: it composes no task feature, sits outside every solve-group, and its dependency table is the operator's, never shrunk or edited by an agent unasked. The repo guard (pyforge-steward tests/meta/test_no_station_assumes_local_recipes.py) fails any tracked code or config that invokes it; prose is swept by hand. Why: the 9.3 GB environment carried dagster, transformers, llama.cpp and wagtail that the factory never imports.

Update 2026-12-03 (atlas Story 57.1): the Kedro prototype mirror and its four pyforge-atlas tasks are deleted, so no Kedro prototype task remains in any environment.
