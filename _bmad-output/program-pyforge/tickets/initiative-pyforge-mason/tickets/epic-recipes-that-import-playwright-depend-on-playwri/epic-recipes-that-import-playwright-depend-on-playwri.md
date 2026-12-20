---
type: epic
title: "Recipes that import playwright depend on playwright-python (fix under spec-pyforge-mason CAP-18 and CAP-23)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-18, MASON-CAP-23]
sources: []
companions: []
after: []
status: done
risk: low
---

# Recipes that import playwright depend on playwright-python (fix under spec-pyforge-mason MASON-CAP-18 and MASON-CAP-23)

## Description

Minted 2026-10-12 from the station Dream's entry of that day (later), on the operator's ask "Do this task here: Audit
16 recipes that depend on conda playwright". Story 29.1's G107 check declares the `playwright` / `playwright-python`
pair without linting it. **HARD boundaries:**
- 30.1 touches the run dependencies and CFE blocks of the 15 recipes it names, three recipe defects found on the way
  (md2pdf-mermaid's missing LICENSE, universal-document-mcp's build script, openhands-ai's `noarch_platforms`), and
  the CFE retro surface in `retro(cfe):` commits only.
- Local only. No feedstock, staged-recipes or upstream PR is opened without an explicit ask.
- No `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock` file changes.
- 30.1 is a fix and carries no flag (`spec-feature-flag-governance` FTFLAG-CAP-1, Q1).

## Outcome

Minted 2026-10-12 from the station Dream's entry of that day (later), on the operator's ask "Do this task here: Audit 16 recipes that depend on conda playwright".

## Requirements

- MASON-CAP-18: the local mirror as source of truth
- MASON-CAP-23: recipe lifecycle machinery

## Done when

- Every story of this epic is done and requirements MASON-CAP-18, MASON-CAP-23 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 30` (ledger key `epic-30`: done).
- Decision: 2026-12-18 (mason Story 52.2, `tickets.py status` `undeclared_after`): Story 30.1 waits on Story 29.1, so this Epic waits on Epic 29 in the initiative's `tickets.toml`, with `needs` naming both Stories.
