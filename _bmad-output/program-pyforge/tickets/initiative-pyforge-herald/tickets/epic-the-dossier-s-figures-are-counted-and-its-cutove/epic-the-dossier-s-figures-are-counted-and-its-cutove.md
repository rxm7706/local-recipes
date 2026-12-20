---
type: epic
title: "The dossier's figures are counted and its cutover claims are bound to the ledgers (spec-pyforge-herald CAP-46; spec-python-foundry-cutover:CAP-14)"
parent: initiative-pyforge-herald
covers: [HERALD-CAP-43, HERALD-CAP-46, HERALD-CAP-61, HERALD-REQ-48]
sources: []
companions: []
after: []
status: done
risk: low
---

# The dossier's figures are counted and its cutover claims are bound to the ledgers (spec-pyforge-herald HERALD-CAP-46; spec-python-foundry-cutover:CUTOVR-CAP-14)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of
2026-11-10. The dossier is the cutover state `AGENTS.md` points every reader to. On 2026-11-10, 31 of its 42 stats and
its scale table are typed, its A→B section predates the rulings and says 44.4 to 44.6 are parked at backlog, its herald
section lists 8 of 12 deck verbs and says there is no MCP server code, and nothing checks an A→B row against the steward
ledger. Story 51.1 makes every band figure and scale-table row a count taken at build, and the build refuses a typed
stat (HERALD-CAP-46 amended, FR-12.5 amended). Story 51.2 rewrites the cutover claims, the herald section and the stale prose
from the tree and the rulings, and binds each A→B row to assertions a test resolves (spec-python-foundry-cutover:CUTOVR-CAP-14,
herald Epic 26: the dossier states the cutover's control plane). **HARD boundaries:**
- No figure is typed back in to replace a removed tile; a fact nothing can count stays in its section's prose under
  that section's `measured:` date (operator, 2026-11-10: the 28 uncountable tiles leave the bands).
- The measurer gains closed, structural counts only, as static reads under `--root`; no free-form pattern key, no git
  call; bespoke Python under `docs-site/` stays under 300 lines (herald:AD-23).
- The flip trigger is stated as ruled: the operator flips `pyforge.cutover_root` by hand, with no loop running, once
  the Launch slice is proven; nothing flips it automatically (second addendum, ruling 1).
- Herald imports no `pyforge.steward` and calls no `gh`; every assertion is resolved as data from tracked files.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (cutover readiness) and the operator's rulings of 2026-11-10.

## Requirements

- HERALD-CAP-43: the dossier YAML is the only source of truth
- HERALD-CAP-46: dossier figures are counted from the tree at build
- HERALD-CAP-61: one generator renders the whole Pages site
- CUTOVR-CAP-14: The dossier is the cutover's control plane.
- HERALD-REQ-48 (FR-12.5): The docs-site build shall count every dossier figure, name its build on every page it owns and publish `/llms.txt` for agents ← HERALD-CAP-61, HERALD-CAP-46

## Done when

- Every story of this epic is done and requirements HERALD-CAP-43, HERALD-CAP-46, HERALD-CAP-61 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md, section Requirements

## Notes

- Converted from v6 `## Epic 51` (ledger key `epic-51`: done).
- Decision: 2026-12-19 (herald Story 75.2, `tickets.py status` `undeclared_after` and `order_conflict`): Stories 51.1 and 51.2 wait on Story 52.1, so this Epic waits on Epic 52 in the initiative's `tickets.toml`, and its table moves after Epic 52's.
