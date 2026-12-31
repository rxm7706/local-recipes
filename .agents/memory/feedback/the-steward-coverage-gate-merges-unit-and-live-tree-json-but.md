---
name: "the-steward-coverage-gate-merges-unit-and-live-tree-json-but"
description: "Cover a touched module with package-half tests; a live-tree subprocess run does not count toward the unit floor"
metadata:
  type: feedback
---

The steward coverage gate merges unit and live-tree JSON, but a live-tree test that runs pyforge.steward.catalog_versions as a subprocess does not execute the module in-process. Story 246.2 sat at 79.2 percent until tests/unit/test_catalog_versions.py drove the remaining branches on fixture trees. A new steward unit module must also be named on oracle-map.md or test_every_steward_test_module_is_named fails the live-tree half.

Enforcement: prose — this record
