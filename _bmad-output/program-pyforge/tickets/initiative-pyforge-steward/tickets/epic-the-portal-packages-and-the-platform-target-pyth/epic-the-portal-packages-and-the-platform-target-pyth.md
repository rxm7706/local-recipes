---
type: epic
title: "The portal packages and the platform target Python 3.14 (feature under CAP-153)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The portal packages and the platform target Python 3.14 (feature under STEWRD-CAP-153)

## Description

Minted 2026-10-11 from the station Dream's entry of that date (Python 3.14 floor for the portal packages and the
platform) and the operator's ask "can we add a story to update to python 3.14 - configuration targets Python 3.12 on
purpose: targeting 3.14 makes ruff". Every pixi environment resolves Python 3.14.7 and nothing runs the portal packages
or `src/platform` below it, yet the nine `django-*` packages declare `requires-python = ">=3.12"` and `src/platform`
keeps ruff `py312` and mypy `3.12`, values from the weeks when pap:AD-8 pinned the platform environment to
`python = "3.12.*"` (until Story 43.6, 2026-09-03). `target-version-check` is `spec-pyforge-steward` STEWRD-CAP-153's registry
check, so this is a feature under it and no CAP is minted; a new epic because Epic 66 is `done`. **HARD boundaries:**
- After Story 93.1, which gives each portal package its `[tool.ruff]` table and the not-yet-clean list.
- In the portal packages only the 13 PEP 758 rewrites change source; their other findings stay with each station's fix
  story, and `NOT_YET_CLEAN` does not change.
- `mypy` scope, the `platform-ci` workflow, `platform-ci-local`, the platform environments, pins and images do not change.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (Python 3.14 floor for the portal packages and the platform) and the operator's ask "can we add a story to update to python 3.14 - configuration targets Python 3.12 on purpose: targeting 3.14 makes ruff".

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 95` (ledger key `epic-95`: done).
