---
name: "story-243-1-added-tests-meta-test-derived-registries-live-py"
description: "Declare a live_tree root handoff in ROOT_HANDOFF_INPUTS in the same change as the test"
metadata:
  type: feedback
---

Story 243.1 added tests/meta/test_derived_registries_live.py, which locates the repo root and hands it to derived_map_rows and live_caps. pyforge-steward-live-test then failed three trigger-map tests until that file was declared under steward_live in ROOT_HANDOFF_INPUTS with the globs the handed-off code reads. Declare the handoff in the same change that adds the live test.

Enforcement: prose — pyforge-steward-live-test trigger map
