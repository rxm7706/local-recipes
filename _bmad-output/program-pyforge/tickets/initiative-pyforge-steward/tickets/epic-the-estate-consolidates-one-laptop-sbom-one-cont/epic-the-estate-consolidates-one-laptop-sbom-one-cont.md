---
type: epic
title: "The estate consolidates — one laptop SBOM, one control plane, one instruction surface (spec-python-foundry-cutover fnd:CAP-12..15)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, CUTOVR-CAP-12, CUTOVR-CAP-13, CUTOVR-CAP-14, CUTOVR-CAP-15, CUTOVR-CAP-7]
sources: []
companions: []
after: []
status: done
risk: low
---

# The estate consolidates — one laptop SBOM, one control plane, one instruction surface (spec-python-foundry-cutover fnd:CUTOVR-CAP-12..15)

## Description

Minted 2026-09-25 from `docs/dreams/pyforge-unifying-strategy.md` § *Where next* →
*Consolidation — 2026-09-25*, which folds PRs #1563 / #1564 / #1576 and the BMAD-method
whitepaper (`research/technical-pyforge-unifying-strategy-bmad-method-whitepaper-2026-09-25.md`). The
operator's rulings are in the Spec's memlog: `pyforge-foundry-full` is the default laptop
install; three platforms, platform-limited stack pieces in a layer; PostgreSQL 17 everywhere,
proven; no archive of A (`fnd:CUTOVR-CAP-7` / 44.10 retired). **HARD boundaries:** the three source
PRs are reference only — each story ports its payload and never merges a PR; no Epic 44
`blocked` key flips; `pyforge.cutover_root` does not flip; nothing edits `python-foundry`;
Postgres is never bumped and `platform-dev` never dropped to clear a solve. Herald (26.1) and
scribe (21.1) own the stories on their surfaces; this epic carries index rows for them only.
Campaign phase 5 (close conda-forge gaps) is minted as Mason stories from 67.3's list, not here.

## Outcome

Minted 2026-09-25 from `docs/dreams/pyforge-unifying-strategy.md` § *Where next* → *Consolidation — 2026-09-25*, which folds PRs #1563 / #1564 / #1576 and the BMAD-method whitepaper (`research/technical-pyforge-unifying-strategy-bmad-method-whitepaper-2026-09-25.md`).

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- CUTOVR-CAP-12: A developer laptop shall install `pyforge-foundry-full` and from it alone run the stations, local recipe generation and builds, tests, lint and the local CI mirrors.
- CUTOVR-CAP-13: The operator shall be able to prove the laptop needs nothing beyond the SBOM, every gap having an owner.
- CUTOVR-CAP-14: The dossier shall show operators and Smiths the A→B cutover's state in one place.
- CUTOVR-CAP-15: Every harness shall read first what this repository is and how A and B divide work, then a short behavioural core.
- CUTOVR-CAP-7: (retired) `local-recipes` shall become read-only history.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 67` (ledger key `epic-67`: done).
