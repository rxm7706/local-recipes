---
type: epic
title: "The Platform CI `test` job's budget covers a slow mirror (spec-pyforge-steward CAP-174 / FR-48)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-174, STEWRD-REQ-47]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Platform CI `test` job's budget covers a slow mirror (spec-pyforge-steward STEWRD-CAP-174 / FR-48)

## Description

Minted 2026-10-26 from the station Dream's Realization log entry of the same date. The Platform CI `test` job was
cancelled at its 15-minute ceiling on 2026-10-23 and twice on 2026-10-26, two of the three on `main`'s own push runs.
Each time the `playwright install --with-deps chromium` step spent 636–668 s, nearly all of it an apt download at
38–43 kB/s that the runner image did not need. STEWRD-CAP-174 makes the job install only what the image lacks and sizes its budget from measured step times.
Epic 112 because draft PR #2274 claims Epic 109 (with steward capability ids 169-173 and FR-42..FR-47), Story 110.1 took 110 and
Story 111.1 took 111. **HARD boundaries:**
- The lane is never paused, disabled or set `continue-on-error`; its `platform-ci.test` registry row, its `if:`
  fragment and its suite do not change.
- `.github/actions/platform-test-setup`, the `platform-ci-test` environment and the other workflows' Chromium steps do
  not change.

## Outcome

Minted 2026-10-26 from the station Dream's Realization log entry of the same date.

## Requirements

- STEWRD-CAP-174: the Platform CI test job's time budget covers what it does on a slow runner, and it installs only what its runner image lacks
- STEWRD-REQ-47 (FR-48): The Platform CI `test` job shall budget its time for a slow runner and install only what its runner image lacks. ← STEWRD-CAP-174

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-174 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 112` (ledger key `epic-112`: done).
