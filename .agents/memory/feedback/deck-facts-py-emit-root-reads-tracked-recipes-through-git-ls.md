---
name: "deck-facts-py-emit-root-reads-tracked-recipes-through-git-ls"
description: "Declare recipes and groundtruth inputs when a live test hands deck_facts.py the root"
metadata:
  type: feedback
---

deck_facts.py --emit --root reads tracked recipes/ through git ls-files -- recipes, and the groundtruth inputs .agents/mcp/conda_forge_server.py and src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py. A herald live_tree test that hands the repository root to that script must declare recipes/**, .agents/mcp/conda_forge_server.py and that factory.py path in ROOT_HANDOFF_INPUTS, and herald_live_paths must name recipes, the MCP server and factory.py, or those changes leave herald_live false. Met on herald Story 77.2 (2026-12-30).

Enforcement: detector — src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py
