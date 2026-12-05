---
name: "a-herald-test-module-that-builds-the-docs-site-calls-pages-a"
description: "Mark a test module that builds or reads docs-site live_tree, or the package half runs it"
metadata:
  type: feedback
---

A herald test module that builds the docs site (calls pages_astro.astro_build) or reads docs-site/ carries pytestmark = pytest.mark.live_tree. Unmarked, it runs in the package half (pyforge-herald-test): steward's test_station_tests_trigger_map.py reds test_the_package_half_reads_nothing_outside_its_package and the root-handoff tests, and its Astro builds fail under a tmpfs TMPDIR (EXDEV, Story 117.13).

**Why:** 2026-12-05, herald Story 72.1: test_build_cache.py shipped unmarked; the dispatch's verify-fix session hid the tmpfs failure by moving build trees onto the repository's disk, and PR #2500 was refused on red steward-live-test.

**How to apply:** give a new module under a station's tests/ that reads outside its package the live_tree mark before its first run, and run steward's test_station_tests_trigger_map.py in -e pyforge-steward after adding one.
