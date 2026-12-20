---
name: "moving-files-one-directory-deeper-does-not-mean-every-path-f"
description: "When moving a test tree deeper, bump only path references that escape the moved subtree; ones inside it keep their index"
metadata:
  type: feedback
---

Moving files one directory deeper does not mean every `Path(__file__).parents[N]` gets +1. Before the move, sort the references: (a) ones that escape the moved boundary (package root, repo root) get +1; (b) ones whose target moved along with the file (a sibling suite directory, a local fixtures directory) keep their index; (c) ones derived from an already-corrected variable (`MEMBER_DIR.parents[3]`) are not touched. A hardcoded tests/<topic>/ string needs the new path segment, not an index change.

**Why:** on 2026-09-07 atlas Story 32.5 moved 15 loose test files and 22 topic directories under `src/shared/packages/pyforge-atlas/tests/unit/`. A blanket `parents[N]` to `parents[N+1]` rewrite over 36 occurrences broke three of them, for example `src/shared/packages/pyforge-atlas/tests/unit/pipelines/upstream_discovery/test_identity_parity_fixtures.py`, which reaches its fixtures through `parents[2] / "parity"` while `parity/` moved too. Eight failures, all path assumptions, none a real regression.

**How to apply:** classify every reference before the rewrite, then let the station's own suite be the gate; never trust the transformation over a green suite.

Enforcement: prose — this record
