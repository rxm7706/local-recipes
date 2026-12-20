---
type: epic
title: "The Pages deploy workflow is steward's duct (spec-pyforge-steward CAP-168)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-2, STEWRD-CAP-166, STEWRD-CAP-168]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Pages deploy workflow is steward's duct (spec-pyforge-steward STEWRD-CAP-168)

## Description

Minted 2026-10-14 from the station Dream's Realization-log entry of 2026-10-13 (the Pages duct), the herald Dream's
same-day lead entry (the Pages deployment, redesigned; M2), the brainstorm and design-thinking records of 2026-10-13
and the operator rulings of that day, via `bmad-spec` (STEWRD-CAP-168, FR-41; AD-4 amended). Measured 2026-10-13: the Pages
workflow ran 1,342 times since 2026-09-13 on an unconditional push trigger — 720 deploys, 621 cancelled — with a
full-history checkout each time; a replay of the published-inputs filter deploys 132 times in the same 30 days; a
deploy sat in `waiting` from 2026-10-06 to 2026-10-12 unseen. The file sat on herald's surface while steward owned the
duty, the budget, the registry row and the preflight that reads it. **HARD boundaries:**
- Steward owns the duct: the workflow file, the registry rows, the `pages` duty, the budget. Herald keeps the
  artifact's content (`docsite/**`, `docs-site/**`, `pages-build`, `pages-check`, `/herald/`); atlas keeps the
  Kedro-Viz producer (Story 30.1); doctor keeps `map.yaml`. No story here edits `docsite/**` or `docs-site/**` beyond
  a file name.
- One `deploy-pages` caller (herald herald:AD-21); no bot commit on `main`; nothing outward beyond this repository's own
  Pages, release and Actions. Steward reaches `gh`, `git`, `curl` and the build tasks by subprocess (AD-1); `main()`
  keeps every exit code (AD-8); the duty-count assertions move with the duty (AD-7).
- No job loses its STEWRD-CAP-166 fragment; `workflow_dispatch` ignores every pause; no workflow step or test writes a
  repository variable (`steward ci pause|resume --yes` is the one write path). The registry rows under
  `docs/governance/` land with the story that needs them, as a governance act.
- Every file another Spec governs is a co-governor reconcile on that Spec's memlog and a scoped stamp; a `blocked`
  row is the operator's — cross-station dependencies are named in `Deps:`, never minted blocked.

## Outcome

Minted 2026-10-14 from the station Dream's Realization-log entry of 2026-10-13 (the Pages duct), the herald Dream's same-day lead entry (the Pages deployment, redesigned; M2), the brainstorm and design-thinking records of 2026-10-13 and the operator rulings of that day, via `bmad-spec` (STEWRD-CAP-168, FR-41; AD-4 amended).

## Requirements

- STEWRD-CAP-2: `steward deploy dashboard`: one reconciled command publishes Pages
- STEWRD-CAP-166: every CI surface the operator can pause is declared once, switched by one convention, visible in one place and judged
- STEWRD-CAP-168: the Pages deploy workflow is steward's duct

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-2, STEWRD-CAP-166, STEWRD-CAP-168 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 102` (ledger key `epic-102`: done).
