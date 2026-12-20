---
type: epic
title: "Warden's self-check is not called doctor (spec-pyforge-warden CAP-8)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-8]
sources: []
companions: []
after: []
status: done
risk: low
---

# Warden's self-check is not called doctor (spec-pyforge-warden WARDEN-CAP-8)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice).
**Amended 2026-11-26:** on the operator's ruling of the same day the old spelling is removed now (Story 33.2), not after a release, and the compiled station skill is regenerated (Story 33.3).
**Amended again 2026-11-26:** on the operator's ruling "close DW-warden-33-3-1 too", Story 33.4 edits two prose citation lines of the compiled skill outside its `[MANUAL]` blocks; the provenance map holds API exports only and a regeneration carries prose lines through, so the edit is the one sanctioned exception to the boundary below.
**HARD boundaries:**
- `--doctor` keeps working for one release: the same self-check and exit code, plus one line on stderr.
- The exit codes, the JSON document and the MCP face do not move; no capability text moves.
- The compiled station skill is not hand-edited; its regeneration is a deferred row. No flag.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice).

## Requirements

- WARDEN-CAP-8: typed failure routing

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-8 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 33` (ledger key `epic-33`: done).
