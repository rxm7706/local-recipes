---
name: "cache-pure-parses-by-text-and-hand-out-copies"
description: "Cache a pure parse by its input text, cache refusals too, and hand each caller a deep copy"
metadata:
  type: feedback
---

Cache a pure parse or analysis by its input text, not its path (a path's mtime can go stale): `functools.lru_cache` over the text, `yaml.CSafeLoader` for YAML (109 parses took ci_surface_gates.py --check from 2.68 s to 0.17 s), per-module analysis keyed by (module, text) in whole-package mutation tests (69 s to 16.5 s). Cache refusals too, and return `copy.deepcopy` so no caller's change reaches another. Diff every output against the old code, and add a test that the cache changes no fact.

**Why:** PRs #2407, #2440 and #2446 (2026-11-26 to 2026-11-27).

**How to apply:** Key on content; copy on return; prove equivalence.

