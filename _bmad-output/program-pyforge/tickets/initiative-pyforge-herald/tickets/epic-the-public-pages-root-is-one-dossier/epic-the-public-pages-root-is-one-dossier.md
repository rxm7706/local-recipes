---
type: epic
title: "The public Pages root is one dossier (spec-pyforge-pages)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-43, HERALD-CAP-44, HERALD-CAP-45, HERALD-CAP-46, HERALD-CAP-47]
sources: []
companions: []
after: []
status: done
risk: low
---

# The public Pages root is one dossier (spec-pyforge-pages)

## Description

**Spec binding.** `spec-pyforge-pages` CAP-1..5 (herald; Dream `docs/dreams/pyforge-pages.md`,
`specified` 2026-09-13). The PyForge dossier lives in `docsite/content/dossier.yml`; Pages,
the gallery, and the Claude Artifact build are renders. Kedro-Viz stays at `/kedro-viz/`.
One `deploy-pages` caller. After steward 54.5, python-foundry re-derives this surface —
it is kernel cargo, not a 44.4 fold. **HARD boundaries:** never a second Pages deploy;
`build.py` never blanket-`rmtree`s `docs/dashboard/`; `environment.yaml` stays
byte-identical; verify is advisory in CI; `maintenance` label; not Lane 1.

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 22` (ledger key `epic-22`: done).
