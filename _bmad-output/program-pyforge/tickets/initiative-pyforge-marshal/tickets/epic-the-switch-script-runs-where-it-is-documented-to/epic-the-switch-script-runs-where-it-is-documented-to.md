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

Its `--current` and `--list` verbs load the Story 20.6 primitive: the installed import fails (`No module named
'pyforge'`) and the source-tree fallback hits a `SyntaxError` at `scope.py:60`, the Python 3.14-only `except A, B:`
form `ruff format` wrote under the package's py314 target on 2026-09-20. Every document names the bare form. A new
epic because Epic 20 (Stories 20.6 / 20.7, the primitive and its hard fail) is `done`. **HARD boundaries:** `scope.py`
stays the one primitive (no local copy, no 3.12 rewrite); the switch and `--clear` are unchanged; the re-run happens
at most once and nothing prints before it.

## Outcome


## Requirements

- MARSHL-CAP-278: the project switch script runs where it is documented to run, or says in one line why it cannot (retired 2026-12-26: the project switch script is gone)
- MARSHL-CAP-76: Both existing guards, the project switch script and `MRS-INIT-003`, shall consume the primitive instead of keeping parallel copies (retired 2026-12-26: script and primitive gone)
- MARSHL-CAP-77: `marshal init` shall refuse, as `MRS-INIT-003`, a loop home whose `implementation-artifacts` link names another project, and never repoint it
- MARSHL-REQ-224 (FR-224): WHEN the scope primitive will not load, the project switch script shall re-execute itself once under the Guild environment (retired 2026-12-26: script gone) ← MARSHL-CAP-278

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-278 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
