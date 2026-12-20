---
type: epic
title: "Atlas passes mypy in `pyforge-foundry-full`, and a lane keeps it so (fix under spec-pyforge-atlas CAP-20)"
parent: initiative-pyforge-atlas
covers: [ATLAS-CAP-20]
sources: []
companions: []
after: []
status: done
risk: low
---

# Atlas passes mypy in `pyforge-foundry-full`, and a lane keeps it so (fix under spec-pyforge-atlas ATLAS-CAP-20)

## Description

Minted 2026-10-14 from the station Dream's entry of that date (foundry-full mypy), from `DW-atlas-steward-100-7-1`,
and from the operator's approval, "chain the three DWs". `sbom-laptop-gate` runs `lint-types` inside
`pyforge-foundry-full`, where Atlas's real runtime libraries are installed, and mypy finds 72 errors in 8 Atlas files
there (measured at `846d8383f5`). `pyforge-guild`, where the CI `lint-types` lane and `pr-preflight` run mypy, lacks
those libraries and reads them as `Any`, so CI stays green, and no workflow runs mypy in `pyforge-foundry-full`. A
defect against `spec-pyforge-atlas` ATLAS-CAP-20 (one command runs every check CI runs, type checking included; AD-32: local
and CI never drift apart), so no CAP is minted. The lane itself is `spec-pyforge-steward:STEWRD-CAP-153`'s and its list
`spec-pyforge-steward:STEWRD-CAP-159`'s; both are cited, not changed. A new epic, because no open atlas epic owns the type
gate. **HARD boundaries:**
- Typed call sites first. One per-module, per-code override (`call-arg` on `pyforge.atlas.dashboard.app`, Vizro's
  `Annotated` defaults) and nothing broader. Never `ignore_errors`, an inline `# type: ignore` or a `cast`.
- The lane is the existing `mypy` task run in `pyforge-foundry-full`: one more step in the existing `lint-types` CI job
  and one more `pr-preflight` lane. No new script, environment, dependency or plugin.
- No test is weakened (AD-11). The four OpenLineage assertions move to the key the spec defines; touched modules meet
  the 80% unit floor without a lowered floor or a skipped test.

## Outcome

Minted 2026-10-14 from the station Dream's entry of that date (foundry-full mypy), from `DW-atlas-steward-100-7-1`, and from the operator's approval, "chain the three DWs".

## Requirements

- ATLAS-CAP-20: A developer runs one command that executes every
- STEWRD-CAP-153: lint and types gate the ten `pyforge-*` packages, locally and on the runners alike
- STEWRD-CAP-159: the preflight answers in under a minute

## Done when

- Every story of this epic is done and requirements ATLAS-CAP-20 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 31` (ledger key `epic-31`: done).
