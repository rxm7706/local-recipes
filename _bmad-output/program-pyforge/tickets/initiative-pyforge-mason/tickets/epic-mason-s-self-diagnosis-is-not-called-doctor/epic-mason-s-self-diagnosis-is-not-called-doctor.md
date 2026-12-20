---
type: epic
title: "Mason's self-diagnosis is not called doctor (spec-pyforge-mason CAP-5, CAP-29)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-5, MASON-CAP-29]
sources: []
companions: []
after: []
status: done
risk: low
---

# Mason's self-diagnosis is not called doctor (spec-pyforge-mason MASON-CAP-5, MASON-CAP-29)

## Description

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice).
**Amended 2026-11-26:** on the operator's ruling of the same day the old name is removed now (Story 46.2), not after a release, and the compiled station skill is regenerated (Story 46.3).
**HARD boundaries:**
- `mason doctor` keeps working for one release: the same report and exit code, plus one line on stderr.
- The exit code and the report's fields do not move; MASON-CAP-29's grammar list moves through its memlog and a render.
- The compiled station skill is not hand-edited; its regeneration is a deferred row. No flag.

## Outcome

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice).

## Requirements

- MASON-CAP-5: the CLI shell and output contract
- MASON-CAP-29: Mason has its own skills, and `conda-forge-expert` is one of them

## Done when

- Every story of this epic is done and requirements MASON-CAP-5, MASON-CAP-29 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 46` (ledger key `epic-46`: done).
