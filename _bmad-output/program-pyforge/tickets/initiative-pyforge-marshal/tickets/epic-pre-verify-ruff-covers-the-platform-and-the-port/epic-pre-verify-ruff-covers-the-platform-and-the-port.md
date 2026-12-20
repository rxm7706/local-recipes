---
type: epic
title: "Pre-verify ruff covers the platform and the portal packages"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-161]
sources: []
companions: []
after: []
status: done
risk: low
---

# Pre-verify ruff covers the platform and the portal packages

## Description

Minted 2026-10-11 from the station Dream's entry of that date (pre-verify ruff covers the platform and the portal
packages), on the operator's ask "Do this task here: Extend marshal pre-verify ruff to platform and portals". The story
fixes one defect of shipped behaviour under the capability that shipped it, so no CAP is minted and no flag is added.
It is a new epic because Epic 83, which shipped Stories 83.9 and 83.15, is `done`. **HARD boundaries:** pre-verify
hands ruff only the story's own changed files, each from the directory of the ruff table that governs it, and never
with `--unsafe-fixes`; a file with no table above it is left alone; a group whose ruff cannot run is recorded as
failed and never stops the others (AD-8); the ruff tables, the gates (`lint-types`, `platform-ci-local`) and
`MRS-GATE-015` belong to steward and do not change here; the tests of Stories 83.9 and 83.15 pass, edited only where
the ruling below says.

On the same day the operator ruled "Fold into 95.1 (Recommended)" on the chain's open decision: the `pyforge-marshal`
pixi environment had no ruff, so the real-ruff tests skipped outside a dispatch. Story 95.1 therefore also adds ruff
to the `pyforge-marshal` feature in `pixi.toml`, re-locks with `pixi lock`, regenerates `environment.yaml`, and makes
the real-ruff tests (83.15's included) fail instead of skip without ruff. **HARD boundaries (the environment change):**
- The one `pixi.toml` change is `[feature.pyforge-marshal.dependencies]`.
- Never `pixi add` or `pixi update`.
- `environment.yaml` comes only from the export's stdout.
- Every Spec that governs `pixi.toml`, `pixi.lock` or `environment.yaml` gets its reconcile entry and one scoped
  stamp.

## Outcome

Minted 2026-10-11 from the station Dream's entry of that date (pre-verify ruff covers the platform and the portal packages), on the operator's ask "Do this task here: Extend marshal pre-verify ruff to platform and portals".

## Requirements

- MARSHL-CAP-161: a session's self-report is input to verification, never the verdict

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-161 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 95` (ledger key `epic-95`: done).
