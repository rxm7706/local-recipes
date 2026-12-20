---
type: epic
title: "Close the CFE rebuild campaign at slices 1–2"
parent: initiative-pyforge-mason
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Close the CFE rebuild campaign at slices 1–2

## Description

**Spec binding.** `spec-conda-forge-expert-rebuild`, MASON-CAP-15 / MASON-CAP-16 / MASON-CAP-17. Minted 2026-09-09
from the operator's fleet-readiness ruling
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/research/fleet-readiness-decision-batch-2026-09-09.md`
§ 2.3 **C2**, evidence rows mason-B1 / mason-B2 / mason-B3): OQ3 answered **NO** — full scope does
not survive the measured cost, so the endgame is declared over **slices 1–2 only**. Slice 3
(atlas-owned under Story 12.5, 12.3× slice 1) and slice 4 are **not briefed and will not be**;
`campaign.re_scope_gate_2` is moot. OQ4 answered **delete-on-cutover, no stubs** — Mason reaches
CFE by filesystem path, not by import, so a stub module cannot serve a path resolver, and MASON-CAP-5's
degradation path already handles a missing root. **HARD boundaries:** the work edits
`.claude/skills/conda-forge-expert/**`, so it runs through `conda-forge-expert` (CLAUDE.md **Rule 1**)
and ends with a CFE retro (**Rule 2**). Rule-2 retros during the overlap window still land in the
**legacy** skill only and dual-land into the compiled slices in the same PR (the ratified OQ5
constraint / MASON-CAP-16 clause (b)).

**Also carried here (added 2026-09-09).** This epic is mason's **outstanding CFE-skill-surface
obligations**, not only the campaign close — the two stories share one surface, one Rule-1 route
and one Rule-2 retro window, so batching them means a single CFE release closes both instead of
two separate skill-surface PRs. Story 15.2 lands the Rule-2 retro that Story 13.2 deferred
(`DW-13-2-1`): CLAUDE.md Rule 2 says a conda-forge effort is **not done** until its retro lands,
and that retro has now been unwritten across four CFE releases.

**Batching plan superseded (2026-09-10).** Story 15.1 shipped its own independent CFE Rule-2
retro (v8.90.2, PATCH) per its own spec's explicit instruction — the "single CFE release closes
both" batching above did not hold. Story 15.2 lands its own separate version bump (v8.90.2+1 at
whatever PATCH/MINOR the retro's findings warrant).

## Outcome

Spec binding.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 15` (ledger key `epic-15`: done).
