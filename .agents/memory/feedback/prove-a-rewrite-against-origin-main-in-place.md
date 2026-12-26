---
name: "prove-a-rewrite-against-origin-main-in-place"
description: "Prove a rewrite equivalent against origin/main's file, in place, comparing every output or finding"
metadata:
  type: feedback
---

Byte-identical output from a run with zero findings proves little. Save the new file, `git show origin/main:<path> > <path>`, run, restore, and compare every output (every finding, every project's `to_json_dict()`, every rendered document, `diff -r` of rendered trees). Compare under `PYTHONHASHSEED=0` or by value (a frozenset's repr changes order between processes), check which version loaded with `hasattr(module, '<new name>')`, and never compare from a scratch mirror outside git (it changed a gate's result by itself) or via symlinked scripts (a script that inserts its own directory in sys.path imports the new module). Pin the old rule in a table test.

**Why:** PRs #2421, #2434, #2436 and #2440 (2026-11-27).

**How to apply:** Keep the comparison script with the change's evidence.

