---
type: epic
title: "The switch script runs where it is documented to run (spec-pyforge-marshal CAP-278)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-278, MARSHL-CAP-76, MARSHL-CAP-77, MARSHL-REQ-224]
sources: []
companions: []
after: []
status: done
risk: low
---

# The switch script runs where it is documented to run (spec-pyforge-marshal MARSHL-CAP-278)

## Description

Minted 2026-09-28 (evening) from the station Dream's entry of the same name, under the bmad-switch-scope-enforcement fold.
`scripts/bmad-switch`'s shebang is `#!/usr/bin/env python3`, which is the system Python 3.12.3 on this machine. Its `--current`
and `--list` verbs load the Story 20.6 primitive: the installed import fails (`No module named 'pyforge'`) and the source-tree
fallback hits a `SyntaxError` at `scope.py:60`, the Python 3.14-only `except A, B:` form `ruff format` wrote under the package's
py314 target on 2026-09-20. Every document names the bare form. A new epic because Epic 20 (Stories 20.6 / 20.7, the primitive
and its hard fail) is `done`. **HARD boundaries:** `scope.py` stays the one primitive (no local copy, no 3.12 rewrite); the
switch and `--clear` are unchanged; the re-run happens at most once and nothing prints before it.

## Outcome

Minted 2026-09-28 (evening) from the station Dream's entry of the same name, under the bmad-switch-scope-enforcement fold.

## Requirements

- MARSHL-CAP-278: the switch script runs where it is documented to run, or says in one line why it cannot
- MARSHL-CAP-76: Both existing guards, `scripts/bmad-switch` and `MRS-INIT-003`, shall consume the primitive instead of keeping parallel copies
- MARSHL-CAP-77: `bmad-switch --current` shall exit non-zero on drift, and `marshal init` keeps its hard-fail posture against the requested slug
- MARSHL-REQ-224 (FR-224): WHEN the scope primitive will not load, `scripts/bmad-switch` shall re-execute itself once under the Guild environment ← MARSHL-CAP-278

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-278 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 69` (ledger key `epic-69`: done).
