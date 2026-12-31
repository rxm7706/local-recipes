---
name: "deck-facts-py-emit-root-reads-live-docs-dreams-and-archive-d"
description: "Declare archive/docs/dreams on herald_live_paths when a live test hands the root to deck_facts.py"
metadata:
  type: feedback
---

deck_facts.py --emit --root reads live docs/dreams and archive/docs/dreams. A herald live_tree test that hands the repository root to that script must declare archive/docs/dreams/** in ROOT_HANDOFF_INPUTS, and herald_live_paths must name archive/docs/dreams, or test_every_read_and_declared_glob_fires_its_job stays red after the handoff is declared. Met on herald Story 77.2 (2026-12-30).

Enforcement: detector — src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
